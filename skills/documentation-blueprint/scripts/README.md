# Scoped documentation checks

Python 3.11+; no dependencies, network or edits. Run from the project root (or supply absolute paths):

```powershell
python skills/documentation-blueprint/scripts/check_docs.py --root . --docs docs --entry docs/README.md
```

Repeat `--entry` for multiple navigation roots. Paths must be inside the explicitly selected root. Supply `--max-files`, `--max-file-bytes`, `--max-total-bytes`, `--max-candidates`, `--max-pairs` or `--max-paragraphs` to adjust bounded scanning.

Output JSON: PASS (0) means implemented checks completed without detected errors, FAIL (1) means an issue was detected, BLOCKED (2) means coverage was incomplete or input invalid; a detected failure takes precedence over incomplete coverage.

Checks local inline Markdown links and reference definitions, heading anchors and source-line ranges, reachability from the selected entry points, and heuristic duplicate-paragraph candidates. Candidates contain locations and scores, not paragraph contents; inspect them manually before changing canonical sources. No HTML/wiki-link or renderer validation, network requests, symlink traversal, or semantic duplicate guarantee. Orphans are relative to the selected scope and entry points.
