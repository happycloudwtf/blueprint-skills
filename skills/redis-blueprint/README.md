# Redis Blueprint

An independent Agent Skill for deciding whether to use Redis, what to store, and what happens when data disappears or Redis fails. Includes a service and key contract template.

```bash
npx skills add happycloudwtf/blueprint-skills --skill redis-blueprint
```

Try: “Should we use Redis for catalog results and payment deduplication?” Expect separate treatment of rebuildable results and irreversible actions, with a durable source of truth, documented invalidation and outage behavior, and a safe path to find those decisions after a context reset.

## References

- [Agent Skills specification](https://agentskills.io/specification): portable metadata and on-demand assets.
- [Redis key eviction](https://redis.io/docs/latest/develop/reference/eviction/): informs memory headroom, eviction behavior and the distinction between expiration and memory pressure.
- [Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/): informs workload-specific persistence decisions and isolated recovery checks.

Related skills: [SQL Query](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/sql-query-blueprint) and [Data Model](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/data-model-blueprint) identify the authoritative SQL record; [Database Operations](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/database-operations-blueprint) owns the service access/recovery runbook; [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/event-architecture-blueprint) handles message delivery guarantees.
