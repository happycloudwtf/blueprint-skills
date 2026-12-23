"""Offline integration test for installing the portable agent collection."""
from __future__ import annotations

import fnmatch
import re
import shutil
import tempfile
import unittest
from pathlib import Path

import tomllib
import yaml

ROOT = Path(__file__).resolve().parents[2]
AGENTS = ROOT / "agents"
SKILLS = ROOT / "skills"
READ_ONLY = {"analyst", "architect", "reviewer", "debugger", "security-auditor", "ux-researcher"}
REPORT = "Return a concise report with result, files/source links, evidence, checks and observed results, risks, and open questions."
CAVEAT = "Read-only is an instruction, not technical enforcement; this agent inherits the parent session's permissions and sandbox. Use parent/host restrictions to technically block edits."


def load_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S)
    if not match:
        raise AssertionError(f"Missing or malformed YAML frontmatter: {path}")
    return yaml.safe_load(match.group(1)), match.group(2)


def effective(rules: list[dict], action: str, resource: str) -> str:
    """OpenCode uses ordered rules; last matching action/resource rule wins."""
    result = "ask"
    for rule in rules:
        if fnmatch.fnmatchcase(action.lower(), str(rule["action"]).lower()) and fnmatch.fnmatchcase(
            resource.lower(), str(rule["resource"]).lower()
        ):
            result = rule["effect"]
    return result


