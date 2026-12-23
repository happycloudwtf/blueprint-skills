# Domain Modeling Blueprint

A portable method for establishing business language, concepts, invariants and context ownership before mapping them to storage, APIs, architecture or UI.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill domain-modeling-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, and `LICENSE` together; the package has no runtime dependencies.

## Use it

- “Define the terms and business rules for account closure. Separate confirmed retention policy from assumptions and map which domain owns each decision.”
- “These teams use ‘reservation’ differently. Compare examples, identify context boundaries, and list decisions that need an owner.”

Use [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) to map confirmed rules to persistence and migrations, [API Contract](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) for caller-visible semantics, and [Workflow](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/workflow-blueprint/SKILL.md) for operational state transitions. None is required to use this package.

## Research and adaptations

- [Domain-Driven Design reference](https://www.domainlanguage.com/ddd/reference/) informed shared language and context boundaries; this skill does not require a specific service architecture.
- [Agent Skills specification](https://agentskills.io/specification) informed the package format and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
