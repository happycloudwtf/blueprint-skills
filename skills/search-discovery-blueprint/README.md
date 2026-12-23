# Search Discovery Blueprint

An independent, technology-neutral skill for locating authoritative code and documentation, tracing dependencies, and assessing repository change impact. It does not cover product search or SEO.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill search-discovery-blueprint
```

Or copy this directory into your agent's supported skills location, such as `.agents/skills/search-discovery-blueprint/` or `.claude/skills/search-discovery-blueprint/`. Keep [SKILL.md](SKILL.md) and `references/` together. No other blueprint or executable is required.

Companions: [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/codebase-blueprint) for repository structure, [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/documentation-blueprint) for maintained docs, and [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/api-contract-blueprint) for caller-visible guarantees. These links are navigation, not dependencies.

## Activation example

> Use Search Discovery Blueprint to trace the export format change. Find the authoritative schema and its generated artifacts, identify callers and non-code consumers, and distinguish verified impact from anything outside this checkout.

## Research and adaptations

| Source | What informed the skill |
| --- | --- |
| [GitHub Code Search syntax](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) | Search paths and contents separately, start with exact terms, and do not mistake definition-only symbol search for reference coverage. No GitHub syntax is required. |
| [GitHub code navigation](https://docs.github.com/en/repositories/working-with-files/using-files/navigating-code-on-github) | Follow definitions and references as separate steps and check language and revision coverage before relying on an index. |
| [Bazel Query Guide](https://bazel.build/query/guide) | Trace dependency paths, reverse dependencies within a bounded universe, and build rules that produce generated files. Use equivalent project tooling or manifest inspection rather than requiring Bazel. |
| [Agent Skills specification](https://agentskills.io/specification) | Use portable frontmatter, matching directory and skill names, and relative links to optional scenarios. |

## Manual check

Use the [manual scenarios](references/manual-scenarios.md) to verify evidence citations, authority decisions, impact classification, and coverage limits.

## License

MIT. See [LICENSE](LICENSE).
