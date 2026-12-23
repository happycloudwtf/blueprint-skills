# Refactoring Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for behavior-preserving structural change: map dependencies, choose a seam, transform in small steps, verify observable contracts, and remove temporary migration code.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill refactoring-blueprint
```

Or copy [SKILL.md](SKILL.md), [references/manual-scenarios.md](references/manual-scenarios.md), and [LICENSE](LICENSE) into the agent's documented skill directory.

Ask explicitly: “Use Refactoring Blueprint to extract this module without changing its API or retry behavior.”

## Scope and distinction

This blueprint is narrower than [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md): it governs an actual behavior-preserving transformation, not general repository architecture. It is narrower than [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md): it does not define a new capability or approve a behavior change. It also does not replace [Performance Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) for performance claims or [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) for consumer-facing compatibility.

## Sources and adaptations

| Reference | Adaptation in this skill |
| --- | --- |
| [Martin Fowler, Definition of Refactoring](https://martinfowler.com/bliki/DefinitionOfRefactoring.html) | Uses internal restructuring and unchanged observable behavior as the boundary; makes that boundary explicit in planning and reports. |
| [Martin Fowler, Branch by Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html) | Adapts the stable seam, coexisting implementations, gradual migration, and deletion sequence for safe large replacements. |
| [Agent Skills specification](https://agentskills.io/specification) | Portable package layout, matching name/frontmatter, relative links, and independent installation. |

## Companions

Use [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) for changed behavior, [Data Model Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) for schema/data lifecycle, [Event Architecture Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) for event consumers, and [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) for maintained docs. None is a prerequisite.

## Manual scenarios

See [references/manual-scenarios.md](references/manual-scenarios.md). Scenarios use local fixtures and verify equivalence rather than prescribing a language or framework.

## License

MIT. See [LICENSE](LICENSE).