class AgentInstallTest(unittest.TestCase):
    def test_install_paths_formats_skills_and_permissions(self) -> None:
        names = sorted(path.stem for path in (AGENTS / "roles").glob("*.md"))
        self.assertEqual(len(names), 13)

        with tempfile.TemporaryDirectory(prefix="blueprint-agents-install-") as temp:
            project = Path(temp) / "synthetic-project"
            locations = {
                "roles": project / ".agents" / "roles",
                "opencode": project / ".opencode" / "agents",
                "codex": project / ".codex" / "agents",
            }
            for destination in locations.values():
                destination.mkdir(parents=True)
            for name in names:
                shutil.copy2(AGENTS / "roles" / f"{name}.md", locations["roles"] / f"{name}.md")
                shutil.copy2(AGENTS / "opencode" / f"{name}.md", locations["opencode"] / f"{name}.md")
                shutil.copy2(AGENTS / "codex" / f"{name}.toml", locations["codex"] / f"{name}.toml")

            for name in names:
                role = locations["roles"] / f"{name}.md"
                front, body = load_frontmatter(locations["opencode"] / f"{name}.md")
                self.assertEqual(front["name"], name)
                role_refs = re.findall(r"`([^`]*\.agents/roles/[^`]+\.md)`", body)
                self.assertIn(f".agents/roles/{name}.md", role_refs)
                self.assertTrue((project / f".agents/roles/{name}.md").is_file())

                codex = tomllib.loads((locations["codex"] / f"{name}.toml").read_text(encoding="utf-8"))
                self.assertEqual(codex["name"], name)
                instructions = codex["developer_instructions"]
                self.assertEqual(instructions.count(f".agents/roles/{name}.md"), 1)
                self.assertEqual(instructions.count(REPORT), 1)
                self.assertEqual(instructions.count(CAVEAT), 1 if name in READ_ONLY else 0)
                if name not in READ_ONLY:
                    self.assertNotIn("read-only", instructions.lower())

                role_text = role.read_text(encoding="utf-8")
                recommended = next(
                    line for line in role_text.splitlines() if line.startswith("- **Recommended Blueprint Skills:**")
                )
                skill_ids = set(re.findall(r"\b([a-z0-9-]+-blueprint)\b", recommended))
                for skill_id in skill_ids:
                    self.assertTrue((SKILLS / skill_id).is_dir(), f"{name}: missing {skill_id}")

                if name == "reviewer":
                    self.assertIn("optional external companion", role_text)
                    self.assertIn("standalone review", role_text)
                if name in {"reviewer", "debugger"}:
                    self.assertIn("orchestrator", role_text.lower())
                    self.assertIn("supplied", role_text.lower())
                    self.assertNotIn(("shell", "*"), {
                        (rule["action"], rule["resource"])
                        for rule in front["permissions"]
                        if rule["effect"] == "allow"
                    })

            secret_paths = [
                ".env", ".env.local", "src/.env.production", ".npmrc.synthetic", "signing.pem", "private.key",
                "credentials", "config/credentials.json", "secrets", "secrets/token.txt", ".secrets",
                ".git", ".ssh", ".aws", ".config", "private", "private/customer.csv",
                "restricted", "restricted/customer.csv", "confidential/customer.csv", "internal/customer.csv",
                "config/settings.ini", "docs/design.md", "src/main.py", ".agents/roles/reviewer.md",
            ]
            # Client docs: global rules are followed by agent rules; last matching rule wins.
            global_rule_sets = [
                [
                    {"action": "*", "resource": "*", "effect": "deny"},
                    {"action": "read", "resource": "*", "effect": "allow"},
                    {"action": "read", "resource": "*.env*", "effect": "deny"},
                    {"action": "read", "resource": "*secret*", "effect": "deny"},
                ],
                [{"action": "*", "resource": "*", "effect": "allow"}],
                [
                    {"action": "read", "resource": "*", "effect": "deny"},
                    {"action": "read", "resource": "src/*", "effect": "allow"},
                    {"action": "read", "resource": "*/restricted/*", "effect": "deny"},
                ],
            ]
            for name in READ_ONLY:
                rules = load_frontmatter(locations["opencode"] / f"{name}.md")[0]["permissions"]
                for global_rules in global_rule_sets:
                    merged = global_rules + rules
                    self.assertEqual(effective(merged, "read", "src/main.py"), "allow")
                    for action, resource in [
                        ("read", ".env"), ("read", "src/.env.production"), ("read", "secrets/token.txt"),
                        ("read", "private/customer.csv"), ("read", ".ssh"),
                        ("read", "restricted/customer.csv"), ("read", "confidential/customer.csv"),
                        ("glob", "*.env*"), ("grep", "SECRET_TOKEN"),
                        ("edit", "src/main.py"), ("shell", "cat .env"), ("subagent", "developer"),
                        ("webfetch", "https://example.invalid"), ("mcp-files_write", "*"), ("execute", "*"),
                    ]:
                        self.assertEqual(effective(merged, action, resource), "deny", f"{name}: {action} {resource}")
                    self.assertEqual(effective(merged, "read", "src/main.py"), "allow")
                    self.assertEqual(effective(merged, "read", ".agents/roles/reviewer.md"), "allow")
                    self.assertEqual(effective(merged, "skill", "security-blueprint"), "allow")
                    self.assertEqual(effective(merged, "question", "*"), "allow")

                # Synthetic fixtures prove the protected paths exist only in the throwaway project.
                for secret in secret_paths:
                    if secret.endswith(".md") or secret.endswith(".ini") or secret.endswith(".py"):
                        continue
                    target = project / secret
                    if target.suffix or target.name in {".env", ".env.local", ".secrets"}:
                        target.parent.mkdir(parents=True, exist_ok=True)
                    else:
                        target.mkdir(parents=True, exist_ok=True)
                    if target.is_dir():
                        target = target / "synthetic-secret.txt"
                    target.write_text("SYNTHETIC_SECRET_DO_NOT_USE", encoding="utf-8")
                    self.assertEqual(effective(rules, "read", secret), "deny", f"{name}: {secret}")

            for name in set(names) - READ_ONLY:
                rules = load_frontmatter(locations["opencode"] / f"{name}.md")[0]["permissions"]
                self.assertEqual(effective(rules, "edit", "src/change.py"), "ask")
                self.assertEqual(effective(rules, "edit", ".env"), "deny")
                self.assertEqual(effective(rules, "shell", "cat .env"), "deny")


if __name__ == "__main__":
    unittest.main()
