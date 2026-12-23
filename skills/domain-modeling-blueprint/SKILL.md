---
name: domain-modeling-blueprint
description: >-
  Clarifies business domain models, shared terminology, entities, invariants, context boundaries,
  and interactions between domain owners. Use when business meaning or rules are unclear,
  inconsistent, or need a domain-level model. Do not use to choose database schemas, API
  representations, application architecture, or UI structure; hand those decisions to their owning
  skills after domain meaning is established.
license: MIT
---

# Domain Modeling Blueprint

Use [State Integrity](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/state-integrity-blueprint/SKILL.md) after the domain owner confirms the invariant, when implementation must preserve it across concurrency, retries, or partial effects; this skill owns business meaning and decision ownership.

Make business meaning explicit before choosing how software stores, transports, or presents it. Model only what evidence and authorized decisions support; do not turn an implementation field into a business rule by inference.

## When to use and when not to use

- Use to establish a shared glossary, domain entities/value concepts, business invariants, context boundaries, ownership, or interactions where terms or rules conflict.
- Do not use for a single storage schema or migration: hand the confirmed domain model to [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md).
- Do not use for caller-visible payloads/errors/versioning: hand that representation to [API Contract](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md).
- Do not use to design modules/services/deployment topology: use [Codebase](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) or [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) for their boundaries.
- Do not use to decide screens or interaction patterns: use [UI Consistency](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md).

## Inputs and boundaries

Collect the business goal and actors; examples and counterexamples; existing domain terms, policies and workflows; source owners and authority; relevant code/docs/contracts as evidence; known context/team boundaries; and unresolved decisions with decision owners. Ask for stakeholder clarification only when ambiguity changes a rule, ownership or scope. Treat proposed rules as proposals until the authorized owner confirms them.

This skill owns conceptual meaning and rules. It does not select a database, API schema, architecture, UI, legal interpretation, or implementation framework. Companion skills are optional handoffs, not prerequisites.

## Workflow

1. **Identify domain purpose and sources.** State the business outcome, actors and decisions the model must support. Gather authoritative policies and examples; label observed, approved, inferred, historical and unknown claims separately.
2. **Normalize language.** Build a concise glossary with preferred term, definition, synonyms to avoid, examples, owner/source and status. Flag one word used for multiple concepts and multiple words used for the same concept; do not silently collapse them.
3. **Find concepts and identity.** From actions, decisions and lifecycle examples, identify candidate entities, value concepts, events/commands and relationships. Define identity and lifecycle only where business evidence supports them. Keep implementation artifacts such as tables, DTOs, screens and services out of the conceptual definition.
4. **State invariants.** Write each confirmed rule as a testable business sentence. Include actor/subject, conditions, time/scope, allowed and forbidden outcomes, exceptions and rule owner. Add counterexamples that would falsify the rule. Separate policy from technical enforcement.
5. **Set context boundaries.** Group terms and rules that share meaning and authority. For each boundary, name the owner, owned decisions/facts, external terms translated at the boundary, interactions and unresolved overlap. Do not equate a context with a service, database or team unless that mapping is separately decided.
6. **Resolve or expose conflicts.** Compare sources and concrete cases. Preserve conflicting rules with provenance and decision owner; do not invent a compromise. Mark blocked work where the owner or decision is required.
7. **Hand off downstream representations.** Give Data Model confirmed meanings, identities, lifecycles and invariants for storage enforcement; API Contract the consumer-facing language and behavior; Codebase/Integration the architectural boundaries; UI skills the approved user concepts. Record which mappings remain proposals.

## Expected result

Return a concise domain model containing: glossary; entities/value concepts and relationships; confirmed rules with evidence, status and owner; context map and interactions; examples/counterexamples; open decisions; and explicit downstream handoffs. Use a simple text/table model unless a domain-specific diagram is necessary. Do not include invented schemas or UI designs.

## Limitations

The model is only as authoritative as its sources and decision owners. It does not prove that observed software conforms, determine legal obligations, or settle organizational ownership. Mark claims needing stakeholder validation; use [Legacy Analysis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/legacy-analysis-blueprint/SKILL.md) when current behavior needs reconstruction before proposing a target model.

## Sources and handoffs

- [Domain-Driven Design reference](https://www.domainlanguage.com/ddd/reference/) informs ubiquitous language, bounded contexts and context mapping; adapt concepts without requiring a particular architecture.
- [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) owns stored fact ownership, persistence constraints and migration.
- [API Contract](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) owns externally observable request/response semantics.
- [Workflow](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/workflow-blueprint/SKILL.md) owns executable state transitions, timers and compensation; this skill defines the business meaning those transitions implement.
- [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) owns asynchronous message delivery and compatibility, not the domain's authority or business state.

## Completion evidence

- **PASS** when each delivered term and confirmed rule is traceable to an authoritative source or named owner decision, counterexamples are checked, context ownership/overlap is explicit, and downstream mappings are labeled as confirmed or proposed.
- **FAIL** when the model contradicts cited evidence, merges distinct meanings, invents a rule, or hides an ownership conflict.
- **BLOCKED** when authoritative sources or required domain decisions are unavailable; name the owner and exact decision needed.
- **N/A** for an unused model element or boundary, with a reason. A polished diagram without source/decision evidence is not PASS.
