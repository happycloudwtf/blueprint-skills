---
name: design-direction-blueprint
description: Establish and maintain a product's visual design direction through detailed user interviews, screenshot analysis, and an authoritative DESIGN.md file. Use when defining or revising the appearance of a website, app, screen, or component, translating visual references into rules, or encountering an undocumented element during UI implementation. Ask for explicit decisions instead of guessing. Don't use for reference-site capture, routine implementation, or accessibility-only audits without an open visual decision.
license: MIT
---

# Design Direction Blueprint

Use [Asset Pipeline](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/asset-pipeline-blueprint/SKILL.md) after visual direction is approved, to inventory, transform, package and verify actual client delivery of the selected resources; this skill owns visual principles and art-direction decisions.

Create a shared visual language from the product owner's decisions. Treat `DESIGN.md` as the authoritative design-direction record: exact tokens provide implementation values, and prose explains intent, hierarchy, usage, exceptions, and unresolved questions.

This skill is an interview and decision-record workflow. It does not impose a style, generate a speculative theme, or silently convert an agent's taste into a product rule.

## 1. Select the operating mode

1. Classify the request as one of these modes:
   - **Initial definition:** establish the visual direction for a new or undocumented product.
   - **Existing-system update:** change or extend rules already recorded in `DESIGN.md`.
   - **New-element decision:** resolve an undocumented component, state, screen, or responsive case during implementation.
   - **Consistency review:** compare an implementation with the documented direction and collect decisions for mismatches.
2. State the selected mode and the smallest scope that needs a decision.
3. Inspect the repository instructions, root documentation, existing design-system files, theme tokens, component library, routes/screens, and representative rendered UI before asking questions.
4. Search for `DESIGN.md`, `design.md`, `design-system/`, `design-system/*/MASTER.md`, theme files, token files, and project-specific visual guidelines. Prefer an existing authoritative file; do not create a competing source of truth.
5. If an existing design file follows the Google `DESIGN.md` format, preserve its token names and section order unless the user explicitly approves a migration. If another format is authoritative, update that format or ask before introducing `DESIGN.md`.
6. Accept attachments and local screenshots, mockups, photos, and annotated images as first-class design inputs. Do not require a URL or a saved copy. Read [the screenshot workflow](references/screenshot-workflow.md) when an image is part of the task.

## 2. Prepare the interview

1. Explain that the interview will be detailed and that unanswered decisions will remain marked as unknown rather than guessed.
2. For an initial definition or broad redesign, ask 8–15 related questions per round when enough relevant questions remain. For a scoped change, ask only the questions needed to resolve it. Adapt later rounds to earlier answers; do not repeat documented or answered questions.
3. Ask open questions first, then request exact values, examples, or ranked choices where the answer affects implementation.
4. For each answer, distinguish:
   - **Decision:** explicitly approved rule to record and apply.
   - **Constraint:** platform, brand, content, technical, or accessibility condition.
   - **Reference:** an example to study, not an instruction to copy.
   - **Open question:** information still needed before implementation.
5. Read [the question bank](references/interview-question-bank.md). Cover all applicable categories for a full interview and only affected categories for a scoped change. Keep relevant unanswered decisions separate from intentionally omitted areas.
6. For screenshot-led work, ask what each image represents (target, inspiration, current UI, or rejected example), which details to follow, which to ignore, and whether the original file should be retained in the repository.

## 3. Ask the foundation questions

Ask about:

- product name, purpose, users, primary tasks, and emotional impression;
- web, mobile, desktop, embedded, or cross-platform targets;
- supported browsers, operating systems, viewport range, input methods, and density;
- brand assets, existing identity rules, references to emulate, and patterns to avoid;
- light, dark, high-contrast, seasonal, or user-selectable themes;
- localization, text expansion, writing direction, and locale-specific imagery;
- whether the product should feel calm, utilitarian, editorial, playful, premium, technical, dense, spacious, or another explicitly named direction;
- visual hierarchy: what must be noticed first, second, and last;
- the difference between a global rule and a one-screen exception.

Do not translate adjectives into tokens without confirming their intended visual meaning. Ask for examples when terms such as “modern,” “clean,” “soft,” “bold,” or “minimal” are used without operational detail.

## 4. Ask the visual-system questions

Cover the following categories, using the question bank for prompts and follow-ups:

