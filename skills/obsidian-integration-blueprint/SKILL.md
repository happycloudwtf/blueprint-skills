---
name: obsidian-integration-blueprint
description: Integrate project documentation with Obsidian using official optional Obsidian Agent Skills for Markdown, Bases, Canvas, vault operations and templates. Use when maintaining an Obsidian-backed knowledge base, cross-links, derived project views or installing its companion skills; preserve canonical sources and offline portability.
---

# Obsidian Integration Blueprint

## Scope and ownership

Use when the project authorizes an Obsidian vault or Obsidian-specific representation. Ordinary Markdown documentation does not require this skill. This skill owns the integration boundary and companion selection, not documentation policy, task state, business requirements, or Obsidian's file format/API details.

Start with [Documentation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) for canonical sources and duplicate prevention. Identify the authorized vault/project root, existing note naming and link syntax, properties, attachment paths and client conventions. Do not silently register a vault, move documents, enable plugins, sync or publish.

## Choose only the necessary companion

The official [Obsidian Agent Skills](https://github.com/obsidianmd/obsidian-skills) are optional, independently installed. Use the actual installed instructions, not a copied implementation or merely a matching name.

| Need | Blueprint owner | Official optional skill |
| --- | --- | --- |
| Notes, links, embeds, properties and callouts | Documentation / Context Memory | obsidian-markdown |
| Derived live views of tasks, releases or module status | Project Roadmap | obsidian-bases |
| Architecture, module or dependency map | Codebase / Legacy Analysis | json-canvas |
| Render approved requirements or repeated note structures | Project Specification | knap |
| Operate an explicitly identified local vault | Documentation | obsidian-cli |
| Explicitly authorized sync or publish | Privacy Governance / Security | obsidian-headless |
| Extract source text from authorized web references | Documentation / Web Reference | defuddle |

Discover available skills through the active client first; install only the missing companions selected for the task. CLI, Headless, Defuddle and Knap may need their respective executables or account access; a skill file alone does not establish those capabilities. Do not download/install executables, sign in, enable sync, or transmit private notes just because a companion is selected.

## Optional setup and version management

Follow [companion setup](references/setup.md) for discovery, preview, authorized acquisition, pinning and update review. The collection installs and validates without any external package. If a necessary companion is unavailable, state the limitation and use plain Markdown where it satisfies the request, or mark the Obsidian-specific operation BLOCKED. Never invent file-format behavior or claim unavailable instructions were loaded.

Optional read-only helper: [check_obsidian_skills.py](scripts/README.md) audits a specified skill root and compares selected installed packages against an explicitly supplied pinned local checkout. It never downloads, executes, installs, updates or edits files. Acquisition and copy are separate, explicitly authorized actions.

## Integrate without a second source of truth

1. Map each fact or decision to its existing canonical note/record and responsible Blueprint. Before adding a note, look for equivalents, including paraphrases and archived copies. Keep note properties authoritative in one place; if the authoritative value lives outside the vault, link to it or generate a marked projection with provenance instead of maintaining two editable copies.
2. Prefer existing Markdown conventions; do not convert every link into a wikilink or rename/move existing notes to fit a template. Choose stable identifiers for links/requirements/tasks, relative attachment paths, and typed Properties consistent with existing schemas. Keep standard Markdown where other clients or docs builds require it.
3. Build Bases as filtered views of existing properties; do not create a second editable task register. Canvas nodes should link to existing source notes or labelled external sources and distinguish proposed relationships from verified ones. Knap output that represents existing facts is a generated projection; record inputs and regeneration instructions, do not edit the projection as authority.
4. Verify local Markdown links and duplication candidates using the Documentation skill's existing helper where applicable. Separately check Obsidian-specific wikilinks, aliases, embeds, headings/block IDs, ambiguous duplicate note names, attachment targets, Canvas file/node/edge references and Bases filters against the authorized vault. Do not report unsupported syntax as validated by a standard Markdown checker. Use actual client rendering/navigation when available; distinguish static from client evidence.
5. Check affected backlinks and generated views when updating authoritative data. Keep sensitive paths or records out of public packages, previews and remote tools. Headless sync/publish is a distinct workflow requiring the precise vault, account, audience and explicit authorization; do not expose project data merely to prove setup.

## Expected result

A minimal companion selection and setup status; source-of-truth map or affected canonical notes; stable links, derived views or requested artifacts with provenance; actual verification results and any unavailable client/tool capabilities. Keep private operational details in the existing project context, not in this reusable skill.

## Completion evidence

- PASS / FAIL / BLOCKED / N/A for companion discovery, source/revision comparison (if a pin was requested), canonical ownership, link/attachment/view checks and client behavior where relevant; cite the actual observed artifact or check.
- No silent installation, synchronization, publication or global modification. Report a proposed installation separately from a completed and verified one.
- A file-format/static check does not prove Obsidian rendered it, a package exists does not prove a client loaded it, and matching a local Git commit does not authenticate its origin.
