"""Verify the helpers can be invoked from independently copied skill packages."""
from pathlib import Path
import ast
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
HELPERS=[
    ("documentation-blueprint", "check_docs.py"),
    ("agent-orchestration-blueprint", "check_ownership.py"),
    ("synthetic-data-blueprint", "validate_fixtures.py"),
    ("git-operations-blueprint", "check_changes.py"),
    ("api-contract-blueprint", "check_compatibility.py"),
    ("project-roadmap-blueprint", "check_roadmap.py"),
    ("configuration-blueprint", "check_config.py"),
    ("localization-blueprint", "check_translations.py"),
    ("project-specification-blueprint", "check_traceability.py"),
    ("cost-optimization-blueprint", "calculate_cost.py"),
]

class ScriptPortabilityTests(unittest.TestCase):
    def test_collection_validation_requires_installed_helper_guide(self):
        sys.path.insert(0,str(ROOT/"tools"))
        try:
            from blueprint_validate import validate
            with tempfile.TemporaryDirectory() as t:
                standalone=Path(t)/"collection"
                shutil.copytree(ROOT,standalone,ignore=shutil.ignore_patterns(".git","__pycache__",".venv","node_modules"))
                (standalone/"skills/documentation-blueprint/scripts/README.md").unlink()
                errors,_=validate(standalone)
                self.assertTrue(any("missing local helper guide" in e for e in errors),errors)
        finally:
            sys.path.pop(0)

    def test_each_helper_runs_from_standalone_package(self):
        for name,script in HELPERS:
            with self.subTest(skill=name,script=script), tempfile.TemporaryDirectory() as t:
                standalone=Path(t)/name
                shutil.copytree(ROOT/"skills"/name,standalone)
                helper=standalone/"scripts"/script
                guide=standalone/"scripts"/"README.md"
                self.assertTrue(helper.is_file())
                self.assertTrue(guide.is_file())
                tree=ast.parse(helper.read_text(encoding="utf-8-sig"))
                imports=set()
                for node in ast.walk(tree):
                    if isinstance(node,ast.Import):
                        imports.update(alias.name.split(".")[0] for alias in node.names)
                    elif isinstance(node,ast.ImportFrom):
                        self.assertEqual(node.level,0, "relative package imports disallowed")
                        imports.add((node.module or "").split(".")[0])
                self.assertFalse(imports-set(sys.stdlib_module_names), imports-set(sys.stdlib_module_names))
                result=subprocess.run([sys.executable,"-I","-B",str(helper),"--help"],cwd=standalone,capture_output=True,text=True,timeout=10)
                self.assertEqual(result.returncode,0,result.stderr)
                self.assertTrue(result.stdout.strip())

if __name__=="__main__":
    unittest.main()
