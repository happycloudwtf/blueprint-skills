"""CLI tests using isolated synthetic JSON inputs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills"


class ScriptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def put(self, name, data):
        file = self.root / name
        file.write_text(json.dumps(data), encoding="utf-8")
        return str(file)

    def run_script(self, skill, script, args, expected):
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / skill / "scripts" / script), *args],
            capture_output=True, text=True, timeout=15, check=False,
        )
        self.assertEqual(result.returncode, expected, result.stderr + result.stdout)
        output = json.loads(result.stdout)
        self.assertEqual(output["status"], {0: "PASS", 1: "FAIL", 2: "BLOCKED"}[expected])
        return output

    def config(self, schema, envs, expected):
        args = ["--schema", self.put("schema.json", schema)]
        for name, data in envs.items():
            args += ["--env", name + "=" + self.put(name + ".json", data)]
        return self.run_script("configuration-blueprint", "check_config.py", args, expected)

    def test_config_contract_and_secret_values(self):
        schema = {"settings": {"KEY": {"type": "string", "same_across": True, "required": True, "secret": True}}}
        self.config(schema, {"dev": {"KEY": "SYNTH_SECRET"}, "prod": {"KEY": "SYNTH_SECRET"}}, 0)
        output = self.config(schema, {"dev": {"KEY": "SYNTH_SECRET"}, "prod": {"KEY": "OTHER_SECRET"}}, 1)
        self.assertNotIn("SYNTH_SECRET", json.dumps(output))
        self.assertNotIn("OTHER_SECRET", json.dumps(output))
        self.config(schema, {"dev": {"KEY": "SYNTH_SECRET"}}, 2)
        self.config({"settings": {"N": {"type": "integer", "required": True}}}, {"dev": {"N": True}}, 1)

    def test_config_missing_environment_and_unknown(self):
        schema = {"settings": {"KEY": {"type": "string", "required_in": ["prod"]}}}
        self.config(schema, {"dev": {}}, 2)
        self.config(schema, {"prod": {"EXTRA": "foo"}}, 1)

    def locale(self, base, other, expected):
        args = ["--base", self.put("base.json", base), "--locale", "ru=" + self.put("ru.json", other)]
        return self.run_script("localization-blueprint", "check_translations.py", args, expected)

    def test_locale_contract(self):
        self.locale({"a": {"b": "{name}: %2$s %1$d"}}, {"a": {"b": "%1$d %2$s: {name}"}}, 0)
        self.locale({"x": "%s %d"}, {"x": "%d %s"}, 1)
        self.locale({"x": "{{name}}"}, {"x": "{name}"}, 1)
        self.locale({"x": "Hello"}, {"other": "Hello"}, 1)

    def test_locale_manual_icu(self):
        message = "{n, plural, one {one} other {many}}"
        self.locale({"x": message}, {"x": message}, 2)

    def manifest(self):
        self.put("spec.json", {})
        self.put("evidence.json", {})
        return {"requirements": [{"id": "R", "status": "approved",
                "sources": [{"kind": "file", "ref": "spec.json"}],
                "acceptance": [{"id": "A", "description": "Visible"}]}],
                "tests": [{"id": "T", "acceptance_ids": ["A"], "status": "PASS",
                           "evidence": [{"kind": "file", "ref": "evidence.json"}]}]}

    def trace(self, manifest, expected):
        return self.run_script("project-specification-blueprint", "check_traceability.py",
            ["--input", self.put("trace.json", manifest), "--project", str(self.root)], expected)

    def test_trace_pass_and_blocked(self):
        manifest = self.manifest()
        self.trace(manifest, 0)
        manifest["requirements"][0]["status"] = "proposed"
        self.trace(manifest, 2)
        manifest["requirements"][0]["status"] = "approved"
        manifest["tests"] = []
        self.trace(manifest, 2)

    def test_trace_invalid_evidence_and_ids(self):
        manifest = self.manifest()
        manifest["tests"][0]["evidence"][0]["ref"] = "../outside.json"
        self.trace(manifest, 1)
        manifest = self.manifest()
        manifest["tests"][0]["id"] = "R"
        self.trace(manifest, 1)
        manifest = self.manifest()
        manifest["tests"][0]["status"] = "FAIL"
        self.trace(manifest, 1)
        manifest = self.manifest()
        manifest["tests"][0]["acceptance_ids"] = ["unknown"]
        self.trace(manifest, 1)
        manifest = self.manifest()
        manifest["tests"][0]["evidence"] = []
        self.trace(manifest, 1)


if __name__ == "__main__":
    unittest.main()
