# Codebase Blueprint

Universal, agent-agnostic AI skill for designing and maintaining clear, scalable project architecture.

> **Structure before implementation.**

Codebase Blueprint helps AI coding agents choose where code, tests, assets, configuration, documentation, infrastructure, and generated files belong. It adapts to the project instead of imposing one framework-specific template.

## What it does

- inspects an existing repository before changing its structure;
- chooses a proportionate architecture for web, backend, CLI, library, mobile, desktop, data, embedded, and monorepo projects;
- keeps frontend, backend, domain, infrastructure, contracts, tests, assets, and documentation in clear boundaries;
- places new files by responsibility and dependency direction;
- maintains a root `PROJECT.md` project map for fast navigation;
- performs incremental migrations instead of destructive rewrites;
- verifies structural changes with the project's own checks.

## Universal Agent Skills format

The skill is distributed as a plain `SKILL.md` with standard YAML frontmatter, so it can be consumed by any agent supporting the open Agent Skills convention, including Claude Code, Codex, OpenCode, Cursor, Gemini CLI, and other compatible clients.

## Installation

### Using `npx skills`

```bash
npx skills add happycloudwtf/blueprint-skills --skill codebase-blueprint
```

### Manual installation

Copy the repository's `SKILL.md` into the skills directory supported by your agent. Common locations include:

```text
.claude/skills/codebase-blueprint/SKILL.md
.agents/skills/codebase-blueprint/SKILL.md
.github/skills/codebase-blueprint/SKILL.md
```

For global installation, use the global skills directory documented by your agent.

## Activation

The skill is intended for automatic activation when an agent creates a project, adds files or features, refactors structure, separates frontend and backend, reviews maintainability, or needs to navigate an unfamiliar codebase.

You can also explicitly request it:

```text
Use Codebase Blueprint to inspect this repository and propose a maintainable architecture before implementing the feature.
```

## Design principles

1. Inspect before changing.
2. Structure by responsibility and change boundary.
3. Keep dependency direction explicit.
4. Prefer the smallest architecture that can grow.
5. Keep deployables and reusable packages distinct.
6. Store assets and documentation deliberately.
7. Document the project map at the root.
8. Make migrations incremental and verifiable.

## Blueprint collection

Use this skill for repository layout and dependency boundaries. For entity shapes, feature planning, API contracts, storage, and other concerns, see the [Blueprint Skills catalog](https://github.com/happycloudwtf/blueprint-skills/blob/main/BLUEPRINTS.md). Each skill can be installed independently.

## Repository

[Blueprint Skills collection package: codebase-blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/codebase-blueprint)

## License

MIT
