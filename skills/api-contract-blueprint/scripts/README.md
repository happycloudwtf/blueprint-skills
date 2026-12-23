# OpenAPI contract compatibility check

Python 3.11+ standalone. Supply two explicit local OpenAPI 3.0/3.1 JSON files (maximum 8 MB each; YAML not supported):

```powershell
python skills/api-contract-blueprint/scripts/check_compatibility.py --old old.json --new new.json
```

JSON output lists likely breaking changes and manual review reasons with contract locations, never example values. PASS (0) means no issue detected in the supported subset; FAIL (1) means at least one supported breaking-change rule fired; BLOCKED (2) means malformed input or a complex or uncertain change requires manual review. Known failures take precedence over incomplete review.

Checks old operations, newly required request parameters/properties/body, removed request/response media types and response statuses/properties, response requiredness and directional enum changes. Local references are resolved; external references are never fetched. Type and advanced constraint changes, serialization, security, callbacks, response headers, new response statuses and external references may require manual verification. Does not validate the full OpenAPI specification, check all unused components or new operations, run contract tests or guarantee compatibility. No edits or network requests.
