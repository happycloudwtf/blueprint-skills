---
name: ui-consistency-blueprint
description: Design, implement, or review consistent product UI and interaction patterns. Use for screens, components, flows, design tokens, responsive behavior, forms, navigation, and inconsistent visual or interaction states. Reuse existing patterns and verify observable behavior, including accessibility. For an accessibility-focused audit or assistive-technology requirements, also use accessibility guidance; visual consistency alone does not establish accessibility.
---

# UI Consistency Blueprint

Use [Asset Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/asset-pipeline-blueprint/SKILL.md) for asset source/provenance, package integrity, cache and client loading; this skill owns consistent interface components, layout and interaction behavior, not media delivery.

Make the interface feel like one product while keeping it usable, accessible, and appropriate to its context. This is a decision framework, not a fixed component library or a demand for a particular aesthetic. A government service, admin tool, consumer app, game, and embedded device need different visual language; consistency means predictable meaning and behavior within each product.

## Scope and boundaries

Use this blueprint for product UI and interaction decisions: hierarchy, layout, responsive states, typography, color and contrast, spacing, components, content states, feedback, forms, navigation, motion, and accessibility. It complements [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/codebase-blueprint) for file and architecture placement, [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/feature-blueprint) for feature behavior, [Product Structure Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/product-structure-blueprint) for what equivalent product entities share and how they vary, and [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/documentation-blueprint) for docs.

Do not invent a complete design system for a one-off change. Do not replace product research with taste, copy a reference system blindly, or claim accessibility from color choices alone. Do not make broad visual changes without checking existing screens and user impact.

When user needs, task frequency, workflow friction, or error causes are uncertain, use [UX Research Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ux-research-blueprint/SKILL.md) to gather evidence before choosing a UI direction. This skill owns interaction and visual consistency during design and implementation; research recommendations still require product approval.

Read the project's authoritative `DESIGN.md` or equivalent before applying UI rules. When a needed visual treatment is missing, conflicting, or intentionally being changed, use [Design Direction Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/design-direction-blueprint/SKILL.md) for the user decision. If it is not installed, ask directly rather than guessing. Keep implementation screenshots as verification evidence, not automatic design rules.

## Operating workflow

### 1. Establish the product contract

Inspect the existing screens, routes, component library, tokens/styles, content, supported browsers/devices, localization, and current tests. Identify the target users, task, risk, and states (loading, empty, error, success, disabled, permission, offline, long content). Search for an existing component before creating a variant. Preserve intentional conventions; flag contradictions instead of silently normalizing them.

Write a short working brief when the change is non-trivial:

- user and task;
- invariant meaning (what must remain recognizable);
- existing pattern to reuse and why;
- responsive, content, and state constraints;
- accessibility and performance risks;
- observable checks that will prove the result.

### 2. Choose a proportionate system

Prefer shared primitives and tokens for repeated decisions, but keep local exceptions explicit. Establish or reuse semantic roles rather than scattering raw values: surface, text, muted text, border, focus, action, danger, success; spacing; type scale; radius; elevation; breakpoints; motion. A token is useful only if it expresses a stable product decision and can be changed consistently.

For each new component or variant, define its purpose, anatomy, states, interaction rules, content limits, responsive behavior, and accessibility semantics. Prefer composition over near-duplicate components. Keep page-specific overrides below product-wide rules, as in the master-plus-override approach described by [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): a page exception must not quietly redefine the global language.

### 3. Design behavior before polish

Specify the user-visible state transitions. Make primary actions obvious, preserve input on recoverable errors, explain what happened and how to recover, and avoid relying on color, hover, animation, or icons alone. Use established platform conventions unless the product has a documented reason to differ.

