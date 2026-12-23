---
name: debugging-blueprint
description: Diagnoses software failures through reproducible observations, ranked hypotheses, controlled tests, and root-cause verification. Use when a bug, regression, flaky test, incident symptom, or unexpected result must be explained and fixed. Do not use for broad legacy-system mapping, feature planning without a failure, or random edits aimed only at making an error disappear.
license: MIT
---

# Debugging Blueprint

Use [Runtime Lifecycle](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/runtime-lifecycle-blueprint/SKILL.md) when a supported reproduction depends on startup/reload/reconnect, pending callbacks, stale references or cleanup; this skill owns evidence-based diagnosis of the specific failure and supported root cause.

Find and verify the cause of a specific failure before changing code. Treat each edit or experiment as a test of a stated hypothesis. Keep mitigation, diagnosis, correction, and regression prevention distinct.

## Scope and related skills

This skill owns a bounded failure investigation from symptom to verified root cause and minimal correction. It does not replace incident command, broad architecture analysis, or test strategy.

- Use [Observability Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) when logs, metrics, traces, alerts, or operational signals need to be designed or improved.
- Use [Testing & Quality Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) when the investigation exposes a broader test-coverage or reliability strategy gap.
- Use [Legacy Analysis Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/legacy-analysis-blueprint/SKILL.md) when behavior and dependencies are broadly unknown beyond the immediate failure.
- Use [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) when the suspected failure involves authentication, authorization, sensitive data, or a trust boundary.
- Use [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) when the correction changes intended user-visible behavior or expands scope beyond the defect.

These handoffs are optional. Keep the diagnosis focused on the reported failure.

## Workflow

### 1. Triage and preserve evidence

1. Capture the exact symptom, expected versus actual result, first known occurrence, affected version/environment, frequency, scope, and impact.
2. Determine whether the failure is ongoing or harmful. If so, follow the project's incident process and propose a safe mitigation separately from root-cause work. Do not make a risky production change to gather evidence without authorization.
3. Preserve relevant logs, traces, test output, input shape, configuration identifiers, and time window while excluding secrets and unnecessary personal data.
4. Inspect repository instructions, current diff, recent relevant changes, and existing tests before touching files.

### 2. Reproduce and establish a baseline

Create the smallest safe reproduction in a local, test, or disposable environment. Record exact setup, input, command, environment, and result. Run the relevant check before editing. If the failure is intermittent, define a bounded observation method and collect multiple results rather than calling one successful run a fix.

If reproduction is unavailable, describe the evidence that supports the report, what could not be reproduced, and the next safe observation needed. Do not invent reproduction steps.

### 3. Build and rank hypotheses

Write a short list of plausible causes that explain the observations. For each, state supporting evidence, disconfirming evidence, and a cheap safe test that distinguishes it from alternatives. Prefer hypotheses grounded in the execution path and changed boundaries; do not anchor on a familiar prior incident. Change one variable at a time when practical.

Use source search to follow the failing input through relevant callers, configuration, state transitions, and side effects. Consult [the hypothesis worksheet](assets/debugging-record-template.md) for non-trivial investigations.

### 4. Test hypotheses and localize the cause

Run the narrowest discriminating test first: a focused test, deterministic replay, read-only query, controlled fault, or instrumented observation. Record the predicted and actual result. Re-rank hypotheses when evidence contradicts them. If the experiment has side effects, affects production, exposes sensitive data, or consumes significant resources, stop and obtain authorization or use a safe substitute.

Continue until one cause explains the failure and has evidence at the relevant boundary. A stack trace location is a symptom location, not automatically the root cause. Distinguish trigger, underlying defect, contributing conditions, and detection gap.

### 5. Apply the smallest correction and verify

1. Change the authoritative cause, not a downstream symptom or test assertion.
2. Add or update a focused regression check that fails before the correction and passes after it, when the repository supports such a test.
3. Run the reproduction and focused tests, then relevant broader checks. Check neighboring error paths and state invariants for regressions.
4. Inspect the diff for unrelated edits and hidden behavior changes. Do not weaken assertions, suppress errors, add retries, or alter data to manufacture a green result without proving correctness.
5. Report root cause, evidence chain, correction, checks actually run, remaining uncertainty, and whether a separate incident mitigation or follow-up is still needed.

## Error handling

- If the test is flaky, keep the original failure evidence and report repeat counts, environment, and confidence; one passing rerun is not verification.
- If several hypotheses remain plausible, report the strongest evidence and a discriminating next test rather than applying speculative fixes.
- If the only reproduction requires a production mutation, ask for an approved test environment or operator-led experiment.
- If the reported symptom cannot be connected to a code path, preserve the scope and route broad dependency mapping to Legacy Analysis or Search & Discovery.
- If the proposed correction changes product policy or public contracts, stop at the decision boundary and consult the owning skill or stakeholder.


## Completion evidence

- Return reproduction or explicit limitation, supported cause, minimal fix and regression result.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
