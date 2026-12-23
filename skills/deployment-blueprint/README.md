# Deployment Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for stack-neutral runtime rollout and recovery: controlled exposure, health evidence, compatible state transitions, abort decisions, rollback, roll-forward, and restore.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill deployment-blueprint
```

Or place [SKILL.md](SKILL.md) and this README in the agent's documented skill directory.

## Scope

This skill begins with an approved artifact or runtime configuration and ends with verified exposure or recovery. It does not define the test suite or CI pipeline. A build passing CI is an input, not runtime health evidence.

## Sources and adaptations

| Reference | Adaptation |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Portable package structure, frontmatter, and relative references. |
| [Google SRE Workbook: Canarying Releases](https://sre.google/workbook/canarying-releases/) | Canary/control concepts, small exposure, representative signals, absolute SLO checks, and avoiding misleading aggregate telemetry. |
| [AWS: Blue/Green Deployments](https://docs.aws.amazon.com/whitepapers/latest/blue-green-deployments/welcome.html) | Traffic switching and rollback trade-offs, adapted without requiring AWS or ignoring data-tier effects. |
| [AWS Builders' Library: Ensuring rollback safety](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) | Mixed-version verification, prepare/activate sequencing, bake periods, and explicit upgrade/downgrade rehearsal. |

## Companion skills

- [Testing Quality Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) — confidence before release and recovery tests.
- [CI/CD Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) — artifact identity, promotion, and delivery permissions.
- [Observability Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) — health signals, dashboards, alerts, and audit evidence.
- [Configuration Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md) — runtime configuration and flag safety.
- [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) — authorized access and sensitive-data controls.

## Manual scenarios

See [references/manual-scenarios.md](references/manual-scenarios.md). These are review prompts, not claims that a project has passed them.

## License

MIT. See [LICENSE](LICENSE).