1. **Color:** canvas, surfaces, elevated surfaces, text tiers, borders, dividers, primary action, secondary action, links, focus, selection, information, success, warning, danger, disabled, overlays, charts, data categories, dark-mode mapping, and contrast expectations.
2. **Typography:** font families and licensing, fallback stacks, script support, display/body/label roles, size scale, weight, line height, tracking, casing, numeric and code treatments, truncation, wrapping, and long-content behavior.
3. **Layout:** container widths, page gutters, grid, columns, alignment, spacing scale, section rhythm, density, fixed or sticky regions, empty space, safe areas, and behavior at each breakpoint.
4. **Shapes:** corner-radius scale, controls versus containers, pills, dividers, borders, strokes, icon geometry, illustrations, imagery, and cropping rules.
5. **Depth:** flatness, shadows, blur, overlays, elevation levels, stacking, modal scrims, focus indication, and whether depth communicates interaction or only decoration.
6. **Motion:** what moves, why it moves, duration, easing, entrance/exit behavior, feedback, loading, interruption, reduced motion, and motion that must never block a task.
7. **Content and voice:** labels, headings, helper text, errors, empty states, confirmations, capitalization, punctuation, numbers, dates, terminology, and tone.
8. **Components:** navigation, buttons, links, inputs, selects, checkboxes, radios, toggles, chips, badges, cards, tables, lists, tabs, menus, dialogs, toasts, banners, progress, skeletons, charts, avatars, and media.
9. **States and behavior:** default, hover, focus, pressed, selected, disabled, loading, empty, error, success, permission-limited, offline, unsaved, validation, destructive confirmation, and recovery.
10. **Accessibility:** semantic priorities, keyboard operation, focus visibility, contrast, non-color meaning, zoom/text resize, touch target expectations, screen-reader announcements, reduced motion, and the required conformance target. Hand accessibility-specific verification to `accessibility-blueprint` when needed.
11. **Image references:** intended role, screen/component, viewport/device if known, relevant region, approved versus merely observed qualities, attribution/ownership, and whether to save a project copy.

## 5. Resolve a new or ambiguous element

1. Identify the element's purpose, user action, semantic role, content, state, and nearest existing patterns.
2. Read the relevant design sections and inspect the nearest comparable components or screens, if any.
3. Reuse an existing rule when its meaning and context match. Do not create a variant merely because a different value looks attractive.
4. If multiple documented rules conflict, show the conflict with exact file paths and ask which rule is authoritative.
5. If no documented rule answers the question, ask a focused mini-interview covering hierarchy, anatomy, states, responsive behavior, content limits, interaction, accessibility, and exceptions.
6. Present the proposed interpretation before editing the design file. Clearly label any implementation observation or recommendation that is not a user decision.
7. Record the approved rule as a reusable component or token rule, not as an unexplained one-off override.
8. If no decision is available, leave the affected visual work pending. Continue independent work when authorized. If the user expressly delegates the choice, stay within the delegated scope and distinguish a prototype choice from a canonical rule.

## 6. Analyze and preserve visual references

1. Inspect each supplied image directly when image access is available. If it cannot be viewed, say so and ask the user to describe it; never imply visual inspection occurred.
2. Classify each image as a target mockup, inspiration, existing product UI, or explicitly rejected example. Confirm ambiguous roles with the user.
3. Record observable facts separately from interpretation: visible hierarchy, layout, colors that can be confidently estimated, typography character, spacing, shape, density, imagery, component states, viewport clues, and cropped or obscured areas.
4. Treat pixel estimates and inferred behavior as approximate. A screenshot does not reveal exact tokens, responsive rules, interaction behavior, source assets, or accessibility. Ask the user to confirm which observed traits should become product rules.
5. Do not save reference images by default. Save only when reuse is useful and the user asks for persistence or approves the proposed path. Preserve the supplied original unchanged when possible; do not overwrite a prior reference.
6. Follow the project's existing reference library. If none exists and saving is approved, use `docs/design-references/` (or the existing design documentation location), create a descriptive subfolder, and maintain a concise `index.md` with relative image links, source/provenance, role, capture date if known, viewport if known, and limitations.
7. In the chosen design record, link to each retained image with a relative path and summarize the relevant observations and approved decisions. Keep image observations distinct from canonical tokens and explicitly state when values are approximate.
8. If references are not retained, still describe relevant non-sensitive observations and confirmed decisions in the chosen design record; mark the image as not stored rather than linking to a temporary attachment.

