# Performance Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for evidence-led performance work: define a representative workload, establish a baseline, attribute cost, make a bounded change, and validate without unsafe load generation.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill performance-blueprint
```

Or copy [SKILL.md](SKILL.md), [references/manual-scenarios.md](references/manual-scenarios.md), and [LICENSE](LICENSE) into the agent's documented skill directory.

Ask explicitly: “Use Performance Blueprint to investigate this endpoint's p99 regression using our authorized staging fixture.”

## Scope and distinction

This blueprint owns performance questions, measurement design, profiling, benchmark interpretation, and workload safety. It does not own general architecture placement ([Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md)), feature scope/release planning ([Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md)), telemetry contracts ([Observability Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md)), or UI accessibility ([Accessibility Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/accessibility-blueprint/SKILL.md)).

## Sources and adaptations

| Reference | Adaptation in this skill |
| --- | --- |
| [Google SRE, Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | Four user-facing signals, symptom vs. cause, tail distributions, simple actionable evidence; adapted as a performance investigation workflow rather than an alerting prescription. |
| [Grafana k6, open and closed models](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/) | Requires choosing and documenting an offered-load model; avoids mistaking closed-loop slowdown for capacity. |
| [Grafana k6, thresholds](https://grafana.com/docs/k6/latest/using-k6/thresholds/) | Uses explicit pass/fail and abort thresholds, while requiring project-owned targets rather than generic numbers. |
| [web.dev, Web Vitals](https://web.dev/articles/vitals) | Separates field user experience from lab regression evidence and uses current Core Web Vitals terminology without making web assumptions for non-web systems. |
| [Agent Skills specification](https://agentskills.io/specification) | Portable package layout, frontmatter, relative resource links, and independent installation. |

## Companions

Use [Configuration Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md) for deploy-varying limits and flags, [Integration Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) for provider behavior, and [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for data and authorization boundaries. None is a prerequisite.

## Manual scenarios

See [references/manual-scenarios.md](references/manual-scenarios.md). Scenarios use synthetic data and disposable or explicitly authorized staging targets; they are not evidence of production performance.

## License

MIT. See [LICENSE](LICENSE).
