# Design Direction Blueprint

An independent Agent Skill for interviewing users about a website or app's appearance and keeping the approved rules in `DESIGN.md` or the project's existing design record. Accepts screenshots and mockups directly; keeping copies is optional.

## Install

Install from GitHub with:

```bash
npx skills add happycloudwtf/blueprint-skills --skill design-direction-blueprint
```

Alternatively, copy the skill directory, including `assets/` and `references/`, to a location your agent discovers (for example, `.agents/skills/design-direction-blueprint/`).

## Try it

> Use Design Direction Blueprint. Interview me about this app's visual style. The first attached screenshot is the target for the dashboard layout, not for colors; the second shows what to avoid. Describe both in the design record. Ask me before saving the originals or inventing styles for missing states.

Use [UI Consistency](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/ui-consistency-blueprint) to apply and verify approved rules, and [Web Reference](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/web-reference-blueprint) to inspect a live site rather than an attachment. See the [collection guide](https://github.com/happycloudwtf/blueprint-skills/blob/main/GUIDE.md) for other combinations.

## Research and adaptations

- [Agent Skills specification](https://agentskills.io/specification): portable metadata and on-demand templates and references.
- [Google Labs DESIGN.md specification](https://github.com/google-labs-code/design.md): exact tokens in YAML, human-readable rationale, canonical section order, and optional format validation; existing project formats take precedence.
- [GOV.UK Design System contribution criteria](https://design-system.service.gov.uk/community/contribution-criteria/): check for an existing pattern before proposing a new one; do not turn a one-screen exception into a global rule.

## Manual scenarios

See [manual scenarios](references/manual-scenarios.md) for fresh interviews, screenshot-led work, and unresolved decisions during layout implementation.

## License

MIT. See [LICENSE](LICENSE). Saved third-party references retain their own rights.
