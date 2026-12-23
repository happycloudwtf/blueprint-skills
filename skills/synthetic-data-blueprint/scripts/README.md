# Fixture contract validation

Run with Python 3.11+ (stdlib only), from any working directory:

    python -B validate_fixtures.py --input fixtures.json

Input is an explicit JSON contract plus synthetic rows:

~~~json
{"tables":{"users":{"schema":{"fields":{"id":{"type":"integer","minimum":1},"role":{"type":"string","enum":["member","owner"]}},"primary_key":["id"],"required":["role"]},"records":[{"id":1,"role":"member"}]}}}
~~~

Types: string, integer, number, boolean. Missing non-required values are permitted; JSON null requires `nullable: true`. Primary keys imply required, nonnull columns. Optional schema keys: `unique` (array of column-name arrays), `allow_extra` (false by default), `foreign_keys` (array of objects with `fields`, `table`, `references`, optional `allow_null`, false by default). FK targets must be explicit, ordered primary/unique keys of matching types. Null unique keys are ignored; partial null foreign keys are rejected, and an entirely null FK needs the explicit flag and nullable field definitions. Optional min/max numeric and string length constraints are inclusive. No implicit DB discovery or dialect semantics.

JSON output and exit codes: PASS=0 (declared rules passed); FAIL=1 (fixture violations); BLOCKED=2 (unreadable, unsupported, or invalid contract). Row indices are zero-based; only declared field/table names and codes are output, not fixture values. Input cap 16 MiB; issues capped at 200 with total count.

This is read-only and offline. It cannot certify anonymization, representativeness, business semantics, or actual database compatibility. Do not supply production or sensitive data. Run domain-specific and database tests independently.
