#!/usr/bin/env python3
"""Check an explicit roadmap contract, not the underlying evidence."""
import argparse
import json
from pathlib import Path
from collections import deque

STATES = {"idea", "planned", "ready", "in-progress", "blocked", "in-review",
          "done", "deferred", "cancelled"}
ACTIVE = {"ready", "in-progress", "blocked", "in-review"}
DEPENDENT = {"ready", "in-progress", "in-review", "done"}


def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def nonfinite(_):
    raise ValueError("nonfinite JSON value")


def string(value):
    return isinstance(value, str) and bool(value.strip())


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("tasks"), list):
        raise ValueError("tasks array required")
    if len(data["tasks"]) > 10000:
        raise ValueError("task limit exceeded")
    entries = {}
    issues = []
    total = 0

    def issue(code, task=None):
        nonlocal total
        total += 1
        if len(issues) < 200:
            issues.append({"code": code, "task": task})

    for index, row in enumerate(data["tasks"]):
        if not isinstance(row, dict) or not string(row.get("id")):
            raise ValueError(f"invalid task object at index {index}")
        task = row["id"]
        state = row.get("status")
        deps = row.get("depends_on")
        blockers = row.get("blockers")
        acceptance = row.get("acceptance")
        if not isinstance(state, str) or state not in STATES:
            raise ValueError(f"invalid status at index {index}")
        if not isinstance(deps, list) or not all(string(d) for d in deps):
            raise ValueError(f"invalid dependencies at index {index}")
        if not isinstance(blockers, list) or any(not isinstance(b, dict) for b in blockers):
            raise ValueError(f"invalid blockers at index {index}")
        if not isinstance(acceptance, list) or any(not isinstance(a, dict) for a in acceptance):
            raise ValueError(f"invalid acceptance at index {index}")
        if task in entries:
            issue("duplicate_task_id", task)
        else:
            entries[task] = row
        if len(deps) != len(set(deps)):
            issue("duplicate_dependency", task)
        if state in ACTIVE and (not string(row.get("owner")) or not string(row.get("next_action"))):
            issue("active_task_missing_owner_or_next_action", task)
        if state == "blocked" and not blockers:
            issue("blocked_task_without_blocker", task)
        for blocker in blockers:
            if not string(blocker.get("reason")) or not string(blocker.get("unblocking_action")):
                issue("incomplete_blocker", task)
        if blockers and state in DEPENDENT:
            issue("unresolved_blocker", task)
        if state in {"deferred", "cancelled"} and not string(row.get("reason")):
            issue("missing_disposition_reason", task)
        if state == "done" and not acceptance:
            issue("done_without_acceptance", task)
        seen = set()
        for criterion in acceptance:
            name = criterion.get("criterion")
            if not string(name):
                issue("missing_criterion", task)
            elif name in seen:
                issue("duplicate_criterion", task)
            else:
                seen.add(name)
            status = criterion.get("status")
            if status not in ("PASS", "FAIL", "BLOCKED", "N/A", "PENDING", "WAIVED"):
                issue("invalid_evidence_status", task)
            if status == "PASS" and not string(criterion.get("reference")):
                issue("pass_without_evidence_reference", task)
            if status == "WAIVED" and not all(string(criterion.get(k)) for k in ("approved_by", "reason", "reference")):
                issue("waiver_without_approval_or_reference", task)
            if state == "done" and status not in ("PASS", "WAIVED"):
                issue("done_with_unverified_criterion", task)
    children = {t: [] for t in entries}
    incoming = {}
    for task, row in entries.items():
        valid = []
        for dependency in dict.fromkeys(row["depends_on"]):
            if dependency not in entries:
                issue("unknown_dependency", task)
            else:
                valid.append(dependency)
                children[dependency].append(task)
                if row["status"] in DEPENDENT and entries[dependency]["status"] != "done":
                    issue("prerequisite_not_done", task)
        incoming[task] = len(valid)
    queue = deque(t for t, count in incoming.items() if not count)
    while queue:
        for child in children[queue.popleft()]:
            incoming[child] -= 1
            if not incoming[child]:
                queue.append(child)
    for task, count in incoming.items():
        if count:
            issue("cyclic_or_cycle_blocked_dependency", task)
    return {"status": "FAIL" if total else "PASS",
            "tasks_checked": len(entries), "issue_count": total, "issues": issues,
            "issues_truncated": total > len(issues), "evidence_verified": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        with args.input.open("rb") as stream:
            raw = stream.read(8 * 1024 * 1024 + 1)
        if len(raw) > 8 * 1024 * 1024:
            raise ValueError("input size limit exceeded")
        result = check(json.loads(raw, object_pairs_hook=pairs, parse_constant=nonfinite))
    except (OSError, UnicodeError, ValueError, RecursionError):
        result = {"status": "BLOCKED", "issues": [{"code": "invalid_or_unreadable_input"}]}
    print(json.dumps(result, ensure_ascii=True))
    return {"PASS": 0, "FAIL": 1, "BLOCKED": 2}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
