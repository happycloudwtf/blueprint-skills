# Design Direction Interview Question Bank

Use this bank to build adaptive batches. Ask only questions relevant to the product, but do not silently skip a category that affects implementation. Record unanswered questions as open decisions.

## Context and intent

- What is the product and what is the most important user task?
- Who uses it, in what environment, and with what level of expertise?
- What should the interface feel like in three to five words? What should it never feel like?
- Which existing products, brands, editorial styles, physical materials, or references are closest?
- Which references are for visual mood, and which are approved behavior or structure?
- What must be recognizable even if the layout changes?
- Which screens or flows establish the direction first?
- Are there screenshots, sketches, mockups, or photos? For each, is it the target, inspiration, current UI, or an example to avoid?
- Which exact regions or qualities of each image should be followed, adapted, or ignored?
- Should the image itself be saved for later work, or should only its confirmed design decisions be recorded?
- Who created the image, where did it come from, and is it approved for storage in this repository?

## Color questions

- What is the page/canvas background? Is pure white or pure black allowed?
- What are the surface levels and how are they distinguished without relying only on shadow?
- Which color is the primary action? Which is secondary, tertiary, link, focus, selection, and destructive action?
- Which colors represent information, success, warning, error, and disabled state?
- Which colors must never be used for decoration because they carry meaning?
- Should charts use semantic colors, categorical colors, or a fixed palette? How many categories are needed?
- What are the light/dark/high-contrast relationships rather than merely separate color lists?
- Are there brand colors that cannot be changed? What are their allowed backgrounds and contrast limits?

## Typography questions

- Which fonts are approved, available, and licensed? What are the fallbacks?
- Which roles need separate typography: display, heading, body, label, caption, code, data, or marketing?
- What are the approximate sizes, weights, line heights, and letter spacing for each role?
- Should headings be sentence case, title case, uppercase, or mixed by context?
- How should long headings, URLs, identifiers, numbers, and localized text wrap or truncate?
- Are tabular numbers, slashed zero, ligatures, or special script features needed?

## Layout questions

- What is the maximum content width and what are page gutters at each viewport?
- Is the layout grid-based, columnar, editorial, bento-like, list-first, or freeform?
- What spacing scale should repeated gaps use? Which gaps are intentionally exceptional?
- What is the desired density for tables, dashboards, forms, and reading surfaces?
- Which regions are sticky, fixed, full-bleed, scrollable, or safe-area aware?
- What changes at mobile, tablet, desktop, and wide desktop? What must remain in the same order?
- What happens when content is twice as long, absent, loading, or unavailable?

## Shape and depth questions

- Which elements are square, subtly rounded, rounded, or pill-shaped?
- Should controls and containers use the same radius scale or different scales?
- Are borders visible, hairline, high contrast, inset, or replaced by tonal separation?
- Is the product flat, layered, glassy, soft, tactile, or high-contrast? Why?
- Which elevations communicate hierarchy, and which surfaces must remain visually quiet?
- Are blur, translucency, gradients, textures, illustrations, or decorative patterns allowed?

## Motion questions

- Which transitions help users understand navigation, hierarchy, or state change?
- Which actions need immediate feedback, progress, loading, or optimistic response?
- What are the approximate duration and easing for small, medium, and large transitions?
- What happens when an animation is interrupted, repeated, delayed, or reduced?
- Which motion is prohibited because it distracts, causes discomfort, or blocks completion?

## Component questions

- Which component patterns already exist and which are authoritative?
- What are the anatomy, variants, sizes, and content limits of each repeated component?
- What distinguishes primary, secondary, quiet, destructive, and disabled actions?
- How do menus, dialogs, popovers, tabs, tables, cards, and navigation behave on touch and keyboard?
- How are loading, empty, error, success, permission, offline, and unsaved states represented?
- Which component differences are semantic and which are merely page-specific styling?

## Content, accessibility, and localization questions

- What words, labels, terms, capitalization, punctuation, and tone are approved?
- What is the target accessibility level and which platform accessibility conventions apply?
- What must be communicated without color, hover, sound, animation, or iconography alone?
- What are the keyboard, focus, zoom, text-size, touch-target, screen-reader, and reduced-motion expectations?
- Which languages and writing directions are supported? What text expansion should be assumed?
- How are dates, times, numbers, currencies, units, names, and plural forms displayed?

## Governance questions

- Who can approve a new global token or component variant?
- How should a page-specific exception be named, documented, and reviewed?
- Which decisions are locked, which are provisional, and which need user research?
- How will a change be checked across existing screens?
- What is the migration plan when the new direction conflicts with already shipped UI?
