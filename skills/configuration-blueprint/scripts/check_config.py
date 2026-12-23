"""Validate explicitly supplied JSON configuration snapshots (not runtime config)."""
import argparse
import json
import sys
from pathlib import Path


def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def load(path):
    def invalid(_):
        raise ValueError("invalid number")
    with Path(path).open(encoding="utf-8-sig") as file:
        return json.load(file, object_pairs_hook=pairs, parse_constant=invalid)


TYPES = {"string": str, "integer": int, "number": (int, float),
         "boolean": bool, "object": dict, "array": list, "null": type(None)}


def run(args):
    schema = load(args.schema)
    if not isinstance(schema, dict) or set(schema) - {"settings", "allow_unknown"}:
        raise ValueError
    settings = schema.get("settings")
    unknown = schema.get("allow_unknown", False)
    if not isinstance(settings, dict) or type(unknown) is not bool:
        raise ValueError
    envs = {}
    for arg in args.env:
        name, sep, path = arg.partition("=")
        if not sep or not name or not path or name in envs:
            raise ValueError
        envs[name] = load(path)
        if not isinstance(envs[name], dict):
            raise ValueError
    issues = []
    for key, rule in sorted(settings.items()):
        if not isinstance(rule, dict) or set(rule) - {
            "type", "required", "required_in", "same_across", "secret"
        }:
            raise ValueError
        kind = rule.get("type")
        if not isinstance(kind, str) or kind not in TYPES:
            raise ValueError
        for flag in ("required", "same_across", "secret"):
            if flag in rule and type(rule[flag]) is not bool:
                raise ValueError
        required_in = rule.get("required_in", [])
        if not isinstance(required_in, list) or not all(isinstance(x, str) and x for x in required_in):
            raise ValueError
        for env in sorted(set(required_in) - envs.keys()):
            issues.append({"status": "BLOCKED", "code": "missing_environment", "setting": key, "environment": env})
        present = []
        for env, data in sorted(envs.items()):
            if key not in data:
                if rule.get("required") or env in required_in:
                    issues.append({"status": "FAIL", "code": "required_setting_missing", "setting": key, "environment": env})
                continue
            value = data[key]
            allowed = TYPES[kind]
            if type(value) not in (allowed if isinstance(allowed, tuple) else (allowed,)):
                issues.append({"status": "FAIL", "code": "type_mismatch", "setting": key, "environment": env})
            present.append((env, value))
        if rule.get("same_across") and len(envs) < 2:
            issues.append({"status": "BLOCKED", "code": "comparison_requires_two_environments", "setting": key})
        elif rule.get("same_across") and present:
            first, value = present[0]
            for env, other in present[1:]:
                # JSON encoding distinguishes booleans from numbers, including nested values.
                if json.dumps(value, sort_keys=True) != json.dumps(other, sort_keys=True):
                    issues.append({"status": "FAIL", "code": "environment_value_differs", "setting": key, "environments": [first, env]})
    if not unknown:
        for env, data in sorted(envs.items()):
            for key in sorted(data.keys() - settings.keys()):
                issues.append({"status": "FAIL", "code": "unknown_setting", "setting": key, "environment": env})
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", required=True)
    parser.add_argument("--env", action="append", required=True, metavar="NAME=FILE")
    args = parser.parse_args()
    try:
        issues = run(args)
    except (OSError, ValueError, TypeError, RecursionError):
        issues = [{"status": "BLOCKED", "code": "invalid_input"}]
    status = "FAIL" if any(i["status"] == "FAIL" for i in issues) else "BLOCKED" if issues else "PASS"
    print(json.dumps({"status": status, "issues": issues}, ensure_ascii=True))
    return {"PASS": 0, "FAIL": 1, "BLOCKED": 2}[status]


if __name__ == "__main__":
    sys.exit(main())
