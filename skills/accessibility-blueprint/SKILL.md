---
name: accessibility-blueprint
description: Design, implement, audit, or verify accessibility as observable user interaction. Use for keyboard access, screen readers, semantics, focus, forms, dialogs, status messages, zoom/reflow, contrast, target size, reduced motion, captions, accessible authentication, WCAG conformance, or assistive-technology regressions across web and native interfaces. General visual consistency alone is a separate concern; combine both when needed.
license: MIT
---

# Accessibility Blueprint

Make the affected task operable, understandable, perceivable, and robust for the people and assistive technologies the product supports. Inspect the product, platform, existing components, supported browsers/devices, localization, content states, and required conformance target before changing code.

## Scope and distinction

This blueprint owns accessibility requirements, semantics, interaction alternatives, assistive-technology behavior, and evidence. It does not create a visual language or solve general UI consistency; use [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md) for shared patterns and visual system decisions. It does not replace [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) for feature scope/release planning, [Performance Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) for performance evidence, or [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for identity and threat policy. Accessibility is a release constraint, not an optional polish pass.

Use [UX Research Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ux-research-blueprint/SKILL.md) when the question is how people with disabilities experience a workflow or which user needs should inform a design. This skill remains responsible for accessibility criteria and conformance evidence.

## Workflow

1. **Define the user task and target.** Name actor, task, affected states, platform, assistive technology assumptions, supported input modes, and required standard, version, level, and evaluation scope. For native UI use the applicable platform accessibility APIs and requirements; do not assume web-specific techniques apply. If the target is unknown, record it as unconfirmed and report scoped findings. Formal web conformance concerns full pages and complete processes at the declared level, not a component spot check, a scanner score, or a single assistive technology combination. Seek user testing with people with disabilities when risk or importance warrants it.
2. **Inspect before editing.** Find semantic structure, labels, headings, landmarks, existing focus utilities, form/error patterns, live-region conventions, dialogs, keyboard handlers, design tokens, tests, and known exceptions. Reuse native controls and established patterns before adding ARIA or custom interaction.
3. **Specify observable behavior.** For each changed control or state, define accessible name, role/value/state, keyboard and pointer path, focus order and destination, announcement/status behavior, error recovery, zoom/reflow, contrast/non-color cue, motion alternative, and content/localization limits. A custom widget must have a complete keyboard model, not just ARIA attributes.
4. **Implement the smallest complete path.** Prefer semantic HTML/native platform controls. Keep DOM and reading order logical. Use ARIA only to express supported semantics and follow the relevant WAI-ARIA APG pattern; do not make a control modal, hidden, disabled, or live unless the behavior is true for all users and the product needs it.
5. **Verify with layered evidence.** Run automated checks as a net, then manually test keyboard-only, zoom/reflow, high contrast or forced colors where relevant, reduced motion, touch/pointer alternatives, and at least one accessibility tree or screen reader path when possible. Test loading, empty, error, success, long content, validation, disabled, permission, and dynamic states.
6. **Report honestly.** Map findings to WCAG criteria or platform guidance, location, user impact, severity, reproducible steps, evidence, and limitation. Separate pass, fail, and not run. Update the nearest authoritative accessibility notes or task record when a claim or exception changes.

## Interaction rules

- Every interactive function must be reachable and operable without a pointer or a custom shortcut. Preserve logical DOM/tab order; avoid positive `tabindex`.
- Keep focus visible, predictable, and inside a modal dialog while open. On close, return focus to the invoker or a logical successor. Do not use `aria-modal="true"` unless outside content is actually inert and visually obscured.
- Give controls a programmatic name and expose their role, value, and state. Do not use color, position, shape, hover, sound, or animation as the sole carrier of meaning.
- Associate instructions and errors with fields, preserve input on recoverable failure, announce meaningful status changes without stealing focus, and make time limits, authentication, dragging, and motion alternatives explicit.
- Test real content: long labels, localization expansion, 200% text resize, narrow viewports/reflow, keyboard focus under sticky UI, and touch target constraints. Do not hide content merely to silence a checker.

## Output

```markdown
## User task, platform, and conformance target
## Affected states and existing patterns
## Accessibility requirements and mappings
## Changes or findings
## Verification (method, environment, result, evidence)
## Untested paths, limitations, and next action
```

See [manual scenarios](references/manual-scenarios.md).


## Completion evidence

- Document an observable keyboard/assistive-technology journey, environment, findings and actual checks.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
