# Accessibility Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for accessible behavior and verification across web and native interfaces: semantics, keyboard and assistive technology paths, focus, forms, dynamic content, reflow, motion, and honest conformance evidence.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill accessibility-blueprint
```

Or copy [SKILL.md](SKILL.md), [references/manual-scenarios.md](references/manual-scenarios.md), and [LICENSE](LICENSE) into the agent's documented skill directory.

Ask explicitly: “Use Accessibility Blueprint to audit this form's keyboard, screen-reader, error-recovery, and reflow behavior.”

## Scope and distinction

This blueprint is focused on accessibility behavior and evidence. It is not the broad visual/interaction consistency workflow in [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md), not a feature planning workflow, and not an automated scanner wrapper. It complements those skills and remains independently installable.

## Sources and adaptations

| Reference | Adaptation in this skill |
| --- | --- |
| [WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) | Uses the four principles and testable success criteria, including focus, reflow, target size, accessible authentication, and status messages; does not treat WCAG as proof that every user need is covered. |
| [WAI-ARIA Authoring Practices Guide: Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) | Adapts predictable focus, DOM/tab order, composite widget navigation, and avoidance of shortcut conflicts. |
| [WAI-ARIA APG: Modal Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | Adapts focus entry/trap/return and the condition that `aria-modal` must match actual modal behavior. |
| [W3C WAI: Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/) | Requires early, layered evaluation and human judgment; automated tools are evidence, not a complete determination. |
| [Agent Skills specification](https://agentskills.io/specification) | Portable package layout, frontmatter, relative resource links, and independent installation. |

## Companions

Use [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md) for product-wide patterns, [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) for capability scope and acceptance, and [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) for maintained guidance. None is a prerequisite.

## Manual scenarios

See [references/manual-scenarios.md](references/manual-scenarios.md). These are adapted checks, not a conformance claim; use the product's supported browser/device and assistive technology matrix.

## License

MIT. See [LICENSE](LICENSE).
