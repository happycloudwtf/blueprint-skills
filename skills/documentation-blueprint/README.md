# Documentation Blueprint

An agent-agnostic skill for useful, discoverable, accurate living documentation. It keeps project documentation in a dedicated directory such as `docs/` or `.docs/`, connects it through meaningful navigation, and helps teams maintain authoritative content alongside code.

The root README remains a concise entry point. Files required at specific locations by hosting platforms, tools, or project policy stay there. For existing projects, inventory links and consumers before moving documents, preserve private context, and update navigation and redirects as needed.

## Install

### `npx skills`

```bash
npx skills add happycloudwtf/blueprint-skills --skill documentation-blueprint
```

### Manual

Copy `SKILL.md` into the skills directory supported by your agent, such as `.claude/skills/documentation-blueprint/`, `.agents/skills/documentation-blueprint/`, or `.github/skills/documentation-blueprint/`.

Browse the full collection in the [Blueprint catalog](https://github.com/happycloudwtf/blueprint-skills/blob/main/BLUEPRINTS.md). Nearby skills include [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/codebase-blueprint), [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/feature-blueprint), [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/ui-consistency-blueprint), and [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/api-contract-blueprint).

## Activation example

> Use Documentation Blueprint after this API change. Find the source of truth, update the task guide and reference only where needed, test every changed example, and report stale links or claims.

## Research and adaptations

- [Context Engineering Kit Docs](https://github.com/NeoLabHQ/context-engineering-kit/tree/master/plugins/docs): adapted living documentation, documentation debt reduction, user-task prioritization, automation where it adds value, and link/example validation.
- [Diátaxis](https://diataxis.fr/): adapted tutorial, how-to, reference, and explanation as reader-intent modes without treating them as rigid templates.
- [C4 model](https://c4model.com/diagrams): adapted proportionate context/container/component/code views; most projects need fewer views than the full model.
- [arc42](https://docs.arc42.org/home/): adapted architecture concern prompts, including context, solution ideas, patterns, and deployment, as a checklist rather than a mandatory form.
- [MADR](https://adr.github.io/madr/) and [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): adapted focused ADRs that preserve context, alternatives, consequences, and status.

## Manual smoke check

In a disposable project, move eligible root-level guides into `docs/` while keeping the root README and tool-required files in place; verify that the README leads through the index to every maintained page and that related pages link meaningfully. Check old and new paths, relative links and anchors, and repeat with an existing `.docs/` directory. Follow one changed task end to end and run every changed command/example. Record the environment and observed result.

## License

MIT. See [LICENSE](./LICENSE).
