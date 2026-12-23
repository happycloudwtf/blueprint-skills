---
name: incident-recovery-blueprint
description: >-
  Plans and conducts authorized recovery after service disruption, data loss/corruption,
  infrastructure failure, or security-related outage. Use for incident scope, containment,
  RPO/RTO, backup and configuration recovery, dependency order, isolated restoration, validation,
  and learning. Do not use for routine deployment rollback or database-only operational steps.
license: MIT
---

# Incident Recovery Blueprint

Restore a verified service and trustworthy data state while containing further harm. A backup file, green health check, or restored process is not proof that a system is safe or functionally recovered.

## When to use and when not to use

- Use after an active or suspected service/infrastructure failure, destructive change, data loss/corruption, region/host outage, credential compromise affecting availability, or failed recovery exercise.
- Use [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) for routine artifact rollout, abort, or release rollback. Use this skill when incident scope includes restoring service/data, preserving evidence, or coordinating recovery across components.
- Use [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) for database-specific backup/access/restore procedure; this skill owns cross-system recovery order and end-to-end validation.
- Use [Debugging](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md) for root-cause diagnosis after immediate stabilization; use [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for containment and compromise response.
- Use [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) for telemetry/runbooks and ownership, not as proof of restored data correctness.

## Inputs and boundaries

Collect incident commander and service/data owners; authorized scope and communication channel; first/last known-good time; customer/player/workload impact; current evidence and timeline; suspected cause/confidence; potential ongoing harm; backups/snapshots/config/artifact/secret dependencies and their timestamps; integrity and restore-test evidence; recovery environment and isolation controls; business-approved RPO/RTO; dependency graph and recovery ordering; validation authorities; stop/go criteria and notification obligations. Do not expose secrets or copy personal/customer data into this report.

This skill owns incident recovery coordination and service-level acceptance evidence. It does not replace incident-command policy, legal/regulatory notification decisions, security forensics, or subsystem-specific runbooks. Do not perform destructive restore, failover, credential rotation, or production changes without explicit authorization and a named operator.

## Workflow

1. **Classify and assign command.** Determine service/data/security availability impact and likely scope. Name the incident commander, recovery lead, affected owners, authorized operator, decision channel, and current authority. If severity or authority is unknown, escalate and remain in safe observation mode.
2. **Contain further damage.** Follow approved playbooks to stop harmful writes, traffic, jobs or credentials only within authorized scope. Prefer reversible containment. Record action/time/actor and verify its effect; do not destroy evidence or broaden access.
3. **Preserve evidence and timeline.** Capture relevant logs, alerts, artifact/config revisions, database positions, infrastructure events and operator actions in approved storage with integrity/access controls. Minimize sensitive payloads. Mark observations versus hypotheses and record clock/timezone uncertainty.
4. **Map recovery targets and constraints.** Identify affected services, data stores, caches, queues, assets/config/secrets, DNS/network/identity dependencies and downstream consumers. Record owner-approved RPO/RTO and user-impact limit. If none exists, obtain a decision; do not invent targets.
5. **Qualify recovery sources.** Inventory backup/snapshot age, completeness, integrity, encryption/key availability, consistency boundary, provenance, restore-test date, and known-good application/config versions. A backup is not proven usable until isolated restore and content checks succeed. Keep the original evidence/source immutable.
6. **Plan isolated recovery order.** Rebuild a restricted environment without public traffic or uncontrolled writes. Restore identity/network/config dependencies needed for safe operation, then durable data, compatible application/artifacts, derived stores and consumers in an explicitly ordered plan. Validate version compatibility and prevent stale queues/jobs from replaying harmful effects. Define abort and rollback of the recovery attempt.
7. **Validate before exposure.** Confirm restored data range/checksums/counts/business invariants; migrations and application behavior; authentication/authorization; service-to-service and external connections; game/player session or web user flows; scheduled jobs/queues; asset delivery; telemetry/alerts and on-call ownership. Use synthetic/sanitized checks where possible and authorized representative samples otherwise. Require owners to approve each gate.
8. **Return to service deliberately.** Obtain named go/no-go approval, re-enable traffic/writes in bounded stages, monitor agreed health and data signals, and retain the ability to stop. Reconcile work written during the outage and prevent duplicate processing. Do not close the incident based only on host/process availability.
9. **Learn and reduce recurrence.** After stabilization, preserve a factual timeline, user impact, contributing conditions, detection/response gaps, backup and restore evidence, corrective owners and due dates. Use [Debugging](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md) for technical cause analysis; distinguish confirmed cause from hypotheses.

## Expected result

Provide incident classification/scope, command/owner map, containment actions and evidence record, timeline, RPO/RTO decision, source backup/config/artifact qualification, isolated recovery order, validation gates and results, approval to expose, reconciliation/monitoring plan, and follow-up actions with owners.

## Limitations

A plan cannot prove backups restore, credentials remain valid, or external dependencies are reachable. Staging evidence may not prove production capacity or data freshness. Clearly label untested recovery points, legal/notification questions, and environment-specific gates BLOCKED until qualified owners verify them.

## Sources and handoffs

- [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) informs contingency planning, recovery objectives and exercising; apply the organization's obligations and adopted revision.
- [AWS Well-Architected Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) informs recovery testing and failure management; its implementation examples are provider-specific.
- [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) owns routine releases; [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) owns database procedures.
- [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) owns defensive containment, [Debugging](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md) evidence-based cause diagnosis, and [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) operational signals.

## Completion evidence

- **PASS** when an authorized isolated recovery from a qualified source meets owner-approved RPO/RTO, data and functional checks, dependency/connectivity checks, telemetry gates, and a documented go/no-go approval.
- **FAIL** when recovery source integrity fails, data/functionality is incorrect, a dependency is unavailable, security gates fail, or agreed RPO/RTO/validation thresholds are missed.
- **BLOCKED** when command authority, recovery target, usable backup/keys, isolated environment, owner-approved objectives, or exposure approval is missing; identify the blocker and owner.
- **N/A** for an unaffected component or validation class, with reason. A process starting or a backup existing alone is not recovery PASS.
