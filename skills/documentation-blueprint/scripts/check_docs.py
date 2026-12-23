#!/usr/bin/env python3
"""Read-only scoped Markdown checks; duplicate matches are review candidates."""
from __future__ import annotations

import argparse
import itertools
import json
import os
import re
import stat
import sys
import unicodedata
from collections import defaultdict, deque
from pathlib import Path
from urllib.parse import unquote, urlsplit

FENCE = re.compile(r"^\s*(" + chr(96) + r"{3,}|~{3,})")
LINK = re.compile(r"\]\(\s*(?:<([^>\n]+)>|([^)\s]+))")
REF = re.compile(r"^\s*\[[^\]]+\]:\s*(?:<([^>\n]+)>|(\S+))")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$")
WORDS = re.compile(r"[^\W_]+", re.UNICODE)
LINE_ANCHOR = re.compile(r"L([0-9]+)(?:-L?([0-9]+))?$", re.I)
SKIP_DIRS = {".git", ".agents", ".venv", "venv", "node_modules", "__pycache__", ".blueprint-skills"}
LIMITS = {"max_files": 5000, "max_file_bytes": 4_000_000, "max_total_bytes": 50_000_000,
          "max_candidates": 200, "max_pairs": 100_000, "max_paragraphs": 10_000}


def is_link(p: Path) -> bool:
    try:
        return p.is_symlink() or bool(getattr(p.lstat(), "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0))
    except FileNotFoundError:
        return False


def safe_path(root: Path, path: Path) -> Path:
    if path.is_absolute():
        candidate = path
    else:
        candidate = root / path
    # Inspect the lexical path first; do not follow even an in-project symlink.
    candidate = Path(os.path.abspath(candidate))
    if not candidate.is_relative_to(root):
        raise ValueError("outside project")
    current = root
    for part in candidate.relative_to(root).parts:
        current /= part
        if is_link(current):
            raise ValueError("linked/reparse path")
    if not candidate.resolve().is_relative_to(root):
        raise ValueError("outside project")
    return candidate


def plain_lines(text):
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        m = FENCE.match(line)
        if m:
            marker = m[1]
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            yield n, ""
        elif fence is None:
            yield n, line
        else:
            yield n, ""


def anchors(lines):
    found, counts = set(), defaultdict(int)
    previous = ""
    for _, line in lines:
        for ident in re.findall(r'<(?:a|span)\s+(?:id|name)=["\']([^"\']+)', line, re.I):
            found.add(ident)
        m = HEADING.match(line)
        title = m[1] if m else previous.strip() if previous.strip() and re.fullmatch(r"\s{0,3}(?:=+|-+)\s*", line) else None
        if title:
            title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)
            slug = re.sub(r"[^\w\- ]", "", unicodedata.normalize("NFC", title).lower()).replace(" ", "-")
            occurrence = counts[slug]
            counts[slug] += 1
            candidate = slug + (f"-{occurrence}" if occurrence else "")
            while candidate in found:
                occurrence += 1
                candidate = f"{slug}-{occurrence}"
            found.add(candidate)
        previous = line
    return found


def paragraphs(lines, file):
    group, start = [], None
    for n, line in [*lines, (0, "")]:
        skip = (not line.strip() or HEADING.match(line) or line.lstrip().startswith(("#", "|", "<", "-", "*", ">")))
        if skip:
            words = tuple(WORDS.findall(" ".join(group).casefold()))
            if len(words) >= 12:
                yield file, start, words
            start, group = None, []
        else:
            if start is None:
                start = n
            group.append(line)


def run(root, docs, entries, limits):
    issues, blocked, candidates = [], [], []
    names, records, graph = set(), {}, defaultdict(set)
    stats = {"markdown_files": 0, "links": 0, "anchor_checks": 0,
             "bytes_read": 0, "duplicate_pairs_checked": 0, "duplicate_candidates_truncated": False}
    root = root.resolve()
    scope = safe_path(root, docs)
    if not scope.is_dir():
        raise ValueError("documentation directory does not exist")
    entries = [safe_path(root, p) for p in entries]
    if not entries:
        entries = [p for p in (scope / "README.md", root / "README.md") if p.is_file() and not is_link(p)]
    if not entries:
        blocked.append({"kind": "no_entry_points", "reason": "provide --entry or an existing README"})
    for p in entries:
        if not p.is_file() or p.suffix.lower() != ".md":
            blocked.append({"kind": "invalid_entry_point", "path": p.relative_to(root).as_posix()})
    def rel(p):
        return p.relative_to(root).as_posix()

    def register(p):
        if p in names:
            return True
        if len(names) >= limits["max_files"]:
            blocked.append({"kind": "file_limit", "limit": limits["max_files"]})
            return False
        names.add(p)
        return True

    stop = False
    for path, dirs, files in os.walk(scope, followlinks=False):
        current = Path(path)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not is_link(current / d))
        for filename in sorted(files):
            p = current / filename
            if p.suffix.lower() != ".md" or is_link(p):
                continue
            if not register(p):
                stop = True
                break
        if stop:
            break
    for p in entries:
        if p.is_file() and p.suffix.lower() == ".md":
            register(p)

    def read(p):
        if p in records:
            return records[p]
        if len(records) >= limits["max_files"]:
            blocked.append({"kind": "file_limit", "path": rel(p)})
            return None
        try:
            if p.stat().st_size > limits["max_file_bytes"]:
                blocked.append({"kind": "file_size_limit", "path": rel(p)})
                return None
            with p.open("rb") as h:
                raw = h.read(limits["max_file_bytes"] + 1)
            if len(raw) > limits["max_file_bytes"] or stats["bytes_read"] + len(raw) > limits["max_total_bytes"]:
                blocked.append({"kind": "byte_limit", "path": rel(p)})
                return None
            stats["bytes_read"] += len(raw)
            text = raw.decode("utf-8-sig")
            records[p] = (list(plain_lines(text)), len(text.splitlines()))
            return records[p]
        except (OSError, UnicodeError):
            blocked.append({"kind": "unreadable_text", "path": rel(p)})
            return None

    for p in sorted(names):
        data = read(p)
        if data is None:
            continue
        stats["markdown_files"] += 1
        for n, line in data[0]:
            matches = list(LINK.finditer(line))
            ref = REF.match(line)
            if ref:
                matches.append(ref)
            for match in matches:
                value = match[1] or match[2]
                try:
                    parsed = urlsplit(value)
                except ValueError:
                    issues.append({"kind": "malformed_link", "path": rel(p), "line": n})
                    continue
                if parsed.scheme or parsed.netloc:
                    # Reject local drive notation; network destinations are never accessed.
                    if re.match(r"^[A-Za-z]:[\\/]", value) or parsed.scheme.lower() == "file":
                        issues.append({"kind": "unsafe_local_link", "path": rel(p), "line": n})
                    continue
                stats["links"] += 1
                raw = unquote(parsed.path)
                try:
                    if raw.startswith(("/", "\\")) or "\\" in raw:
                        raise ValueError("nonrelative path")
                    target = safe_path(root, p.parent / raw if raw else p)
                except ValueError:
                    issues.append({"kind": "unsafe_local_link", "path": rel(p), "line": n})
                    continue
                if not target.exists():
                    issues.append({"kind": "missing_link", "path": rel(p), "line": n})
                    continue
                if target.is_dir():
                    if parsed.fragment:
                        issues.append({"kind": "directory_fragment", "path": rel(p), "line": n})
                    continue
                if target in names:
                    graph[p].add(target)
                if not parsed.fragment:
                    continue
                frag = unquote(parsed.fragment)
                stats["anchor_checks"] += 1
                if target.suffix.lower() != ".md" and not LINE_ANCHOR.fullmatch(frag):
                    blocked.append({"kind": "unsupported_fragment", "path": rel(p), "line": n})
                    continue
                target_data = read(target)
                if target_data is None:
                    continue
                lm = LINE_ANCHOR.fullmatch(frag)
                if lm:
                    lo, hi = int(lm[1]), int(lm[2] or lm[1])
                    valid = 1 <= lo <= hi <= target_data[1]
                else:
                    valid = frag in anchors(target_data[0])
                if not valid:
                    issues.append({"kind": "missing_anchor_or_line_range", "path": rel(p), "line": n})

    if entries and not blocked:
        seen, todo = set(), deque(entries)
        while todo:
            p = todo.popleft()
            if p not in seen:
                seen.add(p)
                todo.extend(graph[p] - seen)
        for p in sorted(names - seen):
            if p.is_relative_to(scope):
                issues.append({"kind": "orphan_from_entry_points", "path": rel(p)})

    paras = []
    for p in sorted(names):
        if p not in records:
            continue
        for para in paragraphs(records[p][0], rel(p)):
            if len(paras) >= limits["max_paragraphs"]:
                stats["duplicate_candidates_truncated"] = True
                break
            paras.append(para)
        if stats["duplicate_candidates_truncated"]:
            break
    sets = [set(p[2]) for p in paras]
    # Compare bounded pairs; report no paragraph text or link destination values.
    for i, j in itertools.combinations(range(len(paras)), 2):
        if stats["duplicate_pairs_checked"] >= limits["max_pairs"] or len(candidates) >= limits["max_candidates"]:
            stats["duplicate_candidates_truncated"] = True
            break
        stats["duplicate_pairs_checked"] += 1
        a, b = paras[i], paras[j]
        exact = a[2] == b[2]
        ratio = len(sets[i] & sets[j]) / len(sets[i] | sets[j])
        if exact or ratio >= .82:
            candidates.append({"kind": "exact" if exact else "near", "similarity": round(ratio, 3),
                               "left": {"path": a[0], "line": a[1]},
                               "right": {"path": b[0], "line": b[1]}})
    if stats["duplicate_candidates_truncated"]:
        blocked.append({"kind": "duplicate_review_limit", "reason": "increase explicit limits for a fuller comparison"})
    status = "FAIL" if issues else "BLOCKED" if blocked else "PASS"
    return {"status": status, "issues": issues, "blocked": blocked, "review_candidates": candidates, "stats": stats,
            "limitations": ["Inline Markdown links and reference definitions only; HTML/wiki links and rendering are not checked.",
                            "External destinations are not fetched. Symlink/reparse paths are not read.",
                            "Orphans are relative to scanned paths and selected entry points; duplicate similarity is heuristic, not semantic proof."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--docs", type=Path, required=True, help="directory inside root")
    parser.add_argument("--entry", type=Path, action="append", default=[])
    for key, default in LIMITS.items():
        parser.add_argument("--" + key.replace("_", "-"), type=int, default=default)
    a = parser.parse_args()
    try:
        limits = {key: getattr(a, key) for key in LIMITS}
        if not a.root.is_dir() or any(v < 1 for v in limits.values()):
            raise ValueError("invalid root or limits")
        result = run(a.root, a.docs, a.entry, limits)
    except (OSError, ValueError):
        result = {"status": "BLOCKED", "blocked": [{"kind": "invalid_input_or_unreadable_scope"}]}
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return {"PASS": 0, "FAIL": 1, "BLOCKED": 2}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
