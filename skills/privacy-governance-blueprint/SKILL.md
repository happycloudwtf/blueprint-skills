---
name: privacy-governance-blueprint
description: >-
  Maps and governs personal or otherwise sensitive data across collection, use, sharing, storage,
  retention, backup, export, and deletion. Use to classify data, establish processing purposes,
  minimize collection, define access and de-identification requirements, and gather lifecycle
  evidence. Do not use as a substitute for security-control design, legal advice, or a claim of
  statutory compliance without qualified review.
license: MIT
---

# Privacy Governance Blueprint

Connect privacy requirements to data and system lifecycle evidence. Treat purpose, authority, retention and individual impact as decisions requiring accountable owners; do not infer consent, legal basis, or compliance from code or a policy label.

## When to use and when not to use

- Use when collecting, combining, sharing, exporting, retaining, anonymizing or deleting personal/sensitive data; assessing a new data use; or tracing deletion/access obligations through derived copies.
- Use [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for technical authorization, trust boundaries, encryption and defensive controls. This skill identifies privacy requirements those controls must support.
- Use [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) for schema ownership, field constraints, retention mechanics and migration. Hand approved privacy rules to it; do not prescribe a schema here.
- Use [Data Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-pipeline-blueprint/SKILL.md) when export, replication, deletion propagation or reprocessing crosses pipeline stages.
- Do not use to determine whether a law applies or to certify legal compliance. Obtain qualified privacy/legal review for jurisdiction-specific interpretation, notices, rights, lawful basis and exceptions.

## Inputs and boundaries

Collect data categories and subjects; collection sources; proposed purposes and owner; affected products/processors/recipients and locations; access roles; data flows and derived copies; proposed minimum fields/granularity; retention trigger/duration and deletion exceptions; backup/restore behavior; de-identification or aggregation purpose; applicable internal policy and jurisdiction assumptions; approved decisions and evidence owners. Use synthetic examples and avoid copying personal records into the assessment.

This skill owns a traceable privacy lifecycle and evidence plan, not legal conclusions, security implementation, database design, or operational authorization. Mark unresolved legal/policy questions BLOCKED and identify the qualified decision owner.

## Workflow

1. **Inventory the data and flow.** Identify subject, category, identifiers, source, collection point, destination, processors/recipients, purpose, access, derived datasets, logs, exports, replicas and backups. Draw each lifecycle transition and name an owner; distinguish confirmed flow from inferred flow.
2. **Classify and map purposes.** Assign the organization's approved classification. For each field/group, state a specific processing purpose, necessity, source/authority and recipient. One dataset may serve multiple purposes; keep purpose boundaries explicit. Never invent lawful basis or consent.
3. **Minimize.** For each field and precision level, record why it is needed, what decision/use breaks if omitted, and whether a less identifying, shorter-lived or coarser alternative works. Remove unjustified collection, joins, exposure and retention from the proposal; obtain owner approval for behavior changes.
4. **Define access and safeguards.** Identify role, purpose, allowed operation, scope, review/expiry and audit evidence. Hand enforcement design to Security. Specify masking, tokenization, aggregation or de-identification goals and residual linkage/re-identification risks; do not call data anonymous solely because direct identifiers were removed.
5. **Set lifecycle rules.** For each data class, define retention start event, duration/trigger, disposition (delete, aggregate, retain under documented exception), responsible system and evidence. Trace copies into caches, indexes, event/log stores, analytics, vendors, exports, replicas and backups. Define restore behavior so expired/deleted data is not reintroduced without reapplying approved deletions.
6. **Map rights and exceptions to evidence.** Where applicable under approved policy, identify request intake, identity verification owner, scope search, response deadline owner, exception/hold review and evidence of completion. Do not decide legal eligibility or expose records without authorization.
7. **Design verification.** Use synthetic fixtures to test minimal collection, permitted/denied access, purpose-limited use, masking, export limits, deletion propagation, retention expiry, backup restore and exception handling. Define evidence that avoids recording the sensitive payload itself. Separate tests run from controls merely documented.
8. **Record decisions and handoffs.** Put the classification/purpose/retention decision in the authoritative owner record; link system-specific implementation and proof. Route technical enforcement to Security, storage/lifecycle to Data Model, cross-stage propagation to Data Pipeline, and legal interpretation to qualified reviewers.

## Expected result

Deliver a data-category/purpose inventory; source-to-destination lifecycle map; field-level minimization rationale; access/safeguard requirements; retention/deletion and backup/restore matrix; de-identification limits; decisions, owners and legal questions; and an evidence plan/results. Link to authoritative records and mark each statement approved, observed, proposed or unknown.

## Limitations

This method is a governance aid, not legal advice, a DPIA substitute, or a compliance certification. The correct requirements vary by jurisdiction, role, contract and context. Security controls cannot by themselves establish lawful or fair processing; policy documents alone cannot prove runtime deletion or access behavior.

## Sources and handoffs

- [NIST Privacy Framework](https://www.nist.gov/privacy-framework) informs voluntary privacy-risk identification and management; it is not a law or compliance certificate.
- [NIST Privacy Framework Core](https://www.nist.gov/privacy-framework/privacy-framework-core) informs outcomes-based privacy governance; adapt the organization's adopted version and terminology.
- [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) owns defensive controls and access verification.
- [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) owns fact storage, lifecycle enforcement and schema evolution; [Data Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-pipeline-blueprint/SKILL.md) owns cross-system movement and reconciliation.
- [Documentation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) owns authoritative, recoverable project records; do not duplicate sensitive data in the evidence record.

## Completion evidence

- **PASS** when each in-scope data category has a named purpose/owner and lifecycle path, minimization and access decisions are evidenced, and synthetic checks demonstrate the claimed controls/propagation without exposing real data.
- **FAIL** when observed collection exceeds the approved minimum, data reaches an unapproved purpose/recipient, or an in-scope deletion/retention control demonstrably fails.
- **BLOCKED** when legal basis, jurisdiction, retention, exception, owner or system-flow evidence is unresolved; state the exact decision/evidence needed.
- **N/A** for a category or lifecycle stage that does not apply, with reason. A documented policy without implementation evidence is not runtime PASS; no status certifies legal compliance.
