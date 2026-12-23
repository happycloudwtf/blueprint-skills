---
name: project-specification-blueprint
description: Produces development-ready technical specifications from large legacy project documentation sets or new-project requirements. Use when synthesizing many documents, separating current behavior from proposed requirements, reconciling conflicts, or preparing a specification for approval and implementation. Do not use for implementing a feature, deciding architecture without requirements context, or routine documentation updates.
license: MIT
---

# Project Specification Blueprint

Turn supplied project evidence and confirmed stakeholder needs into a structured, reviewable technical specification. Preserve traceability from each important statement to its source or decision. Do not treat an old description, an implementation detail, or an agent inference as an approved requirement.

## Scope and handoffs

This skill owns requirements synthesis, specification structure, traceability, open questions, and readiness for approval. It does not implement the specification or replace specialist decisions. Use this for project-wide or multi-capability synthesis; use Feature Blueprint for a bounded feature plan whose requirements and baseline are already understood.

If the user provides an already-authorized local corpus index or knowledge graph, use it to navigate candidate sources, then verify material claims in the cited original documents. A graph or generated summary is not itself proof that a claim is current or approved.

- Use [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) to inventory a large documentation set, identify its indexes and canonical sources, preserve useful evidence, and keep navigation coherent.
- Use [Legacy Analysis Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/legacy-analysis-blueprint/SKILL.md) first when the actual behavior, module boundaries, or dependencies of an existing system have not been verified. Consume its cited AS-IS findings; do not ask this skill to infer them from stale descriptions.
- Use [UX Research Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ux-research-blueprint/SKILL.md) when requirements depend on task frequency, user workarounds, error causes, or observed usability rather than stakeholder assumptions.
- Use [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) when the agreed specification needs vertical implementation slices, acceptance evidence, or release and rollback planning.
- Use [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) for repository boundaries, file placement, dependency direction, and project maps.
- Use [Project Roadmap Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-roadmap-blueprint/SKILL.md) when the user asks to place accepted work into an existing roadmap. A specification does not itself approve or schedule work.
- Route affected contracts to [API Contract](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md), data ownership and migration to [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md), repeated entity families to [Product Structure](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/product-structure-blueprint/SKILL.md), and only other surfaces that the requirements actually affect. Use [Agent Orchestration Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/agent-orchestration-blueprint/SKILL.md) only when those evidence-gathering or specialist work packages are genuinely independent and have clear ownership.

Links are navigation, not instructions to load every companion. Read only the sections needed for a concrete handoff.

## Workflow

### 1. Confirm the assignment and intended artifact

1. Identify whether the work describes an existing system, a new system, or a change that combines both.
2. Confirm the requested outcome, audience, decision-makers, scope boundary, output location and language, and whether the deliverable is a draft, a review candidate, or an approved baseline.
3. Ask for the project repository or documentation corpus when it is needed but unavailable. Do not imply that unseen sources were reviewed.
4. Reuse the project's existing specification, requirements register, ADRs, architecture records, and task tracker. Create a new artifact only when requested or when the user approves a suitable location.
5. Keep specification work read-only unless the user authorizes creating or editing project files. Do not update roadmaps, issue states, implementation code, or source documents as an incidental side effect.

### 2. Inventory sources and establish evidence

For a large corpus, start with documentation indexes, project instructions, file names, dates, owners, versions, status labels, and links. Group materials by subject and likely authority before reading deeply. Use repository search and narrow, relevant sections; process large sets in bounded batches rather than treating every document as equally current or authoritative.

For each source used, record a stable path or URL plus the relevant heading, page, anchor, identifier, or excerpt location. Capture version/date and stated status when present. Keep a source register in the project artifact or working notes. Read [source and evidence guidance](references/source-evidence.md) when the corpus is large, inconsistent, or historically layered.

Classify claims as:

- **Verified current behavior** — confirmed by a current authoritative source or by implementation/runtime evidence when available.
- **Historical behavior** — supported by an older or explicitly retired source.
- **Confirmed requirement/decision** — explicitly approved by an identified decision-maker or governing record.
- **Proposal** — suggested but not approved.
- **Inference** — a reasoned interpretation that still needs confirmation.
- **Conflict / unknown** — evidence disagrees, is missing, or cannot be dated or attributed.

An old document can establish what was once specified; it does not establish present behavior or a requirement to preserve it. If code or a live system is available, use it to verify current behavior and clearly label what could not be checked. Do not expose secrets or copy unnecessary personal data into the specification.

### 3. Reconstruct the baseline or frame the new system

For an existing project, summarize only behavior relevant to the requested change: actors and permissions, screens or entry points, workflows and state transitions, data ownership, external interfaces, integrations, operational constraints, and important failure paths. Link claims to evidence. Separate observed behavior from intended behavior and from proposed change. Record legacy, deprecated, duplicate, or undocumented behavior without silently normalizing it.

