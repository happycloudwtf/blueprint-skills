# Translation catalog check

Run with Python 3.11+ from the skill directory:

```sh
python scripts/check_translations.py --base en.json --locale ru=ru.json --locale de=de.json
```

Inputs are nested JSON objects with string leaves (no arrays, empty nested objects, or duplicate keys), e.g. `{"profile":{"welcome":"Welcome, {name}!"}}`. Locale arguments contain unique identifiers and explicitly supplied file paths. Output identifies catalog keys as JSON Pointers.

Checks missing/extra keys and placeholder contracts: named `{name}`, `{{name}}`, `${name}`; simple printf `%s`, `%d`, `%f`, numbered forms such as `%2$s`, and literal `%%`. Named and numbered order may vary, while unnumbered printf argument order matters. Unsupported braces, ICU/advanced formats, mixed positional and unnumbered printf placeholders, and ambiguous formatting are BLOCKED for manual review. Text values are not emitted.

JSON status: PASS exit 0, FAIL exit 1, BLOCKED exit 2; FAIL takes precedence while blocked issues remain listed. No translation-quality, grammar, fallback policy, plural correctness, UI fit or runtime rendering assurance. No network or file writes.
