---
name: sql-query-blueprint
description: Writes, reviews, and tunes SQL queries and plans safe data changes against a known schema. Use for joins, reports, pagination, index candidates, execution plans, or bulk updates. Use Database Operations for provisioning and access, and Data Model for schema ownership and migrations.
license: MIT
---

# SQL Query Blueprint

## 1. Establish the target and outcome

Use [Data Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-pipeline-blueprint/SKILL.md) when the task spans extraction, transformation, checkpoints, partial retries, and source-to-target reconciliation; this skill remains responsible for the individual query's semantics, plan, and safe execution against a known schema.

Read project instructions, the database inventory/runbook, and the applicable schema or migration files. Confirm engine, version, environment, database, schema, qualified tables/views, table purpose, keys, constraints, indexes, and expected row grain. Use the approved access route and least-privileged role; never infer the production target from a default connection or copy credentials from configuration into the answer. Separate query design, read-only inspection, and execution of writes; each has its own scope.

Keep the investigation narrow: read the relevant runbook and schema sections only, and load a companion skill only when the query task crosses into its ownership. Do not dump the whole schema, load all related skills, or repeatedly inspect unchanged sources.

## 2. Write for correctness first

State the expected result and edge cases before tuning. Check join cardinality, duplicate rows, NULLs, missing relationships, tenant scope and authorization, timezone boundaries, precision, and deterministic ordering where relevant. Bind values using the project driver; allowlist dynamic identifiers and sort directions instead of interpolating unchecked input. Test representative cases with synthetic fixtures or authorized sanitized data; do not export live rows for convenience.

## 3. Verify performance and write safety

- Start with a non-executing plan supported by the actual engine and version. Compare estimates, actual rows where safely measured, scans, join costs, sorting, I/O and runtime under comparable data and parameters. An actual execution plan (such as PostgreSQL `EXPLAIN ANALYZE`) runs the statement; do not use it on live writes or side-effecting queries. Even read-only analysis can consume resources. Prefer staging with representative distributions and a bounded workload.
- Evaluate index candidates against existing indexes, common filters/order, write cost, disk use, and build locks. Hand DDL and migration sequencing to Data Model and operational rollout to Database Operations. Do not create an index solely because a scan appears in one plan.
- For bulk writes, prepare a bounded preview with the same predicate and an expected count/range, a concurrency-safe way to target and recheck the intended rows, a transaction or resumable batch strategy supported by the engine, abort limits, and post-change checks. Account for triggers, cascades, replication lag and side effects that rollback may not undo. Specify recovery after commit. Rehearse off production, and do not run live mutations without explicit authorization for the exact target and operation.
- Use the application's normal write path for business actions. Before a separately approved direct repair or backfill, identify bypassed validation, audit, event/outbox publication, and cache invalidation. If affected, consult [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) or [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) for reconciliation; stop at a proposal if the repair and verification path is not established. For generated load rather than a bounded query check, use [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) in an approved isolated environment.

## 4. Leave the work recoverable

In read-only or advice-only mode, keep files and systems unchanged; report evidence and the suggested record update instead.

After a decision or meaningful finding, update the existing query source, schema documentation, or change record in the same work slice. Record the environment, database and qualified objects, business purpose, expected result or affected-row bound, change or migration path, sanitized evidence, status, owner and next action. Link the project's endpoint/access runbook ([Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md)), table semantics and migrations ([Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md)), and key/invalidation contract ([Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md)) when writes change cached data or bypass normal invalidation. Do not duplicate credentials, connection strings, or raw query output.

Use [Documentation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) and [Context Memory](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/context-memory-blueprint/SKILL.md) as optional companions: make exact paths discoverable from the existing project entry point, and before handoff or after context reset, re-read the saved record and recheck the target before any execution. Preserve confirmed decisions, verified observations, and untested assumptions as separate statuses. If the necessary access or evidence is missing, return the proposed query and verification steps, not a claim that it ran.


## Completion evidence

- Provide target/schema, query rationale, correctness/performance evidence and execution limits.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
