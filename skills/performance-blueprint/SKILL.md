---
name: performance-blueprint
description: Measure, diagnose, and improve software performance without guessing or trading away correctness, reliability, accessibility, privacy, or operability. Use for latency, throughput, resource use, startup, rendering, Core Web Vitals, profiling, load tests, capacity questions, performance regressions, and performance budgets. Establish a representative baseline and explicit workload authorization before changing code or generating load.
license: MIT
---

# Performance Blueprint

Use [Runtime Lifecycle](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/runtime-lifecycle-blueprint/SKILL.md) when the defect is lifetime, cancellation, callback accumulation or resource cleanup; this skill owns representative latency, throughput and capacity measurements. Use [Asset Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/asset-pipeline-blueprint/SKILL.md) to trace asset format/size/delivery inputs before measuring their user-facing cost.

Improve a measured user or system outcome with the smallest safe change. Performance is workload- and environment-dependent; do not promise a number from a benchmark that does not represent the supported use case.

## Scope and safety boundary

Use [Cost Optimization](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/cost-optimization-blueprint/SKILL.md) when the decision is financial cost per completed outcome or a spend budget; this skill owns representative workload, latency/capacity measurement, and performance guardrails. Use both only when the change has both objectives.

Start by naming the operation, actor, supported environment, resource, and outcome that matters. Inspect existing performance budgets, SLOs, benchmarks, profilers, telemetry, tests, deployment limits, and local instructions. Reuse existing harnesses and fixtures.

Run only authorized workloads. For execution, prefer isolated local or disposable environments with synthetic fixtures and mocked dependencies. Naming a staging hostname is not authorization: confirm the target owner has approved the environment, operations, data, and load limits. Do not generate load against production, public or third-party services, or real user/data paths; use approved existing telemetry for those environments. Check that the harness and target cannot make unintended external calls. If the task is plan-only, do not run workloads.

Before a load or stress run, record target, source of traffic, request/operation mix, concurrency or arrival rate, duration, data policy, abort thresholds, owner, and rollback/stop method. Use a ramp and a small canary before a sustained run. Stop immediately on user-visible degradation, error-rate or saturation threshold breach, unexpected cost, queue growth, rate limiting, unexpected or out-of-scope data mutation, loss of isolation, or any target-owner instruction. Permit planned writes only to authorized isolated synthetic data. If authorization, target safety, or a representative workload is unclear, stop and ask; do not infer permission.

This skill is not a general architecture or feature-planning workflow. Use [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) for placement and boundaries, [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) for capability delivery, and [Observability Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) for telemetry contracts and alerting. Performance owns measurement, attribution, and safe workload execution; accessibility and correctness remain release gates.

## Workflow

1. **Define the question.** State baseline, target or decision rule, workload, environment, sample window, and non-goals. If no target exists, measure and report; do not invent an SLO.
2. **Establish a trustworthy baseline.** Run the narrowest existing check repeatedly enough to show variation. Capture version, configuration, hardware/runtime, dataset shape, warm/cold state, concurrency, and results. Compare distributions and tail latency, not only averages. Separate successful and failed requests.
3. **Choose evidence.** Use profiling or tracing to attribute CPU, allocation, I/O, lock, network, database, bundle, startup, or rendering cost. For web experiences, use field data when available and lab data for controlled regression checks; do not treat lab scores as real-user proof. Check correctness, accessibility, privacy, and telemetry while measuring.
4. **Form one bounded hypothesis.** Predict which cost changes, why, and what counter-signal could disprove it. Change one coherent slice at a time. Avoid speculative caching, parallelism, batching, retries, or lower consistency when their correctness and failure semantics are not explicit.
5. **Validate with an equivalent workload.** Repeat the baseline and compare the same distribution, warmup, sample size, resource limits, and data. Check regressions in error rate, tail latency, memory growth, saturation, fairness, accessibility, and observable behavior. A faster wrong result is a failure.
6. **Decide and record.** Report command/steps, environment, raw or linked evidence, variance, attribution, change, trade-offs, and untested paths. Keep a change only when it improves the named outcome without violating constraints. Update the nearest authoritative budget, benchmark, runbook, or task record when its claim changed.

## Measurement guidance

- Prefer representative distributions and percentiles over means alone. Explain whether a percentile is per instance, request class, or aggregate.
- Distinguish throughput from latency and closed-loop from open-loop workloads. A closed loop can reduce offered load as the system slows; use an arrival-rate model when the question is fixed demand, and document the choice.
- Bound benchmark duration, concurrency, payload size, cardinality, and retained data. Avoid unbounded profiling or heap dumps containing secrets or personal data.
- For a regression, compare the smallest reproducible case and a realistic case. For capacity, increase demand gradually and identify the first constraint, not merely the maximum the harness survived.
- Treat performance budgets as contracts only when their owner, scope, measurement method, and environment are documented. Do not silently relax a failing threshold.

## Output

Use this structure for non-trivial work:

```markdown
## Question and authorization
## Workload and environment
## Baseline and variation
## Hypothesis and evidence
## Change and trade-offs
## Validation and stop events
## Decision, remaining gaps, and next check
```

Report `not run` with the reason for any unsafe, unavailable, or unrepresentative check. Never claim production impact from a local benchmark.

See [manual scenarios](references/manual-scenarios.md) for disposable checks.


## Completion evidence

- Report workload, baseline, comparison, variability, trade-offs and limits.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
