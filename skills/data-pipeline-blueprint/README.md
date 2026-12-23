# Data Pipeline Blueprint

A portable guide to designing and verifying imports, exports and ETL/data movement with validation, checkpoints, retry-safe recovery and independent reconciliation.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill data-pipeline-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, and `LICENSE` together. No pipeline framework or runtime package is required.

## Use it

- “Plan a restartable import from a vendor export. Define the watermark, duplicate handling, invalid-row quarantine, partial retry, and reconciliation evidence. Do not run it.”
- “Review why yesterday's export reports success but is short by 23 rows. Compare stage counts and checkpoint boundaries without accessing production.”

Use [SQL Query](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/sql-query-blueprint/SKILL.md) for individual SQL semantics, [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) for provider boundaries, and [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) for asynchronous message delivery guarantees. These are optional, bounded handoffs.

## Research and adaptations

- [Apache Airflow best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html) informed retry/idempotency and task-boundary guidance; the skill is scheduler-neutral.
- [Agent Skills specification](https://agentskills.io/specification) informed packaging and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
