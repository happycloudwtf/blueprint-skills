"""Offline synthetic checks for the Obsidian companion inventory."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/obsidian-integration-blueprint/scripts/check_obsidian_skills.py"
ENTRY = b"---\nname: obsidian-markdown\ndescription: Synthetic fixture\n---\n\n# Synthetic fixture\n"


class ObsidianCompanionChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.installed = self.root / "installed"
        self.package = self.installed / "obsidian-markdown"
        self.package.mkdir(parents=True)
        (self.package / "SKILL.md").write_bytes(ENTRY)

    def invoke(self, *args, skill="obsidian-markdown"):
        cp = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--skills-root", str(self.installed),
             "--skill", skill, *map(str, args)], capture_output=True, text=True, check=False,
        )
        return cp.returncode, json.loads(cp.stdout)

    def test_inventory_and_missing_are_read_only(self):
        before = (self.package / "SKILL.md").read_bytes()
        code, result = self.invoke()
        self.assertEqual((code, result["status"]), (0, "PASS"))
        self.assertEqual(result["client_activation"], "NOT_CHECKED")
        self.assertIn("provenance unverified", result["skills"][0]["reason"])
        code, result = self.invoke(skill="json-canvas")
        self.assertEqual((code, result["status"]), (2, "BLOCKED"))
        self.assertFalse((self.installed / "json-canvas").exists())
        self.assertEqual((self.package / "SKILL.md").read_bytes(), before)

    def test_wrong_entrypoint_and_unpaired_revision(self):
        (self.package / "SKILL.md").write_bytes(ENTRY.replace(b"obsidian-markdown", b"wrong"))
        self.assertEqual(self.invoke()[0], 1)
        self.assertEqual(self.invoke("--source", self.root)[0], 2)

    @unittest.skipUnless(shutil.which("git"), "local Git required")
    def test_pinned_comparison_ignores_dirty_source_and_detects_changes(self):
        source = self.root / "source"
        source.mkdir()
        def git(*args):
            result = subprocess.run(["git", "-C", str(source), *args],
                                    check=True, capture_output=True, text=True)
            return result.stdout.strip()
        git("init", "-q")
        git("config", "user.name", "Synthetic")
        git("config", "user.email", "synthetic@example.invalid")
        git("config", "core.autocrlf", "false")
        git("config", "commit.gpgsign", "false")
        git("remote", "add", "origin", "https://github.com/obsidianmd/obsidian-skills.git")
        relative = source / "plugins/obsidian/skills/obsidian-markdown"
        relative.mkdir(parents=True)
        (relative / "SKILL.md").write_bytes(ENTRY)
        (relative / "note.md").write_bytes(b"synthetic resource\n")
        (self.package / "note.md").write_bytes(b"synthetic resource\n")
        git("add", "plugins")
        git("commit", "-qm", "synthetic")
        revision = git("rev-parse", "HEAD")
        # Worktree drift must not be used as approved source bytes.
        (relative / "SKILL.md").write_bytes(b"uncommitted source")
        flags = ("--source", source, "--revision", revision)
        code, result = self.invoke(*flags)
        self.assertEqual((code, result["status"]), (0, "PASS"))
        self.assertEqual(result["skills"][0]["installed_sha256"],
                         result["skills"][0]["expected_sha256"])
        self.assertEqual(result["origin_authentication"], "NOT_CHECKED")
        (self.package / "note.md").write_bytes(b"locally customized")
        code, result = self.invoke(*flags)
        self.assertEqual((code, result["skills"][0]["modified_files"]), (1, 1))
        self.assertEqual((self.package / "note.md").read_bytes(), b"locally customized")
        git("remote", "set-url", "origin", "https://example.invalid/repo.git")
        self.assertEqual(self.invoke(*flags)[0], 2)
        self.assertEqual(self.invoke("--source", source, "--revision", "main")[0], 2)

    def test_link_entry_is_blocked_where_supported(self):
        target = self.root / "outside.txt"
        target.write_text("outside", encoding="utf-8")
        try:
            (self.package / "link.txt").symlink_to(target)
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation unavailable")
        self.assertEqual(self.invoke()[0], 2)


if __name__ == "__main__":
    unittest.main()
