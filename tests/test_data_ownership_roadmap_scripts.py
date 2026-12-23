import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = {
    "fixtures": "synthetic-data-blueprint/scripts/validate_fixtures.py",
    "ownership": "agent-orchestration-blueprint/scripts/check_ownership.py",
    "roadmap": "project-roadmap-blueprint/scripts/check_roadmap.py",
}


class TestStandaloneScripts(unittest.TestCase):
    def run_script(self, kind, value, code):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            script = base / "script.py"
            shutil.copyfile(ROOT / "skills" / SCRIPTS[kind], script)
            inp = base / "input.json"
            raw = value if isinstance(value, bytes) else json.dumps(value).encode()
            inp.write_bytes(raw)
            proc = subprocess.run([sys.executable, "-B", str(script), "--input", str(inp)],
                                  cwd=base, capture_output=True, text=True, timeout=20)
            self.assertEqual(proc.returncode, code, proc.stderr + proc.stdout)
            self.assertEqual(inp.read_bytes(), raw)
            self.assertEqual(set(p.name for p in base.iterdir()), {"script.py", "input.json"})
            result = json.loads(proc.stdout)
            self.assertEqual(result["status"], {0:"PASS", 1:"FAIL", 2:"BLOCKED"}[code])
            return result, proc.stdout

    def fixtures(self):
        return {"tables":{
            "users":{"schema":{"fields":{
                "id":{"type":"integer","minimum":1},
                "role":{"type":"string","enum":["member","owner"]}},
                "required":["role"],"primary_key":["id"]},
                "records":[{"id":1,"role":"member"}]},
            "items":{"schema":{"fields":{
                "id":{"type":"integer"}, "uid":{"type":"integer"},
                "label":{"type":"string","max_length":5}},
                "primary_key":["id"],"unique":[["label"]],
                "foreign_keys":[{"fields":["uid"],"table":"users","references":["id"]}]},
                "records":[{"id":1,"uid":1,"label":"demo"}]}
        }}

    def test_fixture_valid(self):
        self.run_script("fixtures", self.fixtures(), 0)

    def test_fixture_violations_and_no_values(self):
        data = self.fixtures()
        data["tables"]["users"]["records"].extend([
            {"id":1,"role":"secret-value-should-not-print"},
            {"id":True}])
        data["tables"]["items"]["records"].append({"id":2,"uid":99,"label":"demo"})
        result, output = self.run_script("fixtures", data, 1)
        self.assertNotIn("secret-value-should-not-print", output)
        self.assertGreaterEqual(result["issue_count"], 5)
        self.assertIn("missing_foreign_key_target", {i["code"] for i in result["issues"]})

    def test_fixture_invalid_reference(self):
        data = self.fixtures()
        data["tables"]["items"]["schema"]["foreign_keys"][0]["references"] = ["role"]
        self.run_script("fixtures", data, 2)

    def tasks(self):
        return {"tasks":[
            {"id":"a","reads":["src/shared.py"],"writes":["docs/a.md"],"depends_on":[]},
            {"id":"b","reads":["src/shared.py"],"writes":["docs/b.md"],"depends_on":[]},
            {"id":"c","reads":["docs/a.md"],"writes":["docs/a.md"],"depends_on":["a"]}]}

    def test_ownership_valid(self):
        self.run_script("ownership", self.tasks(), 0)

    def test_ownership_casefold_overlap(self):
        data = self.tasks()
        data["tasks"][1]["writes"] = ["DOCS/**"]
        r, _ = self.run_script("ownership", data, 1)
        self.assertIn("concurrent_scope_overlap", {i["code"] for i in r["issues"]})

    def test_ownership_invalid_scope(self):
        data = self.tasks()
        data["tasks"][0]["writes"] = ["../outside.py"]
        self.run_script("ownership", data, 2)

    def test_ownership_cycle(self):
        data = self.tasks()
        data["tasks"][0]["depends_on"] = ["c"]
        self.run_script("ownership", data, 1)

    def roadmap(self):
        return {"tasks":[
            {"id":"a","status":"done","depends_on":[],"blockers":[],
             "acceptance":[{"criterion":"tests","status":"PASS","reference":"test.txt"}]},
            {"id":"b","status":"blocked","depends_on":["a"],"owner":"team",
             "next_action":"resolve", "blockers":[{"reason":"review","unblocking_action":"review"}],
             "acceptance":[]}]}

    def test_roadmap_valid(self):
        r, _ = self.run_script("roadmap", self.roadmap(), 0)
        self.assertIs(r["evidence_verified"], False)

    def test_roadmap_unverified(self):
        data = self.roadmap()
        data["tasks"][0]["acceptance"][0].pop("reference")
        data["tasks"][1]["blockers"] = []
        r, _ = self.run_script("roadmap", data, 1)
        self.assertEqual({"pass_without_evidence_reference","blocked_task_without_blocker"},
                         {i["code"] for i in r["issues"]})

    def test_roadmap_cycle(self):
        data = self.roadmap()
        data["tasks"][0]["depends_on"] = ["b"]
        self.run_script("roadmap", data, 1)

    def test_malformed_json_all(self):
        for kind in SCRIPTS:
            with self.subTest(kind=kind):
                self.run_script(kind, b'{"tasks":[],"tasks":[]}', 2)


if __name__ == "__main__":
    unittest.main()
