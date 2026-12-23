# Configuration snapshot check

Run with Python 3.11+ from the skill directory or use absolute script paths:

```sh
python scripts/check_config.py --schema schema.json --env dev=dev.json --env prod=prod.json
```

Schema example:

```json
{"settings":{"MODE":{"type":"string","required":true,"same_across":true},"TOKEN":{"type":"string","required_in":["prod"],"secret":true}},"allow_unknown":false}
```

Each environment file is a JSON object mapping setting names to values. Types: string, integer, number, boolean, object, array, null. Flags are optional. `required` covers all provided environments; `required_in` names specific environments. `same_across` compares present values across provided snapshots; use `required` to enforce presence too. `secret` is documentation metadata; no config values are emitted for any setting. Use non-sensitive setting and environment names.

JSON output contains status and issues; exit 0 PASS (declared checks satisfied), 1 FAIL (violations), 2 BLOCKED (missing/malformed input or incomplete comparison). FAIL takes precedence if both types of issue exist. Malformed files and duplicate JSON keys are blocked. No dotenv evaluation, variable expansion, secrets inspection, runtime precedence, schema inference, network or file writes. Nested items receive only the declared top-level type validation.
