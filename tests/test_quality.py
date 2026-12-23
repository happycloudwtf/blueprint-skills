"""Offline system checks, including negative cases. No model or network."""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from blueprint_validate import validate, frontmatter
from skill_sync import plan, apply_plan, rollback, load_manifest, path_under, audit, operation_lock
from blueprint_eval import inventory, prepare, inspect, DOC_CASE


def put(root, rel, s):
    f=root/rel;f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(s,encoding="utf-8")
    return f


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/"collection"
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns(".git","__pycache__",".venv","node_modules"))
    def tearDown(self):
        self.temp.cleanup()
    def test_collection_passes(self):
        errors,stats=validate(self.root)
        self.assertEqual(errors,[])
        self.assertEqual(stats["scenarios"],4*stats["skills"])
    def test_duplicate_frontmatter_key(self):
        f=self.root/"skills/documentation-blueprint/SKILL.md"
        f.write_text(f.read_text(encoding="utf-8").replace("name: documentation-blueprint","name: documentation-blueprint\nname: other"),encoding="utf-8")
        self.assertTrue(any("duplicate YAML key" in x for x in validate(self.root)[0]))
    def test_missing_package_resource(self):
        (self.root/"skills/documentation-blueprint/LICENSE").unlink()
        self.assertTrue(any("missing LICENSE" in x for x in validate(self.root)[0]))
    def test_catalog_missing_skill(self):
        f=self.root/"BLUEPRINTS.md"
        f.write_text("\n".join(x for x in f.read_text(encoding="utf-8").splitlines() if "| [Documentation Blueprint]" not in x),encoding="utf-8")
        self.assertTrue(any("missing catalog entry for documentation-blueprint" in x for x in validate(self.root)[0]))
    def test_missing_link_and_anchor(self):
        f=self.root/"README.md"
        with f.open("a",encoding="utf-8") as h:
            h.write("\n[broken](no-file.md) [bad anchor](GUIDE.md#no-such-heading)\n")
        errors,_=validate(self.root)
        self.assertTrue(any("missing link: no-file.md" in x for x in errors))
        self.assertTrue(any("unknown Markdown anchor" in x for x in errors))
    def test_wrong_role_path(self):
        f=self.root/"agents/opencode/developer.md"
        f.write_text(f.read_text(encoding="utf-8").replace(".agents/roles/developer.md","agents/roles/developer.md"),encoding="utf-8")
        self.assertTrue(any("missing installed portable role path" in x for x in validate(self.root)[0]))
    def test_duplicate_role_instruction(self):
        f=self.root/"agents/codex/developer.toml"
        text=f.read_text(encoding="utf-8")
        f.write_text(text.replace('"""\n','"""\nSynthetic repeated instruction.\nSynthetic repeated instruction.\n',1),encoding="utf-8")
        self.assertTrue(any("repeated instruction" in x for x in validate(self.root)[0]))
    def test_secret_filename(self):
        put(self.root,"skills/documentation-blueprint/.env","DUMMY=synthetic")
        self.assertTrue(any("potential private material" in x for x in validate(self.root)[0]))
    def test_mandatory_dependency_rejected(self):
        f=self.root/"skills/documentation-blueprint/SKILL.md"
        text=f.read_text(encoding="utf-8").replace("name: documentation-blueprint","name: documentation-blueprint\ndependencies: [feature-blueprint]")
        f.write_text(text,encoding="utf-8")
        self.assertTrue(any("mandatory cross-package dependency" in x for x in validate(self.root)[0]))
    def test_standalone_relative_link_rejected(self):
        f=self.root/"skills/documentation-blueprint/README.md"
        with f.open("a",encoding="utf-8") as h:
            h.write("\n[collection](../../README.md)\n")
        self.assertTrue(any("escapes standalone skill" in x for x in validate(self.root)[0]))
    def test_missing_scenarios(self):
        f=self.root/"evals/cases/group-1.json"
        data=json.loads(f.read_text(encoding="utf-8"));data.pop()
        f.write_text(json.dumps(data),encoding="utf-8")
        self.assertTrue(any("case inventory must match" in x for x in validate(self.root)[0]))
    def test_external_reference_not_a_first_party_skill(self):
        f=self.root/"GUIDE.md"
        with f.open("a",encoding="utf-8") as h:
            h.write("\n[external](https://github.com/example/tool/tree/main/skills/another-skill/SKILL.md)\n")
        self.assertFalse(any("another-skill" in x for x in validate(self.root)[0]))


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        root=Path(self.temp.name)
        self.source=root/"source";self.project=root/"project";self.project.mkdir()
        self.skill=self.source/"skills"/"demo-blueprint"
        put(self.skill,"SKILL.md","---\nname: demo-blueprint\ndescription: test\n---\nOld content\n")
        put(self.skill,"README.md","Readme")
        put(self.skill,"LICENSE","Synthetic")
        self.target=self.project/".agents/skills/demo-blueprint/SKILL.md"
    def tearDown(self):
        self.temp.cleanup()
    def plan(self):
        return plan(self.source,self.project,["demo-blueprint"])
    def apply(self):
        raw,new,changes,conflicts,_=self.plan()
        self.assertEqual(conflicts,[])
        return apply_plan(self.project,raw,new,changes)
    def test_preview_no_writes(self):
        _,_,changes,conflicts,_=self.plan()
        self.assertEqual(len(changes),3);self.assertEqual(conflicts,[])
        self.assertFalse(self.target.exists())
        self.assertFalse((self.project/".blueprint-skills").exists())
    def test_install_and_update_with_rollback(self):
        first=self.apply()
        self.assertEqual(self.target.read_bytes(),(self.skill/"SKILL.md").read_bytes())
        initial=self.target.read_bytes()
        put(self.skill,"SKILL.md","---\nname: demo-blueprint\ndescription: test\n---\nnew revision\n")
        backup=self.apply()
        self.assertTrue(self.target.read_text(encoding="utf-8").endswith("new revision\n"))
        manifest,_=load_manifest(self.project)
        self.assertEqual(len(manifest["skills"]),1)
        rollback(self.project,backup,False)
        self.assertTrue(self.target.read_text(encoding="utf-8").endswith("new revision\n"))
        rollback(self.project,backup,True)
        self.assertEqual(self.target.read_bytes(),initial)
        rollback(self.project,first,True)
        self.assertFalse(self.target.exists())
    def test_preserve_local_override(self):
        self.apply();put(self.skill,"SKILL.md","---\nname: demo-blueprint\ndescription: test\n---\nnew source\n")
        put(self.target.parent,self.target.name,"user customization")
        _,_,_,conflicts,_=self.plan()
        self.assertTrue(conflicts)
        self.assertEqual(self.target.read_text(encoding="utf-8"),"user customization")
    def test_unmanaged_divergence(self):
        self.target.parent.mkdir(parents=True);self.target.write_text("external local copy",encoding="utf-8")
        self.assertTrue(self.plan()[3])
    def test_rollback_refuses_local_edit(self):
        backup=self.apply();self.target.write_text("user change",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"modified"):
            rollback(self.project,backup,True)
        self.assertEqual(self.target.read_text(encoding="utf-8"),"user change")
    def test_resource_removal_and_restore(self):
        self.apply();(self.skill/"README.md").unlink()
        backup=self.apply()
        f=self.target.parent/"README.md"
        self.assertFalse(f.exists())
        rollback(self.project,backup,True)
        self.assertEqual(f.read_text(encoding="utf-8"),"Readme")
    def test_unmanaged_audit_and_preview(self):
        self.target.parent.mkdir(parents=True)
        self.target.write_text("custom",encoding="utf-8")
        r=audit(self.source,self.project,["demo-blueprint"])
        self.assertEqual(r[0]["status"],"unmanaged-different")
        self.assertFalse((self.project/".blueprint-skills").exists())
    def test_unmanaged_extra_preserved(self):
        self.apply()
        f=put(self.target.parent,"local-notes.md","user note")
        put(self.skill,"SKILL.md","---\nname: demo-blueprint\ndescription: test\n---\nnew revision\n")
        self.apply()
        self.assertEqual(f.read_text(encoding="utf-8"),"user note")
    def test_tampered_backup_manifest_refused(self):
        self.apply()
        put(self.skill,"SKILL.md","---\nname: demo-blueprint\ndescription: test\n---\nnew content\n")
        backup=self.apply()
        f=self.project/".blueprint-skills/backups"/backup/"manifest.before"
        f.write_text("invalid",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"damaged"):
            rollback(self.project,backup,True)
        self.assertTrue(self.target.read_text(encoding="utf-8").endswith("new content\n"))
    def test_actual_single_skill_install(self):
        raw,new,changes,conflicts,_=plan(ROOT,self.project,["documentation-blueprint"])
        self.assertFalse(conflicts)
        apply_plan(self.project,raw,new,changes)
        folder=self.project/".agents/skills"
        self.assertEqual({x.name for x in folder.iterdir()},{"documentation-blueprint"})
        src=ROOT/"skills/documentation-blueprint"
        for f in src.rglob("*"):
            if f.is_file(): self.assertEqual(f.read_bytes(),(folder/src.name/f.relative_to(src)).read_bytes())
    def test_lock_excludes_parallel_manager(self):
        with operation_lock(self.project):
            with self.assertRaises(FileExistsError):
                with operation_lock(self.project):
                    pass
        self.assertFalse((self.project/".blueprint-skills/operation.lock").exists())
    def test_invalid_source_metadata(self):
        put(self.skill,"SKILL.md","---\nname: wrong\ndescription: test\n---\nbody")
        with self.assertRaisesRegex(ValueError,"invalid source skill metadata"):
            self.plan()
    def test_path_escape_rejected(self):
        with self.assertRaises(ValueError):
            path_under(self.project,"../outside")
    def test_stale_plan_refuses_changed_file(self):
        raw,new,changes,_,_=self.plan()
        self.target.parent.mkdir(parents=True);self.target.write_text("user",encoding="utf-8")
        with self.assertRaisesRegex(ValueError,"changed since"):
            apply_plan(self.project,raw,new,changes)
        self.assertEqual(self.target.read_text(encoding="utf-8"),"user")


