---
name: testing-quality-blueprint
description: Design, review, or improve a stack-neutral testing strategy for software. Use when planning unit, integration, contract, end-to-end, accessibility, performance, resilience, security, exploratory, or regression testing; defining test data, environments, ownership, quality gates, flaky-test handling, or verification evidence. Keep testing strategy distinct from CI pipeline design and runtime deployment or rollback.
license: MIT
---

# Testing Quality Blueprint

Create a testing strategy that gives the team useful confidence about user and business behavior, not a vanity coverage number. Adapt to the repository's language, framework, architecture, risk, and delivery constraints; do not introduce a mandatory tool or test ratio.

Use [Debugging Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md) when a specific failing behavior needs reproduction and root-cause diagnosis. This skill owns broader test selection, fixture safety, coverage by risk, and verification evidence.

Use [Skill Validation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/skill-validation-blueprint/SKILL.md) when the artifact being tested is an Agent Skill or its activation/instruction behavior; this skill remains the owner of application test strategy. Run the collection's existing validators and evaluation harness rather than implementing a parallel checker.

Use [Runtime Lifecycle](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/runtime-lifecycle-blueprint/SKILL.md) to define host-level lifecycle evidence, [State Integrity](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/state-integrity-blueprint/SKILL.md) for the approved invariant and adversarial concurrency/failure cases, and [Asset Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/asset-pipeline-blueprint/SKILL.md) for resource manifest plus target-client checks. This skill owns broader risk-to-test selection and evidence classification.

## 1. Establish the quality contract

- Identify users, critical journeys, domain invariants, compatibility promises, failure consequences, and regulatory or accessibility obligations.
- Inspect existing tests, fixtures, test commands, contracts, environment descriptors, ownership files, and project instructions before proposing new structure. Reuse conventions.
- For each important behavior, record the risk, observable oracle, test level, data/setup needs, owner, cadence, and evidence expected.
- Separate **test strategy** (what confidence is needed and why) from **CI** (when automation runs and how results gate changes) and **deployment** (how a built artifact is released and recovered). Link to the companion skills rather than mixing their procedures.

## 2. Choose the smallest test that proves the behavior

Classify tests along two independent axes:

- **Scope:** narrow component behavior, interaction between components, or system/user journey.
- **Size/environment:** in-process and hermetic, local multi-process, or distributed/remote.

Prefer narrow, deterministic, isolated tests for business logic. Add integration tests for real boundaries (database, queue, filesystem, provider, serialization, authorization), contract tests for independently owned interfaces, and a small set of representative end-to-end tests for wiring and critical journeys. Do not force a pyramid ratio: choose the mix from failure modes and diagnosis cost.

For every test, make setup, action, oracle, cleanup, and failure output obvious. Use deterministic clocks, randomness, IDs, and fixtures where appropriate. Avoid sleeps; wait on an observable condition with a bounded timeout. Test doubles are useful at boundaries, but verify important assumptions against a real compatible dependency too.

## 3. Cover behavior and risk, not lines

Build a risk-based matrix that includes:

- happy paths, boundaries, invalid input, authorization and expected denials;
- state transitions, retries, idempotency, concurrency, ordering, time zones, partial failure, and recovery;
- API/schema compatibility and provider contract drift;
- accessibility and usability for supported journeys;
- performance, capacity, resource exhaustion, and degradation;
- privacy and security properties using authorized, non-destructive tests;
- migration, upgrade/downgrade, and rollback behavior where state or protocols change.

Treat coverage as evidence about tested behavior, not a release target by itself. A coverage gap should lead to a behavior question. Record known untested risks and compensating controls instead of claiming confidence that the tests cannot establish.

## 4. Make test data and environments safe

Use minimal synthetic or appropriately de-identified data. Define ownership, creation, reset, retention, and cleanup. Never place production secrets or unnecessary personal data in fixtures, logs, artifacts, or test reports. Use [Synthetic Data Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/synthetic-data-blueprint/SKILL.md) when linked, reproducible scenario datasets need deliberate construction. Make destructive tests explicitly opt-in and sandboxed; do not test against systems or accounts without authorization.

Document environment assumptions and dependency versions. Prefer hermetic fixtures for fast tests and production-like topology only where it proves a relevant risk. For external services, use fakes, emulators, or test tenants with explicit limits; add a small real-boundary check when emulator fidelity is uncertain.

## 5. Treat reliability as a first-class test property

A failure must be actionable. Capture the test name, scenario, input/fixture identity (not secrets), expected and observed behavior, environment, versions, logs, traces, and relevant artifacts. Quarantine is a temporary containment with an owner and expiry, not a permanent green switch. Track flaky rate, age, retries, and root cause; reruns may reduce disruption but cannot replace fixing nondeterminism.

Keep test commands reproducible locally and in automation. Define selection and cadence (fast feedback, pre-release confidence, scheduled broader checks), but leave orchestration and approval mechanics to CI/CD. A test failure is evidence to investigate; do not silently weaken assertions or delete a failing test to restore a green result.

## 6. Verify and report

1. Run the smallest relevant existing test command before changing tests; establish a baseline.
2. Add or update tests beside the behavior and test both success and representative failure paths.
3. Run focused tests, then the appropriate broader suite. Inspect reports and artifacts, not just exit status.
4. Exercise boundaries and recovery in a disposable environment when the risk requires it.
5. Check accessibility, performance, security, and compatibility evidence where applicable.
6. Report changed paths, commands/results, environment, known gaps, flaky or skipped tests, and the next action. Distinguish verified facts from intended future checks.

For a [Feature](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) with acceptance-criterion IDs, map each tested criterion to its check and actual result/evidence or gap in the existing feature record when edits are allowed. Otherwise report the mapping in the response. Do not create a parallel plan or count a planned check as a pass.

Do not perform offensive security activity, exploit development, credential discovery, or testing of systems without authorization. Use the [manual scenarios](references/manual-scenarios.md) for a stack-neutral smoke review. See the [README](README.md) for sources and companions.


## Completion evidence

- Provide risk-to-test mapping, exact commands, observed outcomes and untested gaps.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
