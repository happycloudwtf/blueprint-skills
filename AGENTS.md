# Blueprint Skills repository instructions

## Scope and routing

- This repository is the canonical installable collection. Read [BLUEPRINTS.md](BLUEPRINTS.md), the target `SKILL.md`, and any applicable nested instructions before editing. For changes to agents, also read [agents/README.md](agents/README.md) and [agents/ROUTING.md](agents/ROUTING.md).
- Select one primary skill for the immediate task; load companion skills only at their relevant decision boundaries. Read the actual instructions, not just descriptions or links. Revisit the selection when scope changes, at handoff, or after context compaction. Report missing skills rather than claiming they were applied.
- Before drafting a new skill, read relevant public specifications, maintainer documentation, and well-maintained examples. Adapt them without imposing a stack. Record in the package README which sources informed the design.

## Authoring and relationships

- Define a distinct purpose, when to use and not use the skill, required inputs, method, outputs, verification, limitations, and handoffs. Check overlap with existing skills before creating a new one. Keep packages independently installable; companion links are navigational and do not require recursively loading the collection.
- Maintain one canonical source per rule or fact. README, BLUEPRINTS and GUIDE serve different reader jobs: update only the affected entries and link to authoritative detail instead of copying procedures. Find existing homes and semantic duplicates before editing; after changes, check for stale copies, contradictions, inbound links and anchors. Preserve meaningful evidence, reader-specific context, and historical records.
- Update the canonical [catalog](BLUEPRINTS.md), [installation guide](README.md), and [routing guide](GUIDE.md) where applicable, including counts and install examples. Keep related skill and agent links consistent.
- For agent definitions, distinguish the portable role from client-specific adapters and skill methods. Preserve user-selected models and permissions; do not broaden access or weaken restrictions to pass a test. Validate the installed paths and effective permissions in a disposable project where supported.
- Capture durable corrections, approved decisions, and verified findings in existing authoritative records; separate facts, decisions, proposals and hypotheses. Follow [Context Memory Blueprint](skills/context-memory-blueprint/SKILL.md). Keep private or transient material out of published packages.

## Verification and release

- Inspect `git status --short --branch` before editing. Preserve existing staged, unstaged and untracked user changes. Inspect both diffs and run `git diff --check` and `git diff --cached --check`.
- Use the repository's current documented validation commands and CI checks. If no runner exists for a check, validate the relevant YAML frontmatter, skill names/descriptions, package structure, local links/anchors, catalog entries, role installation paths, and companion references against the [Agent Skills specification](https://agentskills.io/specification) and client documentation. Use existing package scenarios where applicable.
- Add a negative or regression scenario for each substantive defect. Use isolated synthetic fixtures; keep model-based tests separate from structural checks, opt-in and budgeted. Do not send project data to external services or run live/paid tests without authorization.
- Before completion, verify the smallest useful changed surface and any dependent packages. Record actual evidence using PASS, FAIL, BLOCKED or N/A; justify blocked and inapplicable checks. Static validity does not prove a model followed instructions. Never describe an unrun check as passing.
- Do not change global client configuration, install into other projects, commit or publish without authorization. If publication is requested, verify the intended repository and ref; compare the local HEAD with the published commit. Do not touch sibling repositories as a side effect.

The canonical maintenance commands, evidence distinctions, and evaluation scope are in [docs/QUALITY.md](docs/QUALITY.md). Versioned project-local skill management is documented in [docs/INSTALLATION.md](docs/INSTALLATION.md).
