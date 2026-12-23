# Specification traceability check

Run with Python 3.11+ from the skill directory:

```sh
python scripts/check_traceability.py --input trace.json --project /path/to/project
```

Supply an explicit JSON manifest:

```json
{
  "requirements": [
    {
      "id": "REQ-1",
      "status": "approved",
      "sources": [{"kind": "file", "ref": "docs/spec.md"}],
      "acceptance": [{"id": "AC-1", "description": "The result is visible."}]
    }
  ],
  "tests": [
    {
      "id": "TEST-1",
      "acceptance_ids": ["AC-1"],
      "status": "PASS",
      "evidence": [{"kind": "file", "ref": "tests/result.txt"}]
    }
  ]
}
```

Requirement statuses: approved, proposed, open, inferred, rejected, obsolete. All active requirements must have sources and acceptance criteria; unapproved active requirements block completion. Rejected/obsolete records can retain criteria and sources but do not require coverage. Test statuses: PASS, FAIL, BLOCKED, N/A (requires a nonempty `reason`; never counts as PASS). IDs must be unique across all three record types. Approved criteria need at least one declared PASS test with existing evidence. Reported failures and blocked tests remain visible even if other tests pass.

Use `kind: file` for relative paths within the explicitly supplied `--project` (absolute/traversal/symlink escapes rejected). `kind: reference` records a ticket, URL or other manual reference and blocks verification; it is never fetched. File references check existence only, not contents, anchors, freshness or provenance. The script does not read evidence contents, execute tests, validate claims or approve draft requirements. PASS means manifest-level checks and recorded-file coverage only, not independent proof of behavior.

JSON output: status and issues; exit 0 PASS, 1 FAIL, 2 BLOCKED. FAIL takes precedence when both issue types exist. No network or writes.
