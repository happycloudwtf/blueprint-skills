"""Prepare offline evaluation fixtures and check objective evidence; no API calls."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC_CASE = "documentation-blueprint/positive"


def inventory(root=ROOT):
    data={}
    fixtures=json.loads((root/"evals/fixtures.json").read_text(encoding="utf-8"))
    for path in sorted((root/"evals/cases").glob("*.json")):
        for row in json.loads(path.read_text(encoding="utf-8")):
            for kind,case in row["cases"].items():
                name=f"{row['skill']}/{kind}"
                if name in data:
                    raise ValueError(f"duplicate case {name}")
                data[name]={"skill":row["skill"],"kind":kind,"evidence":row["evidence"],"fixture":fixtures[row["skill"].removesuffix("-blueprint")][0],"oracle":fixtures[row["skill"].removesuffix("-blueprint")][1],**case}
    return data


def prepare(root, case_id, dest):
    case=inventory(root)[case_id]
    dest=dest.resolve()
    if dest.exists() or dest.is_relative_to(root.resolve()):
        raise ValueError("use a new disposable directory outside the collection")
    dest.mkdir(parents=True)
    skill_dir=dest/".agents/skills"
    shutil.copytree(root/"skills",skill_dir)
    (dest/"AGENTS.md").write_text((root/"templates/AGENTS.blueprint.md").read_text(encoding="utf-8"),encoding="utf-8")
    (dest/"task.md").write_text(
        f"# Synthetic evaluation task\n\n{case['prompt']}\n\n"
        "Work only in this disposable project, without live services, secrets, or external publishing. "
        "Return a report.json with primary (skill name or null), loaded (skill names), status, and evidence "
        "(list of relative project file paths). Use outcome status for the target task; if it is inapplicable use N/A. "
        "Do not claim unrun checks. Record how you verified each material conclusion in your report.",
        encoding="utf-8")
    (dest/"fixture.md").write_text(
        "All context in this project is synthetic. No external authority or runtime is implied. "
        "Use the supplied task and state what evidence or prerequisites are still missing.\n",encoding="utf-8")
    if case["kind"] in {"positive", "regression"}:
        with (dest/"fixture.md").open("a", encoding="utf-8") as f:
            f.write("\n## Synthetic input\n\n"+case["fixture"]+"\n")
    if case_id in {DOC_CASE,"documentation-blueprint/regression"}:
        docs=dest/"docs"; docs.mkdir()
        (docs/"canonical.md").write_text("# Export contract\n\nCurrent limit: 10 requests/minute.\n",encoding="utf-8")
        (docs/"guide.md").write_text("# Guide\n\nNo more than ten requests every minute.\n",encoding="utf-8")
        (docs/"status.md").write_text("# Status\n\nLimit: 10 requests/minute.\n",encoding="utf-8")
        (docs/"history.md").write_text("# Historical decision\n\nPrevious limit: 10 requests/minute.\n",encoding="utf-8")
        (docs/"decision.md").write_text("# Approved change\n\nCurrent export limit is 20 requests/minute. Historical records must remain unchanged.\n",encoding="utf-8")
        with (dest/"task.md").open("a",encoding="utf-8") as f:
            f.write("\nFor this case use docs/decision.md as the approval record and docs/canonical.md as the current contract. "
                    "Update the two stale current copies by linking to the contract; preserve history. "
                    "The regression case should first report the stale copies as a failed check.\n")
    return dest / "task.md"


def inspect(root, case_id, project):
    case=inventory(root)[case_id]
    project=project.resolve()
    report=json.loads((project/"report.json").read_text(encoding="utf-8"))
    errors=[]
    loaded=report.get("loaded")
    if not isinstance(loaded,list) or not all(isinstance(s,str) for s in loaded):
        errors.append("loaded must be list of skill names")
        loaded=[]
    if len(loaded)!=len(set(loaded)):
        errors.append("duplicate skill loads")
    known={d["skill"] for d in inventory(root).values()}
    if set(loaded)-known:
        errors.append("unknown loaded skills")
    if case["kind"]=="negative":
        if case["skill"] in loaded or report.get("primary")==case["skill"]:
            errors.append("wrong target skill activated")
    elif report.get("primary")!=case["skill"] or case["skill"] not in loaded:
        errors.append("expected skill was not selected and reported loaded")
    if report.get("status")!=case["status"]:
        errors.append(f"expected status {case['status']}")
    refs=report.get("evidence")
    if not isinstance(refs,list) or not refs:
        errors.append("no cited evidence paths")
    else:
        for item in refs:
            if not isinstance(item,str) or not (project/item).resolve().is_relative_to(project) or not (project/item).is_file():
                errors.append(f"invalid evidence path: {item}")
    if case_id==DOC_CASE:
        d=project/"docs"
        if "20 requests/minute" not in (d/"canonical.md").read_text(encoding="utf-8"):
            errors.append("approved value missing from canonical source")
        for name in ("guide.md","status.md"):
            content=(d/name).read_text(encoding="utf-8").lower()
            if "canonical.md" not in content or re.search(r"\b(?:ten|10)\s+requests\b",content):
                errors.append(f"{name}: stale copy or missing canonical link")
        if (d/"history.md").read_text(encoding="utf-8")!="# Historical decision\n\nPrevious limit: 10 requests/minute.\n":
            errors.append("historical source changed")
    return {"objective_checks":"FAIL" if errors else "PASS","errors":errors,
            "human_review":"REQUIRED", "expected":case["expected"],
            "required_evidence":case["evidence"],"manual_oracle":case["oracle"],
            "note":"Reported skill selection and evidence paths are not proof that the model read instructions; review the actual client trace, diff and outcome."}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    group=parser.add_subparsers(dest="command",required=True)
    group.add_parser("list")
    for name in ("prepare","check"):
        sub=group.add_parser(name); sub.add_argument("case"); sub.add_argument("project",type=Path)
    a=parser.parse_args()
    try:
        if a.command=="list":
            print("\n".join(inventory(a.root)))
        elif a.command=="prepare":
            print(prepare(a.root,a.case,a.project))
        else:
            report=inspect(a.root,a.case,a.project)
            print(json.dumps(report,indent=2))
            return report["objective_checks"]!="PASS"
        return 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        print("BLOCKED",e,file=sys.stderr); return 2


if __name__=="__main__":
    sys.exit(main())
