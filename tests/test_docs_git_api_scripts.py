import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import shutil

ROOT=Path(__file__).resolve().parents[1]
def script(skill,name,*args):
    p=subprocess.run([sys.executable,"-B",str(ROOT/"skills"/skill/"scripts"/name),*map(str,args)],
                     capture_output=True,text=True,timeout=60)
    if not p.stdout: raise AssertionError(p.stderr)
    data=json.loads(p.stdout)
    assert p.returncode=={"PASS":0,"FAIL":1,"BLOCKED":2}[data["status"]],p
    return data,p.stdout

class DocsTests(unittest.TestCase):
    def test_links_ranges_orphans_and_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); docs=root/"docs"; docs.mkdir()
            (root/"sample.py").write_text("first\nsecond\n",encoding="utf-8")
            para="The canonical workflow should always preserve the original source and review all relevant evidence before making a decision."
            (docs/"README.md").write_text("# Start\n\n[Details](details.md#details)\n[Lines](../sample.py#L1-L2)\n\n"+para,encoding="utf-8")
            (docs/"details.md").write_text("# Details\n\n"+para,encoding="utf-8")
            args=["--root",root,"--docs","docs","--entry","docs/README.md"]
            data,out=script("documentation-blueprint","check_docs.py",*args)
            self.assertEqual(data["status"],"PASS",data)
            self.assertTrue(data["review_candidates"],data)
            self.assertNotIn(para,out)
            (docs/"lost.md").write_text("# Lost\n\n[Broken](../sample.py#L4)\n[Escape](../../outside.md)",encoding="utf-8")
            data,_=script("documentation-blueprint","check_docs.py",*args)
            self.assertEqual(data["status"],"FAIL",data)
            kinds={x["kind"] for x in data["issues"]}
            self.assertTrue({"missing_anchor_or_line_range","unsafe_local_link","orphan_from_entry_points"}<=kinds,data)
    def test_size_limit(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/"README.md").write_text("# Big")
            data,_=script("documentation-blueprint","check_docs.py","--root",root,"--docs",".","--max-file-bytes","1")
            self.assertEqual(data["status"],"BLOCKED",data)

@unittest.skipUnless(shutil.which("git"),"Git unavailable")
class GitTests(unittest.TestCase):
    def test_index_not_worktree(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            def git(*args):
                return subprocess.check_output(["git","-C",d,*args],stderr=subprocess.PIPE)
            git("init","-q")
            p=root/"sample.txt"
            p.write_text("ordinary text")
            git("add","sample.txt")
            data,_=script("git-operations-blueprint","check_changes.py","--root",root)
            self.assertEqual(data["status"],"PASS",data)
            token="ghp_"+"A"*36
            p.write_text(token)
            git("add","sample.txt")
            p.write_text("ordinary working tree")
            before=git("ls-files","--stage")
            data,out=script("git-operations-blueprint","check_changes.py","--root",root)
            self.assertEqual(data["status"],"FAIL",data)
            self.assertNotIn(token,out)
            self.assertTrue(data["staged"] and data["unstaged"])
            self.assertEqual(before,git("ls-files","--stage"))
            p.write_bytes(b"\0test")
            git("add","sample.txt")
            data,_=script("git-operations-blueprint","check_changes.py","--root",root)
            self.assertEqual(data["status"],"BLOCKED",data)
            (root/".env").write_text("DEMO=value")
            (root/".env.example").write_text("DEMO=")
            (root/"__pycache__").mkdir()
            (root/"__pycache__"/"demo.pyc").write_text("generated")
            git("add",".env",".env.example","__pycache__/demo.pyc")
            data,out=script("git-operations-blueprint","check_changes.py","--root",root)
            self.assertEqual(data["status"],"FAIL",data)
            self.assertTrue(any(x["kind"]=="potential_sensitive_filename" and x["path"]==".env" for x in data["findings"]))
            self.assertFalse(any(x.get("path")==".env.example" for x in data["findings"]))
            self.assertTrue(any(x["kind"]=="generated_cache_or_dependency_path" for x in data["findings"]))
            self.assertNotIn("DEMO=value",out)

class APITests(unittest.TestCase):
    def test_reference_break_and_complex(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); a=root/"old.json"; b=root/"new.json"
            doc={"openapi":"3.1.0","paths":{"/sample":{"post":{
                "requestBody":{"content":{"application/json":{"schema":{"$ref":"#/components/schemas/Item"}}}},
                "responses":{"200":{"description":"ok"}}}}},
                "components":{"schemas":{"Item":{"type":"object","properties":{"name":{"type":"string"}}}}}}
            a.write_text(json.dumps(doc));b.write_text(json.dumps(doc))
            def check(): return script("api-contract-blueprint","check_compatibility.py","--old",a,"--new",b)[0]
            self.assertEqual(check()["status"],"PASS")
            doc["components"]["schemas"]["Item"]["required"]=["name"]
            b.write_text(json.dumps(doc))
            data=check()
            self.assertEqual(data["status"],"FAIL",data)
            self.assertTrue(any(x["change"]=="request_property_newly_required" for x in data["breaking"]))
            del doc["components"]["schemas"]["Item"]["required"]
            doc["components"]["schemas"]["Item"]["allOf"]=[{"$ref":"https://example.invalid/schema"}]
            b.write_text(json.dumps(doc))
            self.assertEqual(check()["status"],"BLOCKED")

if __name__=="__main__":
    unittest.main()
