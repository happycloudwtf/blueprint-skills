---
name: data-pipeline-blueprint
description: >-
  Guides the design, review, and operation of bounded import, export, migration feed, or ETL/data
  movement pipelines. Use when data must be extracted, transformed, validated, checkpointed,
  retried, replayed, or reconciled. Do not use as a substitute for SQL query semantics, provider
  integration contracts, or asynchronous event delivery architecture; hand those boundaries to
  their owning skills.
license: MIT
---

# Data Pipeline Blueprint

Use [State Integrity](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/state-integrity-blueprint/SKILL.md) for correctness of a business mutation under concurrent/repeated operations; this skill owns multi-stage extraction, transformation, checkpoints, partial-run retry and aggregate reconciliation.

Make data movement observable, restartable and reconcilable. Design for partial completion and ambiguous failures; a completed job or successful API response alone does not prove that all intended records arrived correctly.

## When to use and when not to use

- Use for batch/stream imports, exports and ETL/ELT flow design; restartable backfills; data synchronization; and pipeline correctness, recovery or reconciliation reviews.
- Use [SQL Query](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/sql-query-blueprint/SKILL.md) for the correctness and safety of a specific query against a known schema. This skill owns the end-to-end movement contract.
- Use [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) for a provider/API/webhook adapter, authentication, rate limits and remote failure contract.
- Use [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) for asynchronous event identity, delivery, ordering, consumer deduplication and replay. A batch pipeline is not automatically an event architecture.
- Use [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) for canonical fact ownership, schema invariants and database migration design.

## Inputs and boundaries

Collect source/target owners and contracts; extraction scope and watermark semantics; expected volume, cadence and latency; transformation rules and versions; validation and rejection policy; duplicate and identity semantics; consistency/atomicity requirements; retry and replay authorization; destination side effects; reconciliation signals; retention/privacy constraints; and operational owner, limits and stop procedure. Record what is measured versus estimated.

This skill owns pipeline-level correctness and recovery design. It does not authorize production reads/writes, choose domain rules, implement database query semantics, define provider APIs, or specify event-broker guarantees. Require explicit approval and a confirmed target before live operation.

## Workflow

1. **Map the flow.** Draw source → extraction → transform → validation/quarantine → load/delivery → reconciliation. Name boundaries, owners, identity keys, schemas/contracts, batch or partition grain, and records intentionally excluded.
2. **Specify semantics.** Define snapshot versus incremental behavior, source-of-truth, watermark/cursor, time zone and late-arrival rules, ordering scope, transformation version, null/default behavior, deduplication and delete propagation. State whether destination updates are append, upsert, replace, or tombstone.
3. **Set validation and error policy.** Define row and batch checks, required fields, referential/domain checks, accepted tolerance, reject/quarantine format, privacy-safe diagnostics and who resolves rejects. Never silently drop, coerce or partially accept records beyond an approved policy.
4. **Design restartability.** Place checkpoints only at boundaries whose preceding effects are durable. Specify checkpoint key, transaction/commit ordering, lease/concurrency behavior, and how to restart after crashes between read, write, acknowledgment and checkpoint. Make retries idempotent with stable operation identity or safe destination semantics; if an external result is ambiguous, reconcile before repeating side effects.
5. **Handle partial completion.** Define per-record, per-partition and whole-run status; retryable versus permanent failures; bounded attempts/backoff; poison isolation; cancellation; and whether a run resumes, rolls back, compensates or awaits review. Preserve the failed input identity and transformation version without leaking sensitive payloads.
6. **Reconcile independently.** Compare source selection counts with extracted, accepted, rejected, written and deduplicated counts. Add value-level or aggregate checks appropriate to risk (keys, totals, checksums, ranges, null rates). Explain expected lag, late data and legitimate count differences; counts alone do not establish semantic equality.
7. **Bound operations.** Set throughput/concurrency, memory, storage, API quota, runtime and cost limits; estimate impact; provide dry-run/preview where meaningful; name an abort threshold, operator, alert and recovery owner. Do not launch live or high-volume processing without authorization.
8. **Verify and report.** Use synthetic data and the existing harness to inject duplicate input, malformed rows, late data, transform changes, timeout, crash before/after destination commit, and checkpoint/restart. Report what actually ran and keep untested source/target guarantees visible.

## Expected result

Provide a pipeline map and contract; source/target ownership; selection/watermark and transform rules; identity/idempotency and checkpoint strategy; validation/reject policy; partial-failure/replay path; reconciliation equations and tolerances; operational bounds/stop criteria; test evidence and unresolved decisions. Keep implementation/query details in their owning records and link them.

## Limitations

Mock tests cannot prove remote source snapshots, destination atomicity, scheduler exclusivity or provider delivery guarantees. Mark these BLOCKED or unverified until supported by authorized environment evidence. Do not equate equal counts with equal content, or a job marked successful with complete business correctness.

## Sources and handoffs

- [Airflow best practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html) informs idempotent tasks and retry-safe data handling; adapt to the project's scheduler rather than requiring Airflow.
- [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) owns fact semantics, storage invariants and migration compatibility.
- [SQL Query](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/sql-query-blueprint/SKILL.md) owns individual query correctness, plans and bounded SQL writes.
- [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) owns external adapter/auth/API behavior; [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) owns message delivery contracts and consumer behavior.
- [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) owns metric/log/alert contracts; use it when pipeline signals need standardized operational ownership.

## Completion evidence

- **PASS** when the selected scope, accepted/rejected/written counts and reconciliation checks match the independent fixture/oracle, and a permitted restart/retry preserves the intended effects.
- **FAIL** when records are silently lost/duplicated, checkpoints skip uncommitted work, invalid data bypasses policy, or reconciliation exceeds an approved tolerance.
- **BLOCKED** when source snapshot/identity, target atomicity, retry safety, operation authorization or an owner decision is missing; name it explicitly.
- **N/A** for a failure mode or metric outside the pipeline's scope, with reason. Planned or mock-only evidence does not prove remote guarantees.
