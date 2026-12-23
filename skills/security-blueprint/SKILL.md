---
name: security-blueprint
description: Design, review, and verify defensive application security controls in a codebase. Use for authentication, authorization, tenant isolation, sensitive data, secrets, trust boundaries, uploads, webhooks, dependencies, and security-sensitive changes. Identify control gaps from code and configuration, propose scoped remediation, and verify expected allowed and denied behavior with safe local fixtures.
---

# Security Blueprint

Use [Dependency Management](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/dependency-management-blueprint/SKILL.md) to inventory components and compare dated advisory evidence during an upgrade. This skill owns threat impact, exploitability, mitigation and security response; package inventory alone is not a vulnerability assessment.

Use this skill for secure design, defensive code review, and implementing safeguards within the requested scope. Do not develop exploits, probe live targets, bypass safeguards, or access real secrets. Review-only means no changes. Use synthetic data and trusted local tooling; do not send code, configuration, or findings to external services without approval.

Use [Synthetic Data Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/synthetic-data-blueprint/SKILL.md) when realistic security fixtures are needed. Security owns the privacy and authorization rules those fixtures must exercise.

Use [Privacy Governance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/privacy-governance-blueprint/SKILL.md) when the decision concerns why personal data is processed, what can be minimized, how long it is retained, or how deletion reaches copies. This skill owns technical authorization and defensive controls; it does not determine legal basis or certify compliance.

Use [Incident Recovery](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/incident-recovery-blueprint/SKILL.md) when a security incident also requires authorized cross-system service/data recovery. This skill owns compromise containment and security evidence; recovery gates and restoration order belong to the incident owner.

## 1. Locate the boundary and policy

Find applicable project security requirements, architecture notes, entry points, authorization policy, deployment configuration, and tests. Trace a representative request or message from caller through policy enforcement and storage to its effects. Include background workers, bulk actions, caches, exports, and callbacks if they access the same assets. Identify actors, tenant ownership, data sensitivity, and where trust changes. Write the expected rule as actor → action → resource → conditions. Distinguish evidence from assumptions about infrastructure or runtime configuration.

## 2. Choose controls that implement the rule

- **Identity:** use the project’s supported identity integration and vetted cryptographic libraries. Validate intended issuer, audience, integrity, and expiry for applicable credentials. Define session expiration and revocation where required.
- **Access:** deny by default at a trusted boundary. Check action, resource ownership, and tenant context on the server for every path. Derive tenant context from verified identity and membership, not arbitrary request fields. UI visibility, flags, and capability support are not authorization. Where state affects permission, enforce the check and write atomically where feasible.
- **Inputs and effects:** validate types, size and accepted fields; use parameterized database operations and context-appropriate output encoding. Constrain resource usage and outbound destinations where relevant. Fail safely when required validation or policy services are unavailable.
- **Sensitive data:** minimize collection and disclosure, avoid logging secrets or sensitive payloads, and define retention. Keep credentials in approved secret storage with scoped access and a rotation plan. Use redacted placeholders, never credential values, in docs and tests.
- **Dependencies and deployment:** prefer maintained components and existing trusted checks. Review relevant lockfiles, runtime defaults, CI permissions, and permission changes. Separate environments and avoid expanding deployment privileges as a convenience.

Apply only controls relevant to the surface. If a team uses ASVS, map evidence to its selected version and requirements; do not claim compliance from a partial code review.

## 3. Verify and report

For implementation, add or update focused local regression checks when needed for allowed requests, denied requests, boundary values, and failure paths. For review-only work, identify the relevant existing checks and report missing or proposed checks without editing. For access changes, exercise a permitted actor, an actor without the needed permission, and a mismatched tenant when applicable. Assert denied operations produce no state change or confidential response. Use only disposable test state. Do not execute changes against production.

For each finding report the affected path, expected policy, observed control gap, impact and uncertainty, smallest fix, and verification evidence. Distinguish checks run from proposed checks, and surface unresolved policy decisions rather than widening access by assumption. Require explicit approval for production configuration, permission, or credential changes.

**Example:** For an OBS widget’s sales toggle, `supported` describes capability and `enabled` describes state. Authorization is a separate server-side check of the actor’s permission on that widget within the trusted tenant. Verify the allowed transition and that a denied request leaves the setting unchanged.

## Related decisions

Use `api-contract-blueprint` for client-facing error and interface semantics, `configuration-blueprint` for configuration sources and secret references, and `data-model-blueprint` for persistence invariants. None is required to use this skill.

## Documentation and context continuity

Update affected authoritative documentation and verification evidence in the same slice; do not create documentation when no claim changed. Use existing client-discovered instructions and, when needed, maintain concise links to exact skills and project sources without duplicating instructions or assuming links load skills. Before handoff or compaction, record scope, decisions, changed paths, relevant links, checks and results, open questions, and a concrete next action in the existing task record. Exclude secrets, private prompts, and unverified assumptions. On resume, read applicable instructions, the record, and relevant sources; verify important facts against current files and diff.


## Completion evidence

- Provide trust boundary, defensive finding, safe positive/negative check and limitation.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
