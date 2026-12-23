#!/usr/bin/env python3
"""Read-only check of a JSON asset manifest against local files."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PureWindowsPath


def check(root, data):
    errors = []
    assets = data.get("assets") if isinstance(data, dict) else None
    if not isinstance(assets, list):
        return ["assets must be a list"]
    seen = set()
    root = root.resolve()
    for index, asset in enumerate(assets):
        label = f"assets[{index}]"
        if not isinstance(asset, dict):
            errors.append(f"{label} must be an object")
            continue
        name = asset.get("path")
        if not isinstance(name, str) or not name or "\\" in name:
            errors.append(f"{label}.path must be a non-empty slash-separated relative path")
            continue
        relative = Path(name)
        if (relative.is_absolute() or relative.anchor or PureWindowsPath(name).drive
                or any(part in {"", ".", ".."} for part in name.split("/"))):
            errors.append(f"{label}.path escapes package root")
            continue
        key = relative.as_posix().casefold()
        if key in seen:
            errors.append(f"{label}.path duplicates another path (case-insensitive): {name}")
            continue
        seen.add(key)
        try:
            path = root
            for part in relative.parts:
                exact_match = next((child for child in path.iterdir() if child.name == part), None)
                if exact_match is None:
                    errors.append(f"{name}: exact path component is missing: {part}")
                    path = None
                    break
                path = exact_match
            if path is None:
                continue
            resolved = path.resolve(strict=True)
            if not resolved.is_relative_to(root) or any((root / Path(*relative.parts[:i])).is_symlink() for i in range(1, len(relative.parts) + 1)) or not resolved.is_file():
                errors.append(f"{label}.path is not a regular package file: {name}")
                continue
            size = asset.get("size_bytes")
            if isinstance(size, bool) or not isinstance(size, int) or size < 0:
                errors.append(f"{label}.size_bytes must be a non-negative integer")
            elif resolved.stat().st_size != size:
                errors.append(f"{name}: size mismatch (expected {size}, found {resolved.stat().st_size})")
            digest = asset.get("sha256")
            if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
                errors.append(f"{label}.sha256 must be 64 hexadecimal characters")
            else:
                actual = hashlib.sha256()
                with resolved.open("rb") as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                        actual.update(chunk)
                if actual.hexdigest() != digest.lower():
                    errors.append(f"{name}: SHA-256 mismatch")
        except OSError as exc:
            errors.append(f"{name}: {exc}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "BLOCKED", "reason": str(exc)}))
        return 2
    errors = check(args.root, data)
    print(json.dumps({"status": "FAIL" if errors else "PASS", "errors": errors}, ensure_ascii=False))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
