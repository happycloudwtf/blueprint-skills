# DESIGN.md Contract

Use the Google Labs `DESIGN.md` format when the project does not already have an authoritative design-record format.

## Required structure

Start with the template, replace the product name, remove instructional comments and unused sections, and add only confirmed exact values to YAML. Use Markdown for rationale, observations, and unanswered questions. Keep sections in this order when present:

1. `## Overview`
2. `## Colors`
3. `## Typography`
4. `## Layout`
5. `## Elevation & Depth`
6. `## Shapes`
7. `## Motion & Micro-interaction`
8. `## Voice & Content Strategy`
9. `## Components`
10. `## Do's and Don'ts`

Useful top-level token groups include `name`, `description`, `version`, `colors`, `typography`, `rounded`, `spacing`, `motion`, and `components`. Use exact CSS colors and dimensions where known. Use references such as `{colors.primary}` for repeated values.

## Component records

Represent reusable component values under `components`, for example:

```yaml
components:
  button-primary:
    backgroundColor: "{colors.action}"
    textColor: "{colors.on-action}"
    rounded: "{rounded.md}"
    height: 44px
  button-primary-hover:
    backgroundColor: "{colors.action-hover}"
```

Describe anatomy, variants, state behavior, content limits, responsive changes, accessibility semantics, and source links in the Markdown `Components` section. Use related component names for hover, focus, pressed, disabled, loading, and other variants.

## Provenance and uncertainty

Use prose labels such as `Approved decision`, `Existing implementation`, `Brand constraint`, `Observed reference`, `Inference`, and `Open question`. Do not present inferred values as user-approved rules. Keep external references and screenshots linked by relative paths when they are part of the project record.

For image-derived decisions, distinguish `Observed`, `Approximate`, `Unknown`, and `Approved direction`. Link retained files relatively and describe their provenance. A screenshot is not evidence of exact source colors, responsive behavior, interaction, accessibility, or font identity unless those were separately verified.

## Validation

Run:

```bash
npx @google/design.md lint DESIGN.md
```

On Windows PowerShell, use:

```powershell
npx -p @google/design.md designmd lint DESIGN.md
```

Review broken token references, duplicate sections, invalid values, contrast findings, missing typography, orphaned tokens, and section-order warnings. The format is evolving; follow the installed validator version and preserve compatible project extensions.