## 7. Synthesize decisions into the design record

1. For a new or substantially restructured Google-format file, read [the design file contract](references/design-file-contract.md); start new files with [the template](assets/DESIGN.template.md). Do not load these resources for an unrelated format or migrate existing records by default.
2. Update the authoritative record selected in Step 1. If creating an approved new `DESIGN.md`, use the established documentation/design-system location, or the repository root only when there is no clearer home.
3. For Google-format `DESIGN.md`, use its canonical section order and YAML token schema; reuse token references for repeated values. For other formats, preserve their organization and conventions.
4. Describe the rationale in the record's appropriate sections without creating a parallel source of truth.
5. Record the source and status of decisions where useful: user-approved, existing implementation, brand constraint, external reference, inferred implementation detail, or unresolved.
6. Describe what each token means and where it may be used. A color name alone is insufficient; explain its semantic role and allowed contexts.
7. Capture component anatomy, variants, states, responsive behavior, content constraints, accessibility requirements, and links to existing component source where available.
8. Record deliberate omissions and open questions in prose instead of putting placeholders in token fields. Do not write private chat transcripts, secrets, or temporary speculation into the file.
9. Before writing a broad or conflicting rule as canonical, summarize the interpretation and obtain confirmation if the user has not already approved it explicitly. Save unambiguous decisions as the interview progresses; leave unresolved conflicts pending without replacing existing rules. Respect explicit read-only or chat-only requests.

## 8. Validate and connect the record

1. Run the repository's design-token or documentation checks when they exist.
2. Validate a Google-format file with the project's available `designmd` linter, using the actual file path. If no validator is installed, use the optional `npx` command in the design file contract only when external execution is allowed; otherwise report manual checks and what was not run.
3. Inspect lint errors and repair broken references, duplicate sections, invalid values, contrast findings, missing typography, or orphaned tokens. Treat warnings as decisions to review, not as automatic permission to ignore them.
4. If implementation is part of the task, hand the approved rules to [UI Consistency](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md) for reusable patterns and observable UI checks.
5. Add [Accessibility](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/accessibility-blueprint/SKILL.md) for keyboard, assistive technology, contrast, focus, reflow, or conformance verification.
6. Add [Localization](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/localization-blueprint/SKILL.md) for locale behavior, text expansion, translation, or right-to-left layout.
7. Add [Web Reference](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/web-reference-blueprint/SKILL.md) to inspect a live website; keep observed reference facts separate from product decisions.
8. Add [Feature](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) for feature acceptance criteria and [Product Structure](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/product-structure-blueprint/SKILL.md) for shared entity rules that inform component variants.
9. Add [Codebase](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) when file placement, token architecture, or component boundaries need a structural decision.
10. Add [Documentation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) for navigation and [Context Memory](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/context-memory-blueprint/SKILL.md) for durable decisions. Link the canonical design record from the existing instruction entry point when permitted; do not duplicate its rules in memory or claim that a link auto-loads a skill. Companions are optional; apply project conventions if a companion is absent.
11. Report the exact design-file path, updated sections, validation command and result, unresolved questions, and the next decision needed.

## Error Handling

- If no design file exists, inspect project conventions and ask whether to create `DESIGN.md` before writing a new source of truth.
- If several design files claim authority, list them, identify their scopes, and ask the user to select a canonical file or explicitly define master-plus-override precedence.
- If the user supplies only aesthetic adjectives, ask for concrete examples, semantic roles, and unacceptable outcomes before assigning tokens.
- If the user gives conflicting answers, quote the conflict, preserve both as unresolved, and ask which decision supersedes the other.
- If an answer is missing, use an explicit `TBD` or open-question entry. Do not fill the gap with a framework default or personal preference.
- If a reference site or screenshot is unavailable, record the limitation and continue only with decisions the user can state directly.
- If image provenance or reuse permission is unclear, do not redistribute or commit the image; record a link or description supplied by the user and ask before copying it into the project.
- If image content contains credentials, personal data, private customer information, or other sensitive material, do not persist it; ask for a sanitized reference or crop.
- If the linter is unavailable, validate the YAML and section order as far as the available tools allow and report the unverified check.
- If a broad change would invalidate existing screens, identify affected components and ask whether to migrate them now or document a staged transition.


## Completion evidence

- Record observed visual references, confirmed decisions, rules and verification evidence.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
