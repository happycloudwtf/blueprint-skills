# CI/CD Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for stack-neutral continuous integration and delivery pipelines: fast feedback, canonical immutable artifacts, scoped permissions, promotion policy, and evidence.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill ci-cd-blueprint
```

Or place [SKILL.md](SKILL.md) and this README in the agent's documented skill directory.

## Scope

This skill covers pipeline design and review from change trigger through a deployment handoff. It does not choose the application's test strategy or perform runtime rollout/rollback.

## Sources and adaptations

| Reference | Adaptation |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Portable package structure, frontmatter, and relative progressive-disclosure links. |
| [DORA: Continuous integration](https://dora.dev/capabilities/continuous-integration/) | Frequent integration, quick reliable feedback, canonical repeatable builds, and prompt broken-build response. |
| [DORA: Continuous delivery](https://dora.dev/capabilities/continuous-delivery/) | Distinguish continuous delivery from continuous deployment and connect automation to deployability and reliability. |
| [GitHub Actions: Secure use](https://docs.github.com/en/actions/reference/security/secure-use) | Generalized least privilege, untrusted-input isolation, secret handling, dependency pinning, and protected environments without requiring GitHub. |

## Companion skills

- [Testing Quality Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) — what to test and why.
- [Deployment Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) — runtime exposure, health gates, and recovery.
- [Configuration Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md) — configuration ownership and safe changes.
- [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) — identity, permissions, and security requirements.
- [Observability Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) — pipeline and runtime evidence.

## Manual scenarios

See [references/manual-scenarios.md](references/manual-scenarios.md). These are review prompts, not claims that a project has passed them.

## License

MIT. See [LICENSE](LICENSE).