For a new project, establish business goals, users and stakeholders, system boundary, external actors and interfaces, constraints, assumptions, and desired outcomes from supplied material and stakeholder answers. Mark absent evidence as open; do not fill blanks with standard product conventions.

Use [arc42's goals and context guidance](https://docs.arc42.org/section-1/) and [constraints](https://docs.arc42.org/section-2/) and [context and scope](https://docs.arc42.org/section-3/) as optional prompts, not a mandatory architecture template. Include only sections that help this project's decisions.

### 4. Reconcile evidence and get decisions

Create a conflict and question register with the claim, sources, impact, proposed resolution if useful, decision owner, status, and what work is blocked. Do not select a source merely because it is newer, longer, or easier to find unless the project's authority policy says so. Ask focused questions when an answer changes product scope, access, data handling, compatibility, architecture constraints, or irreversible behavior. Batch related questions for the relevant decision-maker.

Distinguish preferences, observed practice, technical facts, proposals, and approved decisions. Record who confirmed a decision, when, and the primary record. Keep unresolved alternatives visible as decisions required; do not word them as requirements. If approval is missing, label the document **Draft — not approved for implementation**.

### 5. Write testable, traceable requirements

Give each requirement a stable identifier. State one obligation per requirement using clear, unambiguous language and an observable outcome. Add acceptance criteria that demonstrate success and relevant denial, error, boundary, or unchanged behavior. Trace each item to its source or confirming decision; identify inferred items as such and include confidence only when it is useful and explained.

Separate functional requirements, quality requirements, constraints, assumptions, decisions, and open questions. Quantify performance, availability, capacity, retention, accessibility, or security targets only when evidence or an owner supplies a value. Otherwise record the measure and owner as unresolved. Keep legacy/current state separate from the target state and from migration requirements.

For a very large specification, organize requirements by actor, capability, and boundary, and include a compact traceability view: source/decision → requirement ID → acceptance criterion → affected architecture or contract → verification method. Avoid duplicating the full source corpus; link to canonical material.

### 6. Align architecture and delivery without inventing design

Describe system context, proposed boundaries, major components, data flows, integrations, and constraints only to the level needed to make requirements implementable. Mark new design choices as proposals until an authorized owner confirms them. Reuse existing project architecture records and link to them rather than restating them. For material alternatives, capture the decision needed and consequences; hand detailed placement to Codebase Blueprint.

For changed surfaces, list dependencies and likely specialist reviews. Include API, data model, permissions, audit, migrations, reporting, accessibility, localization, observability, and operations only when the scope calls for them. State compatibility and rollout questions explicitly. Do not turn a requirements specification into a low-level implementation task list.

Add milestones, sequencing, or roadmap items only when asked. Keep requirements and acceptance criteria in this specification; let Feature Blueprint derive verifiable implementation slices and let Project Roadmap own approved project prioritization and status.

### 7. Review completeness and deliver the draft

Read [the specification outline](assets/specification-template.md) when preparing a persisted artifact; omit irrelevant sections rather than filling them with boilerplate. Check that:

- scope, actors, current/target behavior, non-goals, constraints, and assumptions are explicit;
- each substantive requirement has a unique ID, testable outcome, source/decision, and status;
- conflicts, unknowns, owners, and approvals are visible;
- architecture and domain handoffs point to the right authoritative records;
- migration, compatibility, security, operational, and verification concerns are covered when relevant;
- every claim that matters is traceable, and no unapproved proposal is presented as settled.

Report the artifact path, source coverage and limitations, decisions still needed, and the next concrete approval or analysis step. Never describe a draft as complete, approved, or ready for implementation while blocking decisions or required evidence remain open.

## Error handling

- If source files cannot be read or searched, report the exact inaccessible paths and continue only with the available evidence.
- If the corpus is too large to review fully, state which indexes, batches, or topics were covered and which remain unchecked; do not claim exhaustive synthesis.
- If sources conflict and no authority rule or decision-maker resolves them, keep both claims with citations and mark the decision open.
- If the user asks for a finalized specification but approval-critical questions remain, deliver a clearly labeled draft and list the decisions preventing approval.
- If the requested scope crosses architecture or domain boundaries, link the relevant specialist skill and record the handoff question instead of inventing its answer.


For templated Obsidian notes or derived specification views, consult [Obsidian Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/obsidian-integration-blueprint/SKILL.md). The authoritative requirements and their approval evidence remain in the canonical specification.

## Completion evidence

- Provide traceable requirement IDs, source, status, acceptance criteria and open decisions.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.


## Optional deterministic helper

For an existing structured traceability manifest use the requirement, source, acceptance and test-evidence checker. Keep open or unapproved decisions visible; recorded file references are not proof that tests ran. See [`check_traceability.py` input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
