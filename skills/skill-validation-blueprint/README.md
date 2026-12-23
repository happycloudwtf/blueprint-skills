# Skill Validation Blueprint

A portable method for authoring and assessing Agent Skills across clients. It separates package/static checks from model behavior and uses existing validators, tests, evaluation tools, and independent oracles rather than implementing another checker.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill skill-validation-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, `LICENSE`, and any package resources together. The skill links to the collection's optional validation tools; it does not require them to load.

## Use it

- “Review this skill's triggers against nearby skills. Identify ambiguous selection and write positive, negative, blocked, and regression cases with independent expected results.”
- “Assess the regression report. Separate validator results from observed client behavior and identify what evidence would establish a behavioral fix.”

Use [Testing & Quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) for the application's test strategy, and [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) for pipeline gates. This skill focuses on skill package quality and instruction behavior.

## Research and adaptations

- [Agent Skills specification](https://agentskills.io/specification) informed metadata and progressive disclosure guidance.
- The Blueprint collection's [quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/docs/QUALITY.md) and [evaluation](https://github.com/happycloudwtf/blueprint-skills/blob/main/evals/README.md) guides inform distinctions between static checks, model evaluation and independent review.

## License

MIT. See [LICENSE](LICENSE).
