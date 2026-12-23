# State Integrity Blueprint

A cross-platform method for preserving approved business invariants across concurrency, retries, duplicate events, caches, multiple service instances, and partial failure.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill state-integrity-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, and `LICENSE` together. The method does not require a particular database, broker or game engine.

## Use it

- “Prevent two simultaneous web requests from spending the same account balance. Define the durable commit point, duplicate-request behavior, crash-after-commit test, and reconciliation evidence.”
- “A game reward event may be delivered twice to two server instances. Verify one durable grant per operation ID and test a lost acknowledgment and retry.”
- “An inventory service updates SQL and a cache. Identify authority, partial-failure handling, repair owner, and a synthetic stale-cache test.”

Use [Domain Modeling](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/domain-modeling-blueprint/SKILL.md) for business rules; [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md), [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md), and [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) for persistence mechanics; [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) and [Data Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-pipeline-blueprint/SKILL.md) for delivery and movement boundaries.

## Research and adaptations

- [AWS Well-Architected idempotent operations](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_prevent_interaction_failure_idempotent.html) informed retry-safe mutations and bounded guarantees.
- [Agent Skills specification](https://agentskills.io/specification) informed package structure.

## License

MIT. See [LICENSE](LICENSE).
