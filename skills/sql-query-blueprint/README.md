# SQL Query Blueprint

An independent Agent Skill for query correctness, evidence-backed tuning, and bounded SQL data changes. It links query results to the project's operational and schema records instead of leaving them in chat.

```bash
npx skills add happycloudwtf/blueprint-skills --skill sql-query-blueprint
```

Try: “Check why this report join duplicates orders; use staging only and save the verified finding next to the query.” Expect a row-grain check before optimization. For a bulk production update request without execution approval, expect a preview and recovery plan, not a live write.

## References

- [Agent Skills specification](https://agentskills.io/specification): portable metadata and standalone installation.
- [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/current/sql-explain.html): distinguishes estimated plans from actual execution and motivates checking the target engine and version before using plan options.

Related skills: [Database Operations](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/database-operations-blueprint) owns endpoint, access and recovery records; [Data Model](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/data-model-blueprint) owns the table contract; [Redis](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/redis-blueprint) owns cache invalidation when SQL writes change cached data.
