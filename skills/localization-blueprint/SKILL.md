---
name: localization-blueprint
description: Plan, implement, review, and validate internationalization and localization across products, services, documentation, and release workflows. Use when adding languages or regions, extracting strings, defining locale and fallback behavior, handling pluralization, dates, numbers, currencies, time zones, scripts, bidirectional text, translated content, locale-aware forms, or localization QA. Keep product behavior and source content portable across locales rather than optimizing for one language or framework.
license: MIT
---

# Localization Blueprint

Treat localization as a product capability, not a late translation step. Design the source content, data model, UI, APIs, documentation, operations, and release process so that locale differences are explicit, testable, and reversible.

## Scope and boundaries

Use this blueprint for i18n (making a product adaptable) and l10n (adapting it for a locale) across user interfaces, generated messages, emails, help content, APIs, data imports/exports, support tooling, and product operations.

This is not a translation vendor brief, a language lesson, or a framework-specific recipe. Do not prescribe a library, file format, locale list, translation-management system, or machine-translation policy without repository evidence and an explicit product decision. Do not infer identity, nationality, or legal status from a locale preference.

## Workflow

### 1. Establish the localization contract

Before editing, inspect the product entry points, existing locale registry, message catalogs, formatting utilities, persistence schema, API contracts, docs, analytics, tests, and release pipeline. Record:

- supported language, script, region, and calendar combinations, including what is explicitly unsupported;
- locale source and fallback policy, including the behavior when no translation exists;
- whether locale selection is user-controlled, request-controlled, account-controlled, or inferred, and how users override it;
- which values are stored canonically versus formatted for display;
- translation ownership, review status, release cadence, and rollback path;
- privacy, accessibility, regulatory, and content risks for the affected locales.

State the user-visible outcome and the authoritative source for each changed message or locale rule. If the source of truth is unclear, stop and resolve ownership before duplicating strings.

### 2. Separate content, meaning, and presentation

Use stable message identifiers and translator context rather than using English text as an identifier. Keep user-visible text out of code concatenation, positional assumptions, and screenshots where possible. Give translators descriptions, variable meanings, character limits, grammatical context, and examples without exposing secrets or internal-only data.

Prefer complete messages with named variables and locale-aware selection over concatenating fragments. Preserve markup as structured, safe placeholders; do not make translators reconstruct executable markup. Define how missing, empty, untranslatable, and intentionally non-translated text appears.

Keep stored timestamps, amounts, identifiers, and machine-readable enum values locale-neutral; preserve the data's semantics (for example, distinguish a date without a time from an instant, and pair money with its currency). Format at the presentation boundary using maintained locale data and explicit time-zone, currency, and precision policies where relevant. Parse localized user input with a locale-aware parser and reject ambiguous values. Do not recover canonical values by parsing display labels.

### 3. Model locale variation deliberately

Use well-formed BCP 47 language tags; normalize supported identifiers with the platform's locale library. Distinguish language, script, region, and variants; do not treat a country as a language. Define whether selection uses filtering (possibly many matches) or lookup (one best match), and define the default when nothing matches. Separate choosing a supported locale from finding a missing message in that locale's fallback chain. Preserve explicit user choice rather than silently changing it because of a browser, IP address, or device setting.

Plan for:

- plural and ordinal categories, including zero, fractions, and languages with more than two forms;
- grammatical gender, case, politeness, agreement, and variable word order;
- date, time, time-zone, calendar, number, unit, currency, and measurement conventions;
- text expansion, truncation, line wrapping, font coverage, collation, search, and sort order;
- right-to-left and bidirectional text, mirrored layouts where appropriate, and mixed-script content;
- local names, addresses, phone numbers, identifiers, input methods, and validation rules;
- locale-sensitive accessibility names, keyboard navigation, error messages, and screen-reader output;
- culturally specific imagery, colors, examples, legal notices, and content moderation concerns.

Declare the actual content language, including inline language changes where the platform supports them. Set base direction for the writing system, use logical start/end layout properties, and isolate inserted text of unknown direction (for example with `bdi` in HTML). Do not mirror icons or controls whose meaning is not directional.

For public multilingual pages, provide stable, directly reachable locale URLs and a visible language switcher. Keep page-level language, titles, headings, and metadata aligned with the actual content. Only annotate genuine published equivalents as alternates; test supported `hreflang` codes, reciprocal references, and canonical URLs. Do not list a fallback page as a translation that does not exist.

Do not assume that a translation is correct because it is grammatical in isolation. Review the rendered product and the task context with qualified locale reviewers.

### 4. Implement safely

Make locale changes additive and reversible. Add locale metadata, message entries, formatting rules, tests, and documentation together. Keep fallback observable: log or measure missing translations without leaking user content, and distinguish an intentional fallback from a broken catalog.

Use a deterministic precedence order such as explicit user choice, supported request preference, product/account default, then a documented invariant fallback. Avoid fallback chains that mix scripts or regions unexpectedly. Never silently substitute a locale with a politically or culturally different locale; require an explicit product decision and disclose it where it affects the user.

Escape translated content according to its output context. Treat translations and localized data as untrusted input. Keep plural selection and interpolation separate from escaping. Review resource loading, caching, CDN keys, email rendering, exports, search indexes, and server-side rendering for locale leakage between users.

### 5. Verify the whole surface

Test message catalogs for missing, unused, duplicate, malformed, and unbalanced placeholders. Exercise representative values such as 0, 1, 2, 11, 21, fractions, long names, long translations, empty values, and invalid input. Check every supported script, RTL layout, font, and fallback path. Test dates around daylight-saving transitions, calendar boundaries, leap days, and time-zone changes where relevant.

Run automated checks for formatting, schema compatibility, escaping, deterministic fallback, and snapshot differences. Use pseudo-localization or equivalent expansion/character tests where available. Perform human review in context for high-risk, customer-facing, legal, safety, and culturally sensitive content. Record locale, platform, data fixtures, reviewer, and observed result.

## Change-impact checklist

When changing a message, locale, or formatting rule, search and inspect:

1. source messages and generated catalogs;
2. all consumers, including UI, notifications, emails, exports, APIs, tests, and documentation;
3. placeholder definitions and translations in every affected locale;
4. screenshots, fixtures, snapshots, analytics labels, and support scripts;
5. locale negotiation, fallback, caching, accessibility, and RTL behavior;
6. release, translation, and rollback automation.

Prefer one source of truth and links over copied translations. Remove stale resources or mark them intentionally retained. Report assumptions, unverified locales, and any human review still needed.

## Output

Report the supported-locale decision, source-of-truth paths, changed surfaces, fallback and formatting behavior, compatibility/privacy risks, checks run with their environment, and unresolved translation or reviewer actions. Include concrete examples for at least one short, expanded, plural, RTL, and missing-translation case when applicable.

For detailed walkthroughs, read [references/manual-scenarios.md](references/manual-scenarios.md).


## Completion evidence

- Provide locale contract, example matrix, fallback behavior and verification.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.


## Optional deterministic helper

When comparing supported JSON catalogs, check key sets and placeholder signatures before accepting changes. ICU/advanced-format limitations and translated meaning require manual verification. See [`check_translations.py` input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
