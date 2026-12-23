---
name: deployment-blueprint
description: Design, review, or rehearse runtime deployment and recovery for an approved artifact or configuration change. Use for rolling, canary, blue-green or single-target releases, traffic and feature-flag changes, runtime verification, health criteria, migration sequencing, abort decisions, rollback, roll-forward, or restore. Keep runtime release decisions distinct from testing strategy and CI pipeline orchestration.
license: MIT
---

# Deployment Blueprint

Use [Incident Recovery](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/incident-recovery-blueprint/SKILL.md) when a disruption requires cross-system service/data restoration, evidence preservation or isolated recovery. This skill owns routine release identity, rollout, health gates and rollback; traffic reversal alone is not incident recovery.

Control exposure, verify user-visible health, and make recovery possible before changing a runtime. A green build permits consideration of a release; it does not prove that the deployed service is healthy.

## 1. Establish release identity and authority

If the same release invocation is repeatedly re-derived, use [Project Automation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-automation-blueprint/SKILL.md) to propose a discoverable entry point to the approved delivery path. Keep environment authorization, exposure gates, health decisions, and recovery governed here; a script does not authorize a deployment.

Inspect the current environment, deployment procedure and controller, service/config and dependency ownership, routing, state stores, observability, incident policy, and last known good release. Reuse the actual platform and team conventions. For review-only requests, cite evidence and gaps without changing state.

Record the verified immutable artifact ID or config revision, source and delivery evidence, exact destination (account, environment, region or cohort as appropriate), current and target versions, dependencies, migration/flag changes, and recovery target. Identify the owner, approver where required, operator identity, on-call contact, and who can halt, shift traffic, or recover. Limit each identity to its target and role; reference secrets without exposing values. Confirm authorization for the actual environment and action before deploying, changing traffic or flags, migrating, rolling back, or restoring. If access, approval, health telemetry, or recovery prerequisites are missing, report the gap rather than performing the change.

## 2. Choose a rollout that controls blast radius

| Strategy | Useful when | What to check |
| --- | --- | --- |
| In-place / recreate | A single target or an approved downtime window makes overlap unnecessary. | Downtime, restart capacity, and time to restore service. |
| Rolling batches | Old and new versions can serve concurrently; batches limit replacement at once. | Capacity headroom, readiness, drain windows and mixed-version behavior. Rolling alone need not include canary evaluation. |
| Canary | Representative traffic or work can be directed to a subset with separate telemetry and explicit evaluation. | Cohort control, comparison baseline, sufficient samples, shared dependency effects and abort latency. |
| Blue/green | A prepared second environment can take traffic and the original can remain available. | Capacity cost, traffic cutback, in-flight work, and shared data compatibility; traffic reversal does not undo writes. |

Separate deploying the runtime from exposing a feature when flags help; define default, owner, disable behavior and removal plan. For workers, scheduled jobs and other systems without HTTP traffic, choose an equivalent bounded cohort (for example a partition, batch or device group), verify completed work and prevent double processing. Prevent overlapping changes that affect the same target or make signals ambiguous.

## 3. Make state changes safe during overlap and recovery

For a release that changes SQL state, link the [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) compatibility plan and the [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) runbook for the actual target and dated restore evidence. If Redis keys or payloads change, consult [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) for mixed-version key reads/writes, invalidation and rebuild load. Record which conditions block rollout and which would require a separately authorized recovery action.

List database schemas, stored data, events, jobs, APIs, flags and config that old and new processes will read or write. Rehearse coexistence, full rollout, and return to the compatible recovery version with representative synthetic state, including data written by the new version. Plan compatible changes as prepare/expand, transition or backfill, activate, then remove obsolete support only after all readers/writers and outstanding work are accounted for and the agreed rollback window closes. Verify the prepare phase reached every affected consumer before enabling incompatible writes. Make migrations single-owner, bounded and restartable where possible; monitor backfill progress and define correctness checks.

Record the point after which the original version is no longer safe. Disabling a flag, shifting traffic or reverting a binary does not restore data or reverse external actions. Preselect a compatible known-good target, roll-forward or repair path, or a separately approved restore/reconciliation procedure. When restore is an option, confirm backup freshness and rehearse it against the team's recovery-time and acceptable data-loss objectives; account for intervening writes and side effects. Do not run a down migration merely because a rollout failed.

## 4. Decide what evidence allows each step

Before release, verify target identity, baseline health, capacity, readiness, approved change record, recovery artifact/config availability, and the ability to stop or recover. Define steps with exposure, preconditions, observation time, minimum representative samples or completed work, exact signals, and who decides to proceed. Use user-facing success/error rate, latency or a business invariant, plus readiness and saturation or backlog where relevant. Compare candidate and control by version/cohort when possible and use absolute limits for shared failures. Choose thresholds from current baselines and agreed objectives, not universal percentages. Missing, stale, or insufficient data means hold and investigate, not pass.

For each step verify actual running versions/config, route or cohort size, and a safe smoke check; inspect telemetry for long enough to cover the relevant workflow. Proceed only when the evidence meets the agreed criteria. On a threshold breach or timeout, stop expansion and follow the authorized abort decision: reduce exposure or disable the feature if safe, then roll back to the compatible target or escalate to the named roll-forward/repair procedure. Drain requests/work and reconcile side effects as needed. Verify recovery with the same user-facing signals, artifact/config identity, traffic, and data checks; do not equate command success with restored service.

## 5. Rehearse, record and hand over

Rehearse both healthy and failed release paths in a disposable or authorized representative environment. Include missing telemetry, mixed-version state and recovery after partial progress as applicable. Record versions, target, timestamps, actor/approval, exposure changes, health and recovery evidence, open risks, and the next responsible owner. Label staging evidence and untested production assumptions separately. Link the actual runbook and dashboards for future operators. Keep all verification authorized and non-destructive; this skill does not cover offensive security activity.

Use the [manual scenarios](references/manual-scenarios.md) for smoke review and the [README](README.md) for sources and companion skills.


## Completion evidence

- Provide release identity, authorization, measured stop conditions and recovery evidence.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
