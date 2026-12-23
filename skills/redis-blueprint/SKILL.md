---
name: redis-blueprint
description: Decides whether Redis is needed and designs key lifecycles, caching, sessions, rate limits, or Redis-backed messaging with explicit failure behavior. Use for key design, TTL, invalidation, eviction, memory, persistence, or Redis operations. Use Data Model for relational truth and Database Operations for SQL infrastructure.
license: MIT
---

# Redis Blueprint

Use [State Integrity](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/state-integrity-blueprint/SKILL.md) when a cache/Redis mutation participates in a business invariant across retries or multiple stores; this skill owns Redis keys, commands, TTL, eviction and cache consistency mechanics.

## 1. Justify Redis and classify the workload

Inspect the application, authoritative storage, existing configuration and measured bottleneck or coordination need. Compare no Redis, query/index improvements, local cache, SQL, and a dedicated broker as applicable. Record the decision even when Redis is not needed. For each candidate, ask what happens if a key expires, is evicted, is stale, is lost on failover, or Redis is unreachable.

Keep discovery proportional: inspect only the affected workload, key family, and its source-of-truth path. Load SQL Query, Database Operations, or Event Architecture only if the selected workload depends on that boundary; do not inventory unrelated Redis keys or recursively load every linked skill.

- **Rebuildable cache:** identify source of truth, freshness limit, cost of rebuild, and how the source survives a cold cache. Do not cache sensitive or authorization-dependent responses across users/tenants.
- **Sessions, rate limits or idempotency:** define expiry and revocation, atomicity boundaries, and an explicit per-endpoint decision to reject, degrade, or continue when Redis is unavailable. Do not use an evictable key as the only guarantee against repeating an irreversible action.
- **Messaging and queues:** distinguish transient Pub/Sub from a retained stream or dedicated broker. Set delivery, retention, acknowledgments, retries, duplicate handling, and recovery expectations. Do not assume persistence, replication or a consumer group provides exactly-once execution. Use [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) for delivery contracts.
- **Authoritative state:** keep critical business records in an appropriate durable store unless Redis is explicitly selected and its loss, failover, backup and restore guarantees are measured against requirements. Do not mix workloads with incompatible loss or eviction requirements just because they have different key prefixes or logical database numbers.

## 2. Design the key contract

Specify namespaced and versioned key patterns using safe synthetic examples; do not embed personal data or secrets. Record value type/format, tenant isolation, owner and consumers, cardinality/size bounds, TTL and when it starts or refreshes, invalidation trigger and ordering, and what happens on misses, stale reads, concurrent fills, failed writes and timeouts. For SQL-backed keys link the owning query/table via [SQL Query](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/sql-query-blueprint/SKILL.md) and the SQL service via [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md). Define how invalidation follows a successful commit, including direct/admin writes and failure between commit and invalidation. Prevent miss storms with bounded rebuilds, and test the concurrency/staleness contract rather than assuming TTL alone is sufficient.

## 3. Set operating limits and test failure modes

Identify environment, engine/provider/version, topology, private access path, TLS and least-privileged ACLs. Set memory and headroom based on workload and deployment (including buffers and persistence overhead where relevant). Choose eviction from loss behavior; `noeviction` protects keys from eviction but can reject writes. Choose no persistence, RDB, AOF, or provider alternatives based on durability goals and verify in isolation. Capture latency, errors, memory, expirations and evictions, fallback/source load and hit/miss or queue backlog as appropriate. Work with [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) and [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md). Test with synthetic keys: normal fill/expiry, stale-data invalidation, memory pressure, outage/cold start, and isolated restore or failover if relied on. Do not flush, run unbounded scans, change live configuration, or conduct live failure tests without explicit scope and approval.

For clustered deployments, verify slot constraints before relying on multi-key atomicity. Check client deadlines and bounded retries; retry only operations safe to repeat after an ambiguous timeout. Do not use TTL as a substitute for a deletion policy covering replicas, backups, and derived copies.

Use [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) only if a generated workload is needed; approval to change Redis does not authorize load testing. When restoring an authoritative source, plan how to isolate or rebuild stale Redis data and verify it before reopening dependent traffic.

## 4. Save the contract and recover it after a reset

In read-only or advice-only mode, leave project records and systems unchanged and report suggested updates with evidence instead.

Update the existing runbook and key catalog immediately when a decision or meaningful finding is confirmed. If none exists and project edits are in scope, adapt [the Redis record template](assets/redis-record.template.md). Link exact paths from the existing documentation index or agent entry point, including the SQL tables/migrations where they are authoritative. Keep observations, approved decisions and pending checks distinct. Record the approved role/access process, evidence date, owner, and next action. Keep restricted endpoints in approved private documentation; store credentials only via approved secret or identity mechanisms. Never include credential-bearing URIs, raw key values, or customer data. If no safe record is writable, report that persistence is blocked and ask where to save it.

Use [Documentation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) and [Context Memory](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/context-memory-blueprint/SKILL.md) as optional companions. Read back the canonical record and pointer; on resume, reread them and recheck the environment and mutable facts before acting. Links aid discovery; no other skill is required.


## Completion evidence

- Provide key contract, invalidation, failure/expiry cases and verification.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
