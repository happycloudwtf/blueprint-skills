# Delegation ownership check

Run with Python 3.11+ (stdlib only):

    python -B check_ownership.py --input ownership.json

Provide an explicit JSON plan. Each task declares its ID, read/write path scopes and prerequisite task IDs (empty arrays are valid):

~~~json
{"tasks":[{"id":"analysis","reads":["src/lib.py"],"writes":[],"depends_on":[]},{"id":"implementation","reads":[],"writes":["src/lib.py"],"depends_on":["analysis"]}]}
~~~

Paths are relative to one shared project root; write a literal path or a directory suffix `/**` (e.g. `docs/**`). Slash and backslash are normalized; paths are compared case-insensitively with Unicode normalization. Absolute paths, traversal, ambiguous wildcards and reserved Windows path segments are rejected. Directory containment and file-parent shape collisions are conservative. Read/read overlap is allowed; dependent tasks may share paths but must actually run sequentially. Independent task pairs may not overlap write/write or read/write. Missing dependencies, duplicate IDs and cyclic plans fail.

Output JSON: PASS=0, FAIL=1, BLOCKED=2 for unusable/unsupported input or resource cap (8 MiB, 1000 tasks, 10000 scopes, 10 million comparisons). Up to 200 issue details, count preserved. This is a read-only analysis of a declared plan, not actual filesystem ownership or authorization. Symlinks, junctions, aliases, runtime access, and unreported writes are not resolved. Verify sandbox permissions and actual diffs separately.
