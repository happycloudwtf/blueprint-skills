# Privacy Governance Blueprint

A portable method for mapping data purpose, minimization, access, retention, de-identification and deletion evidence across a data lifecycle. It is not legal advice or a compliance certification.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill privacy-governance-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, and `LICENSE` together; the package has no runtime dependencies.

## Use it

- “Map where a user's contact details flow, why each copy exists, who can access it, and how deletion behaves after backup restore. Use synthetic examples and flag legal decisions for counsel.”
- “Review a proposed analytics export for purpose limitation and data minimization. Do not claim compliance or access live records.”

Use [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for defensive implementation, [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) for storage mechanics, and qualified privacy/legal review for jurisdiction-specific obligations.

## Research and adaptations

- [NIST Privacy Framework](https://www.nist.gov/privacy-framework) informed the voluntary privacy-risk and lifecycle approach; this package does not claim legal compliance.
- [Agent Skills specification](https://agentskills.io/specification) informed package structure and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
