# Project Specification Blueprint

An agent-agnostic skill for turning a large body of existing project documentation or new project requirements into an evidence-traceable technical specification. It distinguishes current and historical behavior, approved decisions, proposals, and unresolved conflicts, then creates a handoff for implementation without silently inventing requirements or roadmap commitments.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill project-specification-blueprint
```

Or copy this directory into the skills location supported by the agent. Keep `SKILL.md`, `assets/`, `references/`, and `LICENSE` together.

## Use it

- “Review this legacy admin-panel documentation set. Build a source inventory and draft a technical specification for the new agreed requirements. Separate verified current behavior, historical behavior, approved decisions, and unresolved conflicts. Do not edit implementation or mark anything approved.”
- “Turn these discovery notes into a draft technical specification for a new service. Cite each requirement to its source or mark it as an open decision. Route architecture and API questions to the right owners.”

Use [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) for documentation corpus navigation and authority, [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) for implementation slices and acceptance evidence, [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) for structural boundaries, and [Project Roadmap Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-roadmap-blueprint/SKILL.md) only when approved work needs roadmap placement. Route detailed domain contracts to their respective skills; this skill coordinates those handoffs and keeps requirements traceable.

## Research and adaptations

- [ISO/IEC/IEEE 29148:2018](https://standards.ieee.org/standard/29148-2018.html): informed treating requirements as managed lifecycle artifacts with verification and traceability, without reproducing the standard.
- [arc42](https://docs.arc42.org/home/): informed optional prompts for goals, stakeholder expectations, constraints, context, and system scope; the skill does not impose the full template.
- [GitHub Spec Kit](https://github.com/github/spec-kit): informed separating specification from implementation planning and task generation.
- [Agent Skills specification](https://agentskills.io/specification): informed the skill package structure and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
