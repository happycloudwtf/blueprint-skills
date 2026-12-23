---
name: runtime-lifecycle-blueprint
description: >-
  Designs and diagnoses runtime initialization, readiness, shutdown, reload, asynchronous
  callbacks, timers, cancellation, timeouts, and resource ownership across application, plugin,
  client-session, and distributed-service lifecycles. Use when behavior depends on timing,
  reconnects, component restart, stale references, or cleanup. Do not use merely because code
  compiles or to define event delivery contracts or business workflow state.
license: MIT
---

# Runtime Lifecycle Blueprint

Treat runtime work as a sequence of owned states and generations. Successful compilation or a passing unit test does not prove that callbacks stop after unload, clients survive reconnect, or resources are released on every exit path.

## When to use and when not to use

- Use for process/component/plugin startup and teardown, readiness, reload/reinitialize, timers, callbacks, async tasks, cancellation, timeouts, reconnects, session changes, stale references/IDs, and resource leaks or duplicate callback execution.
- Do not use to define event schemas, ordering or delivery guarantees; hand those to [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md).
- Do not use to define business process states or compensation; use [Workflow](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/workflow-blueprint/SKILL.md).
- Do not use to investigate an unexplained observed failure without reproduction; hand diagnosis to [Debugging](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md).
- Use [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) for measured latency/throughput/resource budgets; use [Testing & Quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) for the broader risk-based test strategy; use [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) for operational signals and alerts.

## Inputs and boundaries

Collect the host/process/component lifecycle and versions; entry points and ownership; readiness meaning; threads/tasks/event loop assumptions; timers and callback registries; resource handles (connections, subscriptions, file/network handles, memory); cancellation/timeout policy; client/session/entity identifier generation; reconnect/restart behavior; expected concurrency; failure logs/traces; and safe test environment. Identify which actions are observations, proposed code changes, or authorized runtime experiments.

This skill owns local runtime lifetime, invalidation and cleanup. It does not establish business truth, broker delivery semantics, or deployment authorization. Model web request/session teardown, a game server plugin unload/player disconnect, and a distributed worker restart with the same lifecycle questions while respecting different host guarantees.

## Workflow

1. **Draw the lifecycle.** List states such as created, initializing, ready, stopping, stopped, failed and reinitializing. Define allowed transitions, who owns each transition, and what “ready” guarantees to callers. Include partial initialization and repeated start/stop.
2. **Trace async work.** For each timer, callback, promise/task, subscription and delayed operation, record creator, owner, cancellation token/handle, timeout, completion path and whether execution can overlap or run again. Distinguish cancellation requested from cancellation completed.
3. **Define generation validity.** On unload, reconnect, session replacement or component restart, invalidate prior work using the host's safe lifetime/generation mechanism. Check that callbacks verify current ownership before mutating state or acting on a reused entity/session ID. Do not retain a naked reference beyond the host-defined lifetime.
4. **Assign resource cleanup.** Pair each acquired connection, listener, timer, task, allocation, lock and handle with one owner and cleanup path. Make stop idempotent. Specify cleanup on partial-start failure, timeout, cancellation, disconnect, normal stop and process interruption; avoid releasing a resource twice or leaving a callback registered.
5. **Analyze races and re-entry.** Inspect interleavings: callback begins as stop runs; two initialization attempts overlap; reconnect arrives before prior disconnect cleanup; retry overlaps original timeout; an ID is reused; reload fires callback twice. State the synchronization or serialization guarantee, not an assumed timing order.
6. **Exercise the actual runtime.** In a disposable host or isolated test runtime, verify startup/readiness, repeated initialize-stop cycles, unload during pending work, cancellation/timeout, reconnect/session replacement, resource counts after teardown, duplicate callback suppression and stale-ID protection. Use deterministic fake clocks/barriers where possible; also run at least one host-level integration check when host behavior is material.
7. **Observe and bound.** Record lifecycle transition, generation and operation ID without sensitive payloads. Use existing Observability signals. Measure leaks, task backlog, callback delay or shutdown duration with representative conditions; hand performance measurement to Performance.
8. **Report verified behavior.** Separate compile/static results from runtime evidence. Include host/version, scenario, observed transitions, pending-work outcome, resource deltas, logs/metrics and untested environmental assumptions.

## Expected result

Provide a lifecycle/state diagram or table, resource-owner/cleanup matrix, async work and invalidation rules, race cases, host/runtime test evidence, observed cleanup/reconnect behavior, signals, and unresolved host-specific guarantees.

## Limitations

Mocks cannot establish host scheduler ordering, callback threading, engine object lifetime, browser suspension, or remote disconnect timing unless those semantics are faithfully represented. A passing compile or isolated test is not runtime PASS for an untested host. Report such checks BLOCKED or N/A with the missing host/runtime evidence.

## Sources and handoffs

- [MDN AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal) informs cancellation-signal composition and timeout concepts for web APIs; it is an example, not a required API.
- [AWS Well-Architected Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) informs failure detection, recovery and tested operational behavior across services.
- [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) owns event identity/delivery; [Debugging](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md) owns evidence-based root-cause diagnosis.
- [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md), [Testing & Quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md), and [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) own their corresponding cross-cutting methods.

## Completion evidence

- **PASS** when lifecycle transitions and resource owners are explicit, the actual relevant runtime has exercised stop/restart/reconnect/cancellation paths, stale work is rejected, and resource counts return within an evidenced baseline.
- **FAIL** when work mutates after its owner/session expires, callbacks duplicate, shutdown leaks/duplicates resources, or a tested race violates an invariant.
- **BLOCKED** when host scheduler/lifetime guarantees, isolated runtime, test authorization, or diagnostic evidence is unavailable; name the missing condition.
- **N/A** for a lifecycle edge that cannot occur in the scoped host, with reason. Compilation alone is not runtime PASS.
