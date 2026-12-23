# Localization Blueprint

An independent, stack-neutral agent skill for planning and reviewing locale selection, translation resources, regional formatting, right-to-left rendering, and multilingual content delivery. It helps teams decide what may fall back, what needs a translator or regional reviewer, and what to verify before release.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill localization-blueprint
```

Or copy this directory, keeping [SKILL.md](SKILL.md) and `references/` together, into the skills location supported by your agent (for example `.agents/skills/localization-blueprint/` or `.claude/skills/localization-blueprint/`). No other blueprint, executable, or service is required. Consult your client's documentation if it uses a different location or explicit loading.

Companions: [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/ui-consistency-blueprint) for layout and interaction, [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/documentation-blueprint) for multilingual docs, and [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/api-contract-blueprint) for stable machine-readable contracts. These links are navigation, not dependencies.

## Activation example

> Use Localization Blueprint to add Canadian French and Arabic to our checkout. Audit locale precedence, translated errors and receipts, currency and date rendering, RTL layout, and missing-translation behavior. Report release blockers and what a native reviewer needs to check.

## Research and adaptations

| Source | What informed this skill |
| --- | --- |
| [IETF RFC 4647: Matching of Language Tags](https://www.rfc-editor.org/rfc/rfc4647) | Separate matching a supported locale from resolving a missing resource; make no-match behavior explicit. |
| [Unicode UTS #35: Locale Data Markup Language](https://unicode.org/reports/tr35/) | Canonical locale identifiers, data inheritance, and maintained formatting and collation rules instead of home-grown conventions. |
| [Unicode CLDR: Plural Rules](https://cldr.unicode.org/index/cldr-spec/plural-rules) | Validate categories with locale-specific counts and include fractions where the product permits them. |
| [W3C: Internationalization Quick Tips](https://www.w3.org/International/quicktips/) | Declare language changes, keep text translatable, and make language navigation visible. |
| [W3C: Structural Markup and Right-to-left Text in HTML](https://www.w3.org/International/questions/qa-html-dir) | Set base direction, use logical layout properties, and isolate runtime mixed-direction strings. |
| [Google Search Central: Localized Versions](https://developers.google.com/search/docs/specialty/international/localized-versions) | Use mutually linked equivalents for public multilingual routes when applicable, not as a substitute for language selection. |

## Manual check

Follow the [manual scenarios](references/manual-scenarios.md) against a representative product or fixture. Record what ran and what still needs native review.

## License

MIT. See [LICENSE](LICENSE).
