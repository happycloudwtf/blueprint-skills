# Manual scenarios

Use these framework-neutral scenarios with a disposable fixture or representative test environment. Record locale, platform/browser, expected result, actual result, and evidence. Native-speaker review is required for meaning and tone; automation cannot replace it.

## Locale choice and fallback

1. Configure a supported language-region locale, a language-only locale, an unsupported locale, and no preference.
2. Apply the documented precedence rules (explicit choice, profile, browser, default) and clear caches between runs.
3. Verify the selected locale is stable across server render, client hydration, links, API calls, and cache keys.
4. Remove one translation and one locale resource. Verify the documented fallback chain, telemetry, and release behavior; ensure source-language leakage is visible to reviewers rather than silently accepted.

## Messages and formatting

1. Exercise zero, one, two, several, and fractional values where relevant; include a plural-rich locale such as Arabic or Ukrainian.
2. Use long translated labels, named placeholders, dates near midnight, DST transitions, negative/large numbers, currency, units, and time zones.
3. Confirm message compilation, placeholder type parity, escaping, and no concatenated fragments that make grammar impossible.
4. Compare screen-reader names, errors, notifications, emails, exports, and metadata with the visible localized UI.

## RTL and mixed content

1. Run an RTL locale with Arabic/Hebrew text, Latin product identifiers, numbers, punctuation, URLs, and user-entered text.
2. Verify base direction, embedded text isolation, logical spacing, icons, tables, dialogs, focus order, overflow, and mirrored controls where appropriate.
3. Resize text and viewport; check font coverage, truncation, wrapping, and keyboard/screen-reader operation.

## Public localized pages

1. Open each locale variant directly and through the language picker; test refresh, deep links, unknown locale, and unavailable translation.
2. Check language declaration, translated title/description/headings, canonical URL, alternate links, internal navigation, structured data, and sitemap inclusion where applicable.
3. Verify no locale redirect traps, duplicate/colliding slugs, mixed-language page fragments, or private data in translated resources.

## Release and recovery

1. Add, rename, delete, and intentionally stale a message key. Run resource validation and inspect the release gate.
2. Simulate a missing translation service/resource, partial deploy, cached old bundle, and failed locale download. Confirm safe fallback, logging, retry/recovery, and rollback behavior.
3. Have a native or domain reviewer sign off on terminology, legal/safety text, tone, and layout before declaring the change complete.
