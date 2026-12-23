# Blueprint Agent Collection

Provider-neutral agent roles for OpenCode and Codex, designed to route work to the [Blueprint Skills](../BLUEPRINTS.md). Agents define responsibility, authority, inputs, outputs, and handoffs; skills remain the source of method. Roles can also guide other clients manually.

The collection includes 13 roles. Install project-scoped configurations only; this repository does not edit global user settings.

## Contents

- [`roles/`](roles/) — portable role descriptions, handoffs, suggested skills, and report contract.
- [`opencode/`](opencode/) — OpenCode Markdown agent configurations.
- [`codex/`](codex/) — Codex project-scoped TOML subagents.
- [`PROFILES.md`](PROFILES.md) — configurable economy, balanced, and expert model/reasoning profiles.
- [`profiles/codex/`](profiles/codex/) — optional Codex model profile templates, with no provider-specific model IDs.
- [`profiles.opencode.example.md`](profiles.opencode.example.md) — OpenCode selection guidance; agent files use model overrides rather than a portable named-profile field.
- [`ROUTING.md`](ROUTING.md) — task routing and interaction examples.

## Install for OpenCode

Create `<project>/.opencode/agents/` and `<project>/.agents/roles/`, then copy the contents of `agents/opencode/` and `agents/roles/` into those directories. For example, from this repository root in PowerShell: `New-Item -ItemType Directory -Force <project>/.opencode/agents/, <project>/.agents/roles/` followed by `Copy-Item agents/opencode/*.md <project>/.opencode/agents/` and `Copy-Item agents/roles/*.md <project>/.agents/roles/`. In POSIX shells, use `mkdir -p <project>/.opencode/agents <project>/.agents/roles` followed by `cp agents/opencode/*.md <project>/.opencode/agents/` and `cp agents/roles/*.md <project>/.agents/roles/`. Preserve filenames. These files are project-local; they do not change `~/.config/opencode/`.

OpenCode `analyst`, `architect`, `debugger`, `reviewer`, `security-auditor`, and `ux-researcher` use deny-by-default permissions: ordinary source/document reads, skill lookup, and questions only; shell, edit/write/patch, glob/grep, subagents, MCP, web, Code Mode, and external paths are denied. Sensitive file/path patterns are explicitly denied after read grants because OpenCode applies agent rules after global rules and the last matching rule wins. Project-specific closed paths must be added to these final deny rules. Filename/path patterns cannot guarantee confidentiality against symlink aliases or arbitrary code; use host sandboxing for that guarantee. Other roles require approval for edits, shell and search, and deny external directories and the same sensitive paths.

OpenCode permission precedence has a practical limit: agent rules run after global rules, so a broad per-agent source-file allow can override a user-defined deny for an unlisted path. The collection duplicates common secret and private-directory denies in each agent. For project-specific denied paths, add a matching deny after the read allow in every installed agent that can read files. Use the host sandbox for a strict guarantee.

The orchestrator is a primary agent so it can coordinate subagents. Other role configs are subagents. Its OpenCode permissions allow only the named specialist agents listed in its config.

## Install for Codex

Create `<project>/.codex/agents/` and `<project>/.agents/roles/`, then copy the contents of `agents/codex/` and `agents/roles/` into those directories. For example, from this repository root in PowerShell: `New-Item -ItemType Directory -Force <project>/.codex/agents/, <project>/.agents/roles/` followed by `Copy-Item agents/codex/*.toml <project>/.codex/agents/` and `Copy-Item agents/roles/*.md <project>/.agents/roles/`. In POSIX shells, use `mkdir -p <project>/.codex/agents <project>/.agents/roles` followed by `cp agents/codex/*.toml <project>/.codex/agents/` and `cp agents/roles/*.md <project>/.agents/roles/`. These are project-scoped custom agents and are loaded only when the project is trusted by Codex. No global `~/.codex/` configuration is changed.

Codex custom-agent TOML files inherit the parent session's permissions, provider, and MCP servers. **Read-only in a role's `developer_instructions` is a behavioral rule, not technical enforcement:** the agent can still have inherited write capability. The custom-agent file cannot establish a separate read-only sandbox. For `analyst`, `architect`, `debugger`, `reviewer`, `security-auditor`, or `ux-researcher`, use a suitably restricted parent sandbox/host policy when edits must be technically blocked; do not rely on the role prompt for that guarantee.

## Configure a model profile

All agent configs omit a model so the client can inherit its active session model. Choose a profile from [`PROFILES.md`](PROFILES.md), then set the model and reasoning effort using the supported client-level configuration. The repository contains no provider-specific model IDs.

Codex profile examples are optional user-local templates under `profiles/codex/`; copy one to `$CODEX_HOME/<name>.config.toml` only after choosing the model and with the user's consent. OpenCode's `profiles.opencode.example.md` is guidance only; edit a project `.opencode/agents/<role>.md` model field if an override is needed. Users can map each profile to their chosen model and supported reasoning effort. Cost and quality vary by model/provider; these profile labels do not promise equivalent price or results.

## Update safely

Treat `roles/<name>.md` as the portable role definition and keep the corresponding OpenCode and Codex instructions aligned when editing roles. Validate OpenCode Markdown frontmatter and Codex TOML after changes. Install only the roles needed by the project; skills and agent configs have separate install paths.

Run the offline installation and permission regression test from the repository root with `python -m unittest discover -s agents/tests -v` (Python 3.11+ and PyYAML required). It installs into a temporary project and uses synthetic secret files only.