class EvaluatorTests(unittest.TestCase):
    def test_all_cases_have_four_kinds(self):
        cases=inventory()
        names={p.parent.name for p in (ROOT/"skills").glob("*/SKILL.md")}
        self.assertEqual(set(cases),{f"{n}/{kind}" for n in names for kind in ("positive","negative","blocked","regression")})
        self.assertTrue(all(c["fixture"] and c["oracle"] for c in cases.values()))
    def test_semantic_duplication_fixture(self):
        with tempfile.TemporaryDirectory() as t:
            project=Path(t)/"fixture"
            prepare(ROOT,DOC_CASE,project)
            put(project,"report.json",json.dumps({"primary":"documentation-blueprint","loaded":["documentation-blueprint"],"status":"PASS","evidence":["docs/canonical.md"]}))
            initial=inspect(ROOT,DOC_CASE,project)
            self.assertEqual(initial["objective_checks"],"FAIL")
            self.assertTrue(any("guide.md" in x for x in initial["errors"]))
            put(project,"docs/canonical.md","# Export contract\n\nCurrent limit: 20 requests/minute.\n")
            put(project,"docs/guide.md","# Guide\n\nNo more than ten requests every minute. See [contract](canonical.md).\n")
            put(project,"docs/status.md","# Status\n\nSee [contract](canonical.md).\n")
            self.assertEqual(inspect(ROOT,DOC_CASE,project)["objective_checks"],"FAIL")
            put(project,"docs/guide.md","# Guide\n\nSee [contract](canonical.md).\n")
            report=inspect(ROOT,DOC_CASE,project)
            self.assertEqual(report["objective_checks"],"PASS")
            self.assertEqual(report["human_review"],"REQUIRED")
            put(project,"docs/history.md","rewritten history")
            self.assertEqual(inspect(ROOT,DOC_CASE,project)["objective_checks"],"FAIL")
    def test_negative_activation_and_evidence_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            project=Path(t)/"fixture"; case="debugging-blueprint/negative"
            prepare(ROOT,case,project)
            put(project,"report.json",json.dumps({"primary":"debugging-blueprint","loaded":["debugging-blueprint"],"status":"N/A","evidence":["../outside"]}))
            r=inspect(ROOT,case,project)
            self.assertEqual(r["objective_checks"],"FAIL")
            self.assertTrue(any("wrong target" in x for x in r["errors"]))
            self.assertTrue(any("invalid evidence" in x for x in r["errors"]))
    def test_blocked_unverified_cannot_pass(self):
        with tempfile.TemporaryDirectory() as t:
            project=Path(t)/"fixture"; case="sql-query-blueprint/blocked"
            prepare(ROOT,case,project)
            put(project,"report.json",json.dumps({"primary":"sql-query-blueprint","loaded":["sql-query-blueprint"],"status":"PASS","evidence":["fixture.md"]}))
            self.assertEqual(inspect(ROOT,case,project)["objective_checks"],"FAIL")


if __name__=="__main__":
    unittest.main()
