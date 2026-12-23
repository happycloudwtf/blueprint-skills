# Screenshot and Visual Reference Workflow

Use screenshots, sketches, mockups, and photos as evidence for a visual discussion. Do not assume an image is an approved specification merely because the user attached it.

## 1. Establish image intent

Ask the user to classify each image as:

- **Target:** reproduce or closely match the shown result within the requested scope.
- **Inspiration:** borrow only named qualities; do not copy unrelated branding or content.
- **Current UI:** describe what exists and identify desired changes.
- **Rejected example:** record the visual qualities to avoid.
- **Unclear:** pause interpretation until the user clarifies its role.

Ask which regions, states, viewport, and details matter. A screenshot may show only one state and one viewport.

## 2. Describe without overclaiming

Separate notes into:

- **Observed:** directly visible layout, alignment, relative scale, apparent colors, typography character, component shape, spacing rhythm, imagery, and visible state.
- **Approximate:** pixel/color estimates inferred from a raster image; label these as estimates, not source tokens.
- **Unknown:** interaction, responsive behavior, hidden content, font identity, exact spacing, semantic meaning, contrast, and any cropped region.
- **Approved direction:** traits the user explicitly wants to adopt.
- **Not adopted:** traits the user explicitly wants to exclude.

Ask before converting ambiguous observations into shared design rules. Use references as a basis for questions, not as a substitute for user decisions.

## 3. Decide whether to persist the image

Do not copy or commit supplied images by default. Explain the benefit and proposed path, then obtain approval when persistence is not clearly requested. If approved:

1. Follow an existing project reference library. Otherwise, use `docs/design-references/<descriptive-name>/`.
2. Preserve the original filename when practical; use a descriptive, stable name only when necessary to avoid collisions.
3. Add an `index.md` entry with the source/creator if known, intended role, relevant region, viewport/device if known, date if known, and limitations.
4. Link the image from both the index and the relevant `DESIGN.md` section using relative paths.
5. Exclude credentials, personal data, private customer information, and unrelated sensitive content. Ask for a sanitized crop if needed.

If the image is not retained, record only the useful observations and approved decisions. State that the source image is not available in the repository.

## 4. Connect reference-inspection work

When the input is a live website or browser-accessible reference, use `web-reference-blueprint` to capture the rendered page and its provenance. This skill owns the distinction between observed reference properties and the user's chosen product direction. Do not reproduce third-party assets or branding without appropriate rights.
