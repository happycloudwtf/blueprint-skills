# Testing Quality Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for designing and reviewing stack-neutral testing strategy. It helps teams choose evidence by risk, keep tests deterministic and maintainable, and report verified confidence without prescribing a framework.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill testing-quality-blueprint
```

Or place [SKILL.md](SKILL.md) and this README in the agent's documented skill directory.

## Scope

This skill covers quality risks, test levels and sizes, fixtures and environments, accessibility/performance/resilience/security checks, compatibility, flake management, and evidence. It does not define a CI pipeline or runtime rollout/rollback procedure.

## Sources and adaptations

| Reference | Adaptation |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Required frontmatter, portable directory shape, progressive-disclosure links, and stack-neutral instructions. |
| [Google SWE Book: Testing Overview](https://abseil.io/resources/swe-book/html/ch11.html) | Separate test scope from test size; favor hermetic, readable, deterministic tests; treat flakiness and coverage as quality concerns rather than blindly prescribed ratios. |
| [GOV.UK: Quality assurance](https://www.gov.uk/service-manual/technology/quality-assurance-testing-your-service-regularly) | Include usability/accessibility, performance, security, exploratory, and regular automated testing as team-wide quality work. |

## Try it

Ask: “Use Testing Quality Blueprint to choose regression tests for a booking flow that sometimes submits twice.” See the [manual scenarios](references/manual-scenarios.md) for prompts and review criteria.

## Companion skills

- [CI/CD Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) — pipeline triggers, gates, artifacts, permissions, and feedback.
- [Deployment Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) — runtime rollout, health verification, rollback, and recovery.
- [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) — caller-visible interface compatibility.
- [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) — security requirements and authorized verification.
- [Observability Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) — signals used to assess test and runtime behavior.

## License

MIT. See [LICENSE](LICENSE).
