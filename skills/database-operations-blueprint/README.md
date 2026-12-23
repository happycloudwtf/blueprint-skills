# Database Operations Blueprint

An independent Agent Skill for operating SQL databases and recording where they live, how approved access works, what they serve, and how to restore them. Includes a reusable runbook template.

```bash
npx skills add happycloudwtf/blueprint-skills --skill database-operations-blueprint
```

Try: “Plan staging PostgreSQL and a private pgAdmin if needed. Save the access route and explain which tables support orders.” Expect a discoverable runbook, links to schema/migrations, and untested recovery marked as such. A fresh session should find the record without chat; a public repo must not expose private endpoint details.

### Example handoff (fictional)

Project `AGENTS.md` links to `docs/operations/databases.md#staging-orders`. That section identifies staging PostgreSQL, the `orders` database, and `sales.orders` as the order lifecycle record. It links to the owning migration and says to request the staging reader role and connect through the approved gateway. The endpoint is resolved through an approved restricted inventory; the password is not in the runbook. Mark the route **decided, not verified** until an authorized read-only check succeeds. If Redis caches order summaries, link the corresponding key family and its invalidation rule rather than copying them into the SQL runbook.

## References

- [Agent Skills specification](https://agentskills.io/specification): portable metadata and on-demand assets.
- [PostgreSQL Backup and Restore](https://www.postgresql.org/docs/current/backup.html): distinguishes logical, filesystem and point-in-time approaches; select procedures for the actual engine/provider.
- [phpMyAdmin setup](https://docs.phpmyadmin.net/en/latest/setup.html): admin UI setup, authentication choices, and the separate responsibility of database grants.

Related skills: [Data Model](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/data-model-blueprint) owns tables and invariants; [SQL Query](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/sql-query-blueprint) owns query behavior; [Redis](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/redis-blueprint) owns cache state tied to SQL data.
