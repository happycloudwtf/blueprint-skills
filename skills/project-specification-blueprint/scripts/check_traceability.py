"""Validate a JSON traceability manifest; does not execute tests or inspect evidence."""
import argparse
import json
from pathlib import Path, PureWindowsPath
import re
import sys


def pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError
        result[key] = value
    return result


ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*\Z")


def token(value):
    return isinstance(value, str) and ID.fullmatch(value) is not None


def records(data, key):
    value = data.get(key)
    if not isinstance(value, list) or not all(isinstance(item, dict) for item in value):
        raise ValueError
    return value


def run(args):
    with Path(args.input).open(encoding="utf-8-sig") as file:
        data = json.load(file, object_pairs_hook=pairs)
    if not isinstance(data, dict):
        raise ValueError
    project = Path(args.project).resolve(strict=True) if args.project else None
    if project and not project.is_dir():
        raise ValueError
    issues = []
    identifiers = set()
    acceptance = {}
    passed = set()

    def issue(status, code, ident=None):
        entry = {"status": status, "code": code}
        if ident is not None:
            entry["id"] = ident
        issues.append(entry)

    def register(item):
        ident = item.get("id")
        if not token(ident):
            issue("FAIL", "invalid_or_missing_id")
            return None
        if ident in identifiers:
            issue("FAIL", "duplicate_id", ident)
            return None
        identifiers.add(ident)
        return ident

    def links(entries, ident, mandatory):
        if not isinstance(entries, list):
            issue("FAIL", "invalid_reference_list", ident)
            return False
        if not entries:
            if mandatory:
                issue("FAIL", "missing_reference", ident)
            return False
        verified = True
        for entry in entries:
            if not isinstance(entry, dict) or set(entry) != {"kind", "ref"}:
                issue("FAIL", "invalid_reference", ident)
                verified = False
                continue
            kind, ref = entry["kind"], entry["ref"]
            if not isinstance(ref, str) or not ref.strip():
                issue("FAIL", "invalid_reference", ident)
                verified = False
            elif kind == "reference":
                issue("BLOCKED", "manual_reference_verification", ident)
                verified = False
            elif kind == "file":
                path = Path(ref)
                windows = PureWindowsPath(ref)
                if path.is_absolute() or windows.drive or windows.root or ".." in path.parts or ".." in windows.parts:
                    issue("FAIL", "unsafe_file_reference", ident)
                    verified = False
                elif not project:
                    issue("BLOCKED", "project_required", ident)
                    verified = False
                else:
                    try:
                        resolved = (project / path).resolve()
                        if not resolved.is_relative_to(project):
                            issue("FAIL", "unsafe_file_reference", ident)
                            verified = False
                        elif not resolved.is_file():
                            issue("FAIL", "file_reference_missing", ident)
                            verified = False
                    except (OSError, ValueError, RuntimeError):
                        issue("BLOCKED", "file_reference_unavailable", ident)
                        verified = False
            else:
                issue("FAIL", "invalid_reference_kind", ident)
                verified = False
        return verified

    requirements = records(data, "requirements")
    if not requirements:
        issue("BLOCKED", "no_requirements")
    for item in requirements:
        ident = register(item)
        if ident is None:
            continue
        status = item.get("status")
        if status not in ("approved", "proposed", "open", "inferred", "rejected", "obsolete"):
            issue("FAIL", "invalid_requirement_status", ident)
            continue
        active = status not in ("rejected", "obsolete")
        if active and status != "approved":
            issue("BLOCKED", "requirement_not_approved", ident)
        links(item.get("sources", []), ident, active)
        criteria = records(item, "acceptance")
        if active and not criteria:
            issue("FAIL", "acceptance_missing", ident)
        for criterion in criteria:
            criterion_id = register(criterion)
            if criterion_id:
                description = criterion.get("description")
                if not isinstance(description, str) or not description.strip():
                    issue("FAIL", "acceptance_description_missing", criterion_id)
                acceptance[criterion_id] = status

    for test in records(data, "tests"):
        ident = register(test)
        if ident is None:
            continue
        targets = test.get("acceptance_ids")
        if not isinstance(targets, list) or not targets or not all(token(x) for x in targets):
            issue("FAIL", "missing_or_invalid_acceptance_ids", ident)
            continue
        if len(set(targets)) != len(targets):
            issue("FAIL", "duplicate_acceptance_reference", ident)
        valid_targets = [x for x in targets if x in acceptance]
        if len(valid_targets) != len(targets):
            issue("FAIL", "unknown_acceptance_reference", ident)
        status = test.get("status")
        if status not in ("PASS", "FAIL", "BLOCKED", "N/A"):
            issue("FAIL", "invalid_test_status", ident)
            continue
        evidence_ok = links(test.get("evidence", []), ident, status == "PASS")
        if status == "PASS" and evidence_ok:
            passed.update(valid_targets)
        elif status == "FAIL":
            issue("FAIL", "test_reported_failure", ident)
        elif status == "BLOCKED":
            issue("BLOCKED", "test_reported_blocked", ident)
        elif status == "N/A":
            reason = test.get("reason")
            if not isinstance(reason, str) or not reason.strip():
                issue("FAIL", "not_applicable_reason_missing", ident)
    for ident, status in sorted(acceptance.items()):
        if status == "approved" and ident not in passed:
            issue("BLOCKED", "approved_acceptance_without_verified_record", ident)
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--project")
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
