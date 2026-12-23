# Web Reference Blueprint

An independent Agent Skill for capturing a website's visible layout, delivered HTML/CSS/JS, and interaction behavior as a linked project reference, with optional isolated runnable examples.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill web-reference-blueprint
```

Alternatively, copy the `web-reference-blueprint` directory into a skills directory recognized by the agent, such as `.agents/skills/`. The skill has no dependency on another Blueprint skill or a particular browser.

## Example

> Analyze the public homepage at https://smsfast1.com/ as a design reference. Save the observed desktop and mobile layout, components, CSS and interaction notes in the project's design references; provide an isolated example of the hero and link it from the reference index.

The requested site is an example, not a dependency or bundled capture. The skill distinguishes observed browser-delivered code, inferred behavior, and independently authored examples; captured third-party materials retain their own origin and reuse conditions.

## Research and adaptations

- [Agent Skills specification](https://agentskills.io/specification): portable frontmatter, independent installation and progressive disclosure.
- [Chrome DevTools CSS reference](https://developer.chrome.com/docs/devtools/css/reference): inspect applied rules, computed values, pseudo-states and responsive styling.
- [Chrome DevTools Network reference](https://developer.chrome.com/docs/devtools/network/reference): identify delivered resource types and sanitize saved network evidence.
- [MDN `getComputedStyle`](https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle): resolved styles are state-dependent observations, not the original stylesheet.

## Manual scenarios

1. Capture a public, responsive page at two viewport sizes. Open the saved index, follow each evidence link, and distinguish observed CSS from guesses. Verify that a repeat capture preserves the earlier one.
2. With only raw HTML available, record missing rendering, computed styles, and interactions; do not claim a browser or responsive verification occurred.
3. Build a requested local example with inert controls. Open it at matching widths, exercise keyboard interaction, and verify it does not call the source site. Record visual deviations and asset provenance.
4. Resume a later design task using only the project's documentation index: find the capture, cite its exact paths, and adapt a pattern to the existing product conventions.

## License

MIT for this skill; third-party captured materials retain their own rights. See [LICENSE](LICENSE).
