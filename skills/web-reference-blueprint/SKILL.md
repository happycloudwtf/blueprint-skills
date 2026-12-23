---
name: web-reference-blueprint
description: Capture and analyze a specific website's browser-visible HTML, CSS, JavaScript behavior, and visual design as a reusable project reference. Use when asked to inspect, save, compare, or reproduce a website's layout, responsive states, components, styles, or interactions. Preserve source attribution and distinguish observed code from independently reconstructed examples. General UI design without a reference site belongs to UI design guidance.
license: MIT
---

# Web Reference Blueprint

Turn an identified site or page into a navigable, evidence-backed reference for future design and implementation work. Apply the requested scope: a page, component, interaction, or set of viewports. This skill works independently of any particular browser, framework, or other skill.

For a supplied screenshot without a site to inspect, or for deciding which observed traits should become product rules, use [Design Direction Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/design-direction-blueprint/SKILL.md). When an approved design decision draws on a saved capture, link from the design record to the relevant section of the capture index; keep observations and approvals distinct.

## 1. Establish scope and storage

Identify the URL, page or component, intended use, expected level of fidelity, devices, and requested states. Inspect the project's instructions and existing design-reference index before choosing a location. Reuse an existing reference collection; otherwise create `docs/design-references/<site-and-page>/` with an `index.md` and link it from an existing documentation index or project navigation. Keep captures separate from application source. If asked only for analysis in chat, do not persist files unless requested. Avoid overwriting an earlier capture; update it deliberately or add a dated capture and link both.

## 2. Inspect the rendered page

Open the specified public page in a browser when available. Record final URL, capture date, browser, viewport dimensions, device scale, theme, and relevant loading or consent state. Capture screenshots for the requested sections and representative desktop/mobile sizes when supported. Map page regions, hierarchy, navigation, typography, color, spacing, sizing, grids, borders, shadows, imagery, and responsive changes. Identify interaction states such as menus, tabs, accordions, hover, focus, errors, and reduced motion where observable; avoid purchases, submissions, or other state-changing actions unless specifically authorized. Record unknown and untested states rather than guessing.

Inspect the rendered DOM, selected elements, and computed styles alongside relevant delivered stylesheets and scripts. Record meaningful selectors, HTML structure, CSS variables and rules, media queries, dimensions, assets, and interaction mechanisms. Computed values describe a particular viewport and state, not the original CSS, all breakpoints, or the complete design system. Use network or browser source inspection to identify delivered CSS/JS and assets when needed; distinguish rendered DOM from the server response and original source from built/minified bundles. Never claim access to server code, original components, event listeners, or source maps unless actually observed. If a browser or resource is unavailable, use accessible HTML as partial evidence and report the limitation.

## 3. Preserve a usable reference

In `index.md`, record source URL, date, scope, viewport/state and capture method; a concise visual/structural breakdown; component and interaction inventory; observed measurements with evidence links; responsive and accessibility observations; and unknowns. Link every saved screenshot, excerpt, example, and related project decision with relative paths. Distinguish exact captured source, browser-computed values, inference, and independently authored reconstruction.

When source capture is requested, save the relevant delivered HTML, CSS and JavaScript or clearly scoped excerpts under the reference directory with source URLs and provenance. Record missing dependencies, dynamic rendering, third-party resources and whether a capture is complete; do not claim a static snapshot is a runnable clone. Remove credentials, tokens, personal data and session-specific information from captures and URLs. Do not retain or execute unrelated analytics, tracking, live account actions, or external dependencies in a local example. Respect access controls; do not bypass authentication, paywalls, or technical restrictions.

Create an isolated runnable HTML/CSS/JS reconstruction when the user asks for an example. Use locally authored sample content and inert mock interactions; document launch instructions, the parts reproduced, and deviations. Keep copied code, images, fonts, logos, and other assets identifiable by origin and applicable license or permission; public visibility alone does not establish reuse rights. Where reuse rights are unknown, retain provenance and make the runnable example independently authored or use appropriately licensed replacements.

## 4. Make it discoverable and use it

Add the reference to the existing index with the source, page, captured states, date, and relative path. For later requests, search that index, read the matching reference and relevant examples, and cite exact paths when applying a pattern. Adapt the observation to the target product's existing design system and requirements; do not silently replace its branding or behavior. If the source changed or the reference lacks the requested state, inspect again and update evidence without overwriting earlier user work.

## 5. Verify and report

Open the local reference/example in a browser where possible. Check links and assets, desktop and mobile layouts, keyboard/focus behavior, and any reconstructed interaction; verify it does not submit data or contact the source unexpectedly. Compare screenshots or explicit observations at matching viewports and state, and record differences. Report saved paths, source, what was captured versus recreated, checks performed, rights/permission status, and unavailable evidence. Do not claim fidelity or successful execution without checking it.


For authorized evidence extraction with Defuddle or navigation within an Obsidian-backed corpus, consult [Obsidian Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/obsidian-integration-blueprint/SKILL.md); extraction of clean text is not proof of visual fidelity.

## Completion evidence

- Provide source attribution, captured scope, observed versus reconstructed details and gaps.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
