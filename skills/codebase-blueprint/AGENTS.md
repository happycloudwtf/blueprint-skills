# Blueprint collection instructions

This repository contains Codebase Blueprint and the shared collection catalog. Other skills have their own repositories. Keep the catalog, skill links, and coordination rules accurate whenever a skill is added or its scope changes.

## Source of truth

- Collection map: [`BLUEPRINTS.md`](BLUEPRINTS.md)
- Repository layout rules: [`SKILL.md`](SKILL.md)
- Agent Skills format: [agentskills.io specification](https://agentskills.io/specification)
- Documentation workflow: [`documentation-blueprint/SKILL.md`](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md)
- Feature workflow: [`feature-blueprint/SKILL.md`](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md)

## Working rules

- Read the relevant skill's `SKILL.md` before editing it; do not load every skill for an unrelated change.
- Keep each skill independently installable. Cross-links are navigation and coordination, not runtime dependencies.
- Keep project documentation and agent handoff records updated during the work, not as a final batch. Record exact file paths, skill links, decisions, verification evidence, unresolved questions, and the next action in the repository's issue, plan, or pull request.
- If a change affects the catalog, update [`BLUEPRINTS.md`](BLUEPRINTS.md) in the same change.
- Validate YAML frontmatter, naming, links, line count, whitespace, and the relevant Git status before publishing.
- Do not put secrets, private prompts, or transient chat summaries in tracked instruction files.

## Context recovery

After context compaction or a handoff, read this file, then the current task record and the exact linked skill and project documents needed for the next action. Treat summaries as pointers; confirm important facts against the current files and diff.
