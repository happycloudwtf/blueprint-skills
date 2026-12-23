---
name: ci-cd-blueprint
description: Design, implement, or review CI/CD pipelines for fast change validation and controlled artifact delivery. Use for workflow triggers, runners, required checks, build and test jobs, caching, artifact provenance, promotion, release approvals, pipeline permissions, or missing and misleading check results. This skill orchestrates checks and hands a verified artifact to deployment; it does not design the test suite or runtime rollout.
license: MIT
---

# CI/CD Blueprint

Make each change easy to validate and each release traceable to a trusted build. Continuous integration validates frequent changes; continuous delivery keeps verified changes releasable on demand. Automatically deploying to production is a separate policy choice, not a default.

Use [Dependency Management](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/dependency-management-blueprint/SKILL.md) to define the supported dependency/host compatibility evidence and upgrade checks; this skill owns when the checks run, artifact provenance, promotion gates and release approvals.

Use [Skill Validation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/skill-validation-blueprint/SKILL.md) when defining checks for Agent Skill packages or instruction behavior; this skill owns pipeline execution and promotion gates. Keep model runs explicit and authorized rather than adding automatic paid evaluations to CI.

## 1. Map the existing delivery path

When the same safe pipeline operation or check is repeatedly initiated by hand, [Project Automation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-automation-blueprint/SKILL.md) can help expose a documented command or manual workflow entry point. Keep artifact trust, job permissions, promotion policy, and approvals owned by this pipeline; do not hide them in an ad-hoc wrapper.

Identify entry points, build/test commands, ref and artifact identities, runner types, protected branch and environment rules, registries, release consumers, and owners. Trace one representative change from proposal to delivery handoff. Inspect versioned configuration and settings enforced outside the repository; mark the latter unverified if access is unavailable. For review-only requests, cite exact paths and settings without making changes.

Agree on a pipeline contract. For each stage specify trigger and checked revision, commands and dependencies, runner and identity, inputs/outputs, timeout, pass/fail/skip semantics, and report destination. For a required check, state who owns it, what blocks, and how an authorized exception is recorded. Reuse local task entry points so results can be reproduced without CI-specific wrappers when possible.

## 2. Order work by feedback and trust

| Stage | What it proves | Typical boundary |
| --- | --- | --- |
| Proposed change | Format, lint, focused tests and build sanity for the intended revision or merge candidate. | No secrets or write privileges for untrusted code; isolated runner. |
| Protected integration | The integrated revision passes required checks and produces the canonical deliverable. | Reviewed pipeline definition and trusted source; scoped publication only in the publishing job. |
| Release or promotion | The exact eligible artifact and target meet policy; emit a deployment request or publish to the approved channel. | Protected environment, applicable approval, target-scoped identity. |
| Scheduled/on demand | Slow checks, supported-platform matrix, or periodic policy scans when appropriate. | Test context and permissions matched to the specific job; findings go to an owner. |

Start with the fastest actionable checks; run independent work in parallel only where it improves the feedback time. Give required checks stable names. Verify path filters, shared dependency changes, matrix exclusions, skipped jobs, cancellation, and merge-queue events cannot leave a required check pending forever or falsely green. Require an explicit aggregate result when some jobs run conditionally; report `not applicable` only when selection rules justify it. Bind results to the revision they exercised. Do not waive a real failure with blanket retries or permissive exit handling.

## 3. Build once and promote by immutable identity

Pin toolchains and resolve dependencies from lockfiles or other verified immutable versions. Build from the trusted integrated source and validate the resulting package where its packaging matters. Record source revision, build/run ID, artifact digest or equivalent immutable identifier, and verification outputs. Capture provenance, signatures, or an inventory when policy requires them. Keep deployable outputs in controlled storage with retention long enough for recovery; a cache is disposable acceleration, not release evidence.

Promote the same bytes across environments by immutable ID; overlay approved environment config at deploy time. If platform variants genuinely require different builds, identify and validate each one. Verify artifact origin and integrity before promotion, including trusted builder and attestation policy where used. Do not consume untrusted artifacts or caches in privileged jobs. Key caches by dependency/toolchain identity and isolate by trust boundary; builds must work with a cold cache.

## 4. Separate privileges and authorize delivery

- Treat proposed-change code, event text, artifacts, and outputs as untrusted. Pass event fields as data, not executable fragments. Do not run that code on persistent runners or runners with release secrets, sensitive network access, or privileged shared state. Isolate runner, cache, artifact, and credential scopes.
- Default to no permissions or read-only. Grant a job only what it needs; separate build, publish, and environment identities. Prefer short-lived credentials restricted to the intended workflow, source and target. Keep secrets in approved stores and out of logs, caches, artifacts, and arguments where they can leak. Pin or lock third-party workflow components and review updates.
- Bind promotion policy and any approval to the artifact identity and the exact target. Recheck eligibility immediately before dispatch. Serialize promotions per shared environment or resource, reject stale/superseded requests, and define what a retry or cancellation means after a handoff has begun. Never assume canceling a CI job reverses a deployment.
- Do not trigger releases, alter protection rules, or use privileged credentials without authorization. If protected access is absent, give a patch or plan and identify the setting an authorized maintainer must verify. Keep reviews defensive; do not produce exploit payloads or bypass controls.

## 5. Verify the pipeline and hand off

Lint or validate the workflow using existing project tooling. In a disposable or expressly authorized non-production environment, exercise pass and benign fail paths, irrelevant and shared-file changes, cold-cache builds, untrusted change isolation, pending/rejected approval, and overlapping promotion requests as relevant. Check actual recorded job status, run/revision links, outputs and permissions; do not equate static config review with a live policy check. Confirm the published digest matches the eligible build and promotion request. Use placeholders, not real secrets, in evidence.

The runtime owner receives the artifact ID and provenance link, target, approval record if required, configuration/migration references, and a way to correlate runtime status to the request. The runtime process decides exposure, health, and recovery. Report checked/changed paths, commands or run links, observed results, gaps, and owners. See [manual scenarios](references/manual-scenarios.md) for a review exercise and the [README](README.md) for sources and companions.


## Completion evidence

- Record triggers, trust boundaries, promotion identity and observed pipeline checks.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
