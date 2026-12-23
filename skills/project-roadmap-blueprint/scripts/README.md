# Explicit roadmap check

Run with Python 3.11+ (stdlib only):

    python -B check_roadmap.py --input roadmap.json

Provide each task with a stable `id`, `status`, explicit `depends_on`, `blockers`, and `acceptance` arrays. Example:

~~~json
{"tasks":[{"id":"D-01","status":"done","depends_on":[],"blockers":[],"acceptance":[{"criterion":"Local checks","status":"PASS","reference":"test-report.txt#D-01"}]},{"id":"D-02","status":"blocked","depends_on":["D-01"],"blockers":[{"reason":"Awaiting acceptance","unblocking_action":"Obtain approval"}],"owner":"Project owner","next_action":"Request acceptance","acceptance":[]}]}
~~~

States: idea, planned, ready, in-progress, blocked, in-review, done, deferred, cancelled. Active states (ready, in-progress, blocked, in-review) require an owner and next action. Blocked requires an explicit blocker with reason/action; only list unresolved blockers. Deferred/cancelled require a reason. Ready, in-progress, in-review and done require completed prerequisites and no unresolved blockers. Dependencies must exist and form an acyclic graph.

Acceptance entries have a distinct nonempty criterion; status PASS needs a nonempty evidence reference. WAIVED needs an approver, reason, and reference. FAIL, BLOCKED, N/A, and PENDING do not qualify for completion. Done requires nonempty acceptance and only evidenced PASS or explicit WAIVED entries.

JSON output: PASS=0, FAIL=1, BLOCKED=2 (invalid/unreadable input). Limits: 8 MiB and 10000 tasks, 200 returned issues with total count. This tool is read-only, does not parse Markdown or open evidence references, and sets `evidence_verified` to false even on PASS. Independently validate the cited evidence, approval authenticity, and project-specific completion gates. It cannot establish that a test actually ran.
