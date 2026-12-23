#!/usr/bin/env python3
"""Read-only structural check for a JSON component dependency graph."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def check(data):
    errors = []
    components = data.get("components") if isinstance(data, dict) else None
    if not isinstance(components, list):
        return ["components must be a list"]

    identifiers = []
    for index, component in enumerate(components):
        if not isinstance(component, dict) or not isinstance(component.get("id"), str) or not component["id"].strip():
            errors.append(f"components[{index}].id must be a non-empty string")
            continue
        identifiers.append(component["id"])

    known = set(identifiers)
    if len(known) != len(identifiers):
        errors.append("component IDs must be unique")

    graph = {identifier: [] for identifier in known}
    for index, component in enumerate(components):
        if not isinstance(component, dict):
            continue
        identifier = component.get("id")
        if not isinstance(identifier, str) or identifier not in graph:
            continue
        dependencies = component.get("dependencies", [])
        if not isinstance(dependencies, list):
            errors.append(f"components[{index}].dependencies must be a list")
            continue
        for edge_index, edge in enumerate(dependencies):
            label = f"components[{index}].dependencies[{edge_index}]"
            if not isinstance(edge, dict) or not isinstance(edge.get("id"), str):
                errors.append(f"{label}.id must be a string")
                continue
            kind = edge.get("kind")
            if not isinstance(kind, str) or kind not in {"required", "optional"}:
                errors.append(f"{label}.kind must be required or optional")
            target = edge["id"]
            if target not in known:
                errors.append(f"{label} references unknown component {target!r}")
            else:
                graph[identifier].append(target)

    visiting = set()
    visited = set()
    reported = set()

    def visit(node, stack):
        if node in visiting:
            cycle = stack[stack.index(node):] + [node]
            canonical = tuple(sorted(set(cycle)))
            if canonical not in reported:
                errors.append("dependency cycle: " + " -> ".join(cycle))
                reported.add(canonical)
            return
        if node in visited:
            return
        visiting.add(node)
        for target in graph[node]:
            visit(target, stack + [target])
        visiting.remove(node)
        visited.add(node)

    for node in sorted(graph):
        visit(node, [node])
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    try:
        errors = check(json.loads(args.inventory.read_text(encoding="utf-8")))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "BLOCKED", "reason": str(exc)}))
        return 2
    print(json.dumps({"status": "FAIL" if errors else "PASS", "errors": errors}, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
