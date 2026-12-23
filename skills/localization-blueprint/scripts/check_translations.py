"""Compare explicit JSON translation catalogs and recognized placeholder contracts."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys


def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError
        result[key] = value
    return result


def load(path):
    with Path(path).open(encoding="utf-8-sig") as file:
        data = json.load(file, object_pairs_hook=pairs)
    if not isinstance(data, dict):
        raise ValueError
    flattened = {}

    def visit(node, path_parts):
        if isinstance(node, dict):
            if not node and path_parts:
                raise ValueError
            for key, value in node.items():
                visit(value, (*path_parts, key))
        elif isinstance(node, str):
            flattened[path_parts] = node
        else:
            raise ValueError
    visit(data, ())
    return flattened


NAME = r"[A-Za-z_][A-Za-z0-9_.-]*"
TOKEN = re.compile(
    r"\{\{(" + NAME + r")\}\}|\$\{(" + NAME + r")\}|\{(" + NAME
    + r")\}|%%|%(?:([1-9][0-9]*)\$)?([sdf])"
)


def placeholders(text):
    named, numbered, sequential = Counter(), Counter(), []
    end = 0

    def plain(segment):
        # Unparsed braces may be ICU, escaping, or a framework-specific template.
        # A plain percent is legal, but format-like syntax needs manual checking.
        return not any(x in segment for x in "{}") and not re.search(r"%[A-Za-z0-9.+#-]", segment)

    for match in TOKEN.finditer(text):
        if not plain(text[end:match.start()]):
            return None
        end = match.end()
        for index, name in enumerate(match.groups()[:3]):
            if name is not None:
                named[(index, name)] += 1
        position, specifier = match.groups()[3:]
        if specifier:
            if position:
                numbered[(position, specifier)] += 1
            else:
                sequential.append(specifier)
    if not plain(text[end:]) or (numbered and sequential):
        return None
    return named, numbered, sequential


def pointer(path):
    return "/" + "/".join(x.replace("~", "~0").replace("/", "~1") for x in path)


def run(args):
    base = load(args.base)
    locales = {}
    for arg in args.locale:
        name, sep, path = arg.partition("=")
        if not sep or not name or not path or name in locales:
            raise ValueError
        locales[name] = load(path)
    issues = []
    for name, catalog in sorted(locales.items()):
        for key in sorted(base.keys() - catalog.keys()):
            issues.append({"status": "FAIL", "code": "missing_key", "key": pointer(key), "locale": name})
        for key in sorted(catalog.keys() - base.keys()):
            issues.append({"status": "FAIL", "code": "extra_key", "key": pointer(key), "locale": name})
        for key in sorted(base.keys() & catalog.keys()):
            source, translation = placeholders(base[key]), placeholders(catalog[key])
            if source is None or translation is None:
                issues.append({"status": "BLOCKED", "code": "manual_placeholder_check", "key": pointer(key), "locale": name})
            elif source != translation:
                issues.append({"status": "FAIL", "code": "placeholder_mismatch", "key": pointer(key), "locale": name})
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--locale", action="append", required=True, metavar="NAME=FILE")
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
