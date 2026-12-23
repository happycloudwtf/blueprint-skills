---
name: state-integrity-blueprint
description: >-
  Protects mutable business state and value-bearing operations against invalid transitions,
  concurrent updates, retries, duplicate requests/events, partial failures, and stale replicas
  across databases, caches, and service instances. Use when correctness depends on preserving an
  invariant under concurrency or recovery. Do not use to define domain terminology, storage
  schemas, database operating procedures, or event delivery contracts.
license: MIT
---

# State Integrity Blueprint

State is correct only when an authoritative transition preserves its invariant under retries, races and partial failure. A successful request, cache write or event acknowledgment does not by itself prove the business state is correct.

## When to use and when not to use

- Use for mutable balances, inventory, permissions, entitlements, game currency/rewards, workflow flags, counters, reservations, replicated state, and any operation vulnerable to races, duplicate delivery or mid-operation failure.
- Use [Domain Modeling](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/domain-modeling-blueprint/SKILL.md) to decide what a business fact or invariant means; this skill protects an approved invariant.
- Use [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) for fact ownership, schema constraints and migrations; use [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) for engine operations and recovery procedures.
- Use [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) for cache/key/atomic primitive details; use [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) for message delivery/ordering and consumer contracts.
- Use [Data Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-pipeline-blueprint/SKILL.md) for staged imports, checkpoints and aggregate reconciliation. This skill concerns correctness of a state transition, not end-to-end data movement.

## Inputs and boundaries

Collect the approved invariant and owner; authoritative state location; operation and all effects; concurrency/replica/cache topology; transaction or atomicity limits; idempotency key scope and retention; retry and ordering behavior; failure points before/after each write or acknowledgment; compensation/reconciliation authority; consistency and staleness tolerance; and safe synthetic test environment. Identify whether external systems or live mutations are explicitly authorized; default to read-only design and isolated tests.

This skill owns transition integrity across cooperating storage/services. It does not define the business rule, choose the schema/DB engine, prescribe a broker, or authorize production mutations. Do not claim global exactly-once execution; state the actual atomic boundary and how duplicates are made harmless.

## Workflow

1. **Write the invariant.** State the before/after relation, units, limits, permitted transitions and forbidden outcomes. Include concrete examples such as “one request ID can debit at most once” or “available stock never drops below zero.” Confirm the rule with its owner; unresolved meaning is BLOCKED.
2. **Name the authority.** Identify the single authority for each mutable fact and the commit point. Map replicas, caches, projections and event logs as authoritative, derived, or advisory; describe staleness and rebuild/reconciliation behavior.
3. **Map the operation.** Draw read → validate → reserve/lock → durable commit → external effect/ack → projection/cache update. Mark every crash/timeout boundary and which effects may have occurred despite a lost response.
4. **Choose an atomic/idempotent boundary.** Reuse native transactions, conditional writes, compare-and-set, unique constraints, fencing/version checks or idempotency records as appropriate. Scope keys to actor/operation/resource, define expiry and replay behavior, and ensure concurrent requests cannot both pass a stale read. Avoid exactly-once claims beyond the demonstrated boundary.
5. **Handle multi-system effects.** Choose a durable handoff/outbox, retry-safe command, saga/compensation, or reconciliation process only where needed. Define compensation owner and whether it is safe after partial success. Treat cache invalidation/projection as repairable derived work unless it is explicitly authoritative.
6. **Define reconciliation and repair.** Establish independent evidence (ledger totals, operation IDs, source/target sets, version watermarks, invariant queries) and tolerances. Specify who can stop writes, repair, reverse, or quarantine state. Do not automatically “fix” ambiguous production state without owner approval.
7. **Test adversarially with synthetic state.** Run simultaneous identical and conflicting requests, duplicate/reordered events, timeout after commit, crash between each effect, retry after lost acknowledgment, cache loss/staleness, and competing service instances. Assert invariant and exact durable effects after restart/reconciliation. Include both web request and plugin/server or worker scenarios when relevant.
8. **Report observed evidence.** Record test setup, number/order of concurrent attempts, injected failure point, durable records before/after, deduplication result, reconciliation outcome, and untested production guarantees. Separate a unit-test simulation from a real datastore's transaction semantics.

## Expected result

Provide invariant and owner, authority/derived-state map, commit/idempotency boundary, failure/interleaving table, multi-system recovery/compensation plan, synthetic negative tests and exact assertions, reconciliation method, actual evidence, and open assumptions.

## Limitations

An in-memory fake or single-process test cannot prove database isolation, distributed lock fencing, broker redelivery, or cross-region consistency. Confirm guarantees against the actual engine/service contract and an authorized isolated integration environment. Treat any unverified production-wide claim as BLOCKED or N/A, never assumed PASS.

## Sources and handoffs

- [AWS Well-Architected: make mutating operations idempotent](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_prevent_interaction_failure_idempotent.html) informs safe retry design; it does not prescribe one storage mechanism.
- [Domain Modeling](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/domain-modeling-blueprint/SKILL.md) owns business meaning; [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) owns persisted facts and schema evolution.
- [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) owns database administration; [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) owns cache primitives and lifecycle.
- [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) owns message contracts/delivery; [Data Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-pipeline-blueprint/SKILL.md) owns staged data movement and run-level reconciliation.

## Completion evidence

- **PASS** when the approved invariant holds under duplicate and concurrent synthetic operations and injected partial failures, durable effects are counted independently, and the actual persistence boundary is identified.
- **FAIL** when tests produce double debit/credit/grant, lost updates, invalid transitions, unbounded divergence, or an unreconciled partial effect.
- **BLOCKED** when invariant ownership, datastore semantics, idempotency scope, safe test environment, or repair authority is unknown; state the specific dependency.
- **N/A** for a failure mode outside the transition's topology, with reason. A successful handler response is not state-integrity PASS.
