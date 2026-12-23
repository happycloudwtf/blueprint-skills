# UI Consistency Blueprint

An agent-agnostic skill for coherent, usable, responsive, and accessible product interfaces. It helps an agent inspect existing UI patterns, choose proportionate shared rules, handle states and exceptions, and validate behavior with observable evidence.

## Install

### `npx skills`

```bash
npx skills add happycloudwtf/blueprint-skills --skill ui-consistency-blueprint
```

### Manual

Copy `SKILL.md` into the skills directory supported by your agent, such as `.claude/skills/ui-consistency-blueprint/`, `.agents/skills/ui-consistency-blueprint/`, or `.github/skills/ui-consistency-blueprint/`.

Browse the full collection in the [Blueprint catalog](https://github.com/happycloudwtf/blueprint-skills/blob/main/BLUEPRINTS.md). Nearby skills include [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/codebase-blueprint), [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/feature-blueprint), [Product Structure Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/product-structure-blueprint), and [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/documentation-blueprint).

## Activation example

> Use UI Consistency Blueprint to review this checkout flow. Preserve the existing patterns, check keyboard and 200% zoom behavior, and report observable evidence for every finding.

## Research and adaptations

- [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): adapted its design-system generation, master-plus-page-overrides, anti-pattern, and pre-delivery-check ideas; this blueprint deliberately keeps the result context-led rather than generated or rigid.
- [GOV.UK Design System contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria/): adapted usable, consistent, and versatile as review questions.
- [GOV.UK validation pattern](https://design-system.service.gov.uk/patterns/validation/): adapted error summary, field-level recovery, and focus guidance.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): accessibility baseline and observable interaction checks.

## Manual smoke check

For a changed web flow, choose the relevant checks: keyboard-only completion, reflow at 320 CSS px, text resized to 200%, loading/empty/error/success states, reduced motion, long labels, and comparison with existing uses. Record what was observed and what was not tested.

## License

MIT. See [LICENSE](./LICENSE).