For forms, validate at the right time, identify the field and problem in text, provide an error summary for long forms, and move focus deliberately. This adapts the [GOV.UK validation pattern](https://design-system.service.gov.uk/patterns/validation/) without requiring GOV.UK markup. For destructive or irreversible actions, make consequences and cancellation clear.

### 4. Check accessibility as behavior

For web UI, identify the project's required conformance target and map affected behavior to [WCAG 2.2](https://www.w3.org/TR/WCAG22/) criteria (for example, 2.1.1 Keyboard, 2.4.11 Focus Not Obscured (Minimum), and 4.1.3 Status Messages). For native UI, use the platform's accessibility APIs and test with its assistive technologies. Review the following where relevant:

- semantic structure, names, roles, labels, headings, landmarks, and announcements;
- complete keyboard operation, visible focus, sensible focus order, and focus after dynamic changes;
- contrast and non-color cues, zoom/reflow, text spacing, target size, and reduced motion;
- screen-reader output for custom controls, validation, status, dialogs, and tables;
- touch, pointer, voice, and assistive technology paths where relevant.

Automated checks are a net, not proof. Test with keyboard and at least one screen reader or accessibility tree when possible; include zoom/reflow and reduced-motion checks. Never waive a failure merely because a library component usually works.

### 5. Validate observable outcomes

Run the narrowest relevant checks and record evidence. Prefer screenshots or video at representative viewport sizes, browser inspection, component tests, end-to-end flows, accessibility tooling, and a manual keyboard pass. Verify real or adversarial content: long labels, empty data, validation errors, localization expansion, high zoom, slow loading, and narrow widths.

A useful acceptance note names the action and observation, for example: “At 320px, the checkout action remains reachable without horizontal scrolling; after an invalid submit, focus lands on the error summary and each message identifies its field.” Avoid acceptance criteria such as “looks polished” or “is accessible” without an observable test. Report untested paths and blockers separately from passed checks; do not infer conformance from a spot check.

## Review heuristics

Ask:

1. Can a returning user predict where this control is and what it does?
2. Is hierarchy clear without color or visual density alone?
3. Does the same semantic action look and behave the same elsewhere?
4. Are all states and content lengths designed, not just the happy path?
5. Can keyboard, zoom, touch, screen reader, and reduced-motion users complete the task?
6. Is the exception documented and smaller than the inconsistency it prevents?
7. Does evidence show the implementation works in the supported context?

Use [GOV.UK contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria/) as a useful quality lens—usable, consistent, versatile, and ready to maintain—rather than as a mandatory publishing process. Use UI UX Pro Max for anti-pattern awareness and pre-delivery checks, not for blindly importing its generated style.

## Output and change discipline

For implementation, make the smallest coherent change, update shared tokens/components only when reuse is demonstrated, and include tests or a manual check record. For review, report findings with location, user impact, severity, and a reproducible check; distinguish defects from optional taste. For a new pattern, document its intent, usage boundaries, states, accessibility notes, and evidence in the product's existing documentation location.

## Manual scenario checks

Use the scenarios relevant to the change; adapt them to the product:

- **Keyboard form recovery:** tab through the form, submit invalid data, confirm focus and error announcement, correct one field, and verify unrelated input persists.
- **Reflow and text resize:** for web, check reflow at 320 CSS px and resize text to 200% as separate checks; complete the primary task without clipped controls or unnecessary two-dimensional scrolling. Check any intrinsically two-dimensional content separately.
- **Dynamic content:** test loading, empty, error, success, and long-content states; confirm status updates are understandable and focus is not lost.
- **Reduced motion and pointer alternatives:** enable reduced motion and complete the flow without hover-only information or animation-dependent timing.
- **Consistency sweep:** compare the changed pattern with two existing uses; record any intentional deviation and why it is safer or clearer.

## Documentation and context continuity

Update affected authoritative documentation and verification evidence in the same slice; do not create documentation when no claim changed. Use existing client-discovered instructions and, when needed, maintain concise links to exact skills and project sources without duplicating instructions or assuming links load skills. Before handoff or compaction, record scope, decisions, changed paths, relevant links, checks and results, open questions, and a concrete next action in the existing task record. Exclude secrets, private prompts, and unverified assumptions. On resume, read applicable instructions, the record, and relevant sources; verify important facts against current files and diff.


## Completion evidence

- Provide reused patterns, affected states, observed behavior and accessibility checks.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
