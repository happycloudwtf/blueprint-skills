# Obsidian Integration Blueprint

Connect project knowledge and documentation workflows to Obsidian without duplicating authoritative facts or embedding another vendor's skills.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill obsidian-integration-blueprint
```

Or copy this package to the project skill root supported by the client. No Obsidian package, plugin, executable, account or network is required to install Blueprint itself. When explicitly needed, follow the [companion setup](references/setup.md) for pinned, project-scoped installation and update review.

## Use it

- “Make a Bases view of existing project roadmap notes without keeping tasks twice.”
- “Build a Canvas linking the verified module documents, distinguishing proposed dependencies.”
- “Check an authorized vault's wiki links and aliases; the Obsidian CLI is absent, do not sync anything.”
- “Review and install only the missing official Markdown and Canvas skills after choosing a revision.”

The companion route and verification contract are in [SKILL.md](SKILL.md). The optional [read-only inventory/comparison helper](scripts/README.md) checks selected skill directories against a pinned local Git source; it does not install or activate them.

## Research and adaptations

- [Official Obsidian Agent Skills repository](https://github.com/obsidianmd/obsidian-skills): official names, installation paths and optional companion responsibilities.
- [Agent Skills specification](https://agentskills.io/specification): portable package structure.
- [Obsidian Help](https://help.obsidian.md/): consult the relevant version-specific format and client documentation when implementing or testing a vault.

This package does not reproduce upstream format or API instructions. The user must authorize any installation, vault sync or publication separately.

## License

MIT. See [LICENSE](LICENSE).
