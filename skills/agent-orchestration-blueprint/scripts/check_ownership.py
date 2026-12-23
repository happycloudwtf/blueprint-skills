#!/usr/bin/env python3
"""Read-only collision and dependency audit for an explicit JSON delegation plan."""
from __future__ import annotations

import argparse
from collections import deque
import json
from pathlib import Path
import re
import sys
import unicodedata

LIMIT = 8 * 1024 * 1024
MAX_TASKS = 1000
MAX_SCOPES = 10000


class InputError(ValueError):
    pass


def strict_object(pairs):
    out={}
    for key,value in pairs:
        if key in out:
            raise InputError("duplicate JSON object key")
        out[key]=value
    return out


def scope(raw):
    if not isinstance(raw,str) or not raw or raw!=raw.strip():
        raise InputError("scope must be a nonempty relative path")
    path=raw.replace("\\","/")
    directory=path.endswith("/**")
    if directory:
        path=path[:-3]
    if not path or path.startswith("/") or re.match(r"^[A-Za-z]:",path) or re.search(r'[*?[\]{}:\x00-\x1f<>|"]',path):
        raise InputError("scope requires a relative literal path or a directory followed by /**")
    components=path.split("/")
    if any(not c or c in {".",".."} or c.endswith((" ",".")) for c in components):
        raise InputError("scope contains ambiguous, empty, dot, or traversal segments")
    if any(re.fullmatch(r"(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?",c,re.I) for c in components):
        raise InputError("scope contains a reserved Windows path segment")
    return tuple(unicodedata.normalize("NFC",c).casefold() for c in components), directory


def overlap(a,b):
    # A literal parent file vs a child path is also incompatible (file/directory
    # shape collision), even if neither claims a subtree.
    p,q=a[0],b[0]
    return p[:min(len(p),len(q))]==q[:min(len(p),len(q))]


def strings(obj,key,required=False):
    if required and key not in obj:
        raise InputError(f"task must explicitly declare {key}")
    v=obj.get(key,[])
    if not isinstance(v,list) or any(not isinstance(x,str) or not x.strip() for x in v):
        raise InputError(f"{key} must contain nonempty strings")
    return v


def audit(data):
    if not isinstance(data,dict) or not isinstance(data.get("tasks"),list):
        raise InputError("document must contain a tasks array")
    if len(data["tasks"])>MAX_TASKS:
        raise InputError("task cap exceeded")
    issues=[]
    count=0
    def issue(code,**details):
        nonlocal count
        count+=1
        if len(issues)<200:
            issues.append({"code":code,**details})
    tasks={}
    total_scopes=0
    for i,t in enumerate(data["tasks"]):
        if not isinstance(t,dict) or not isinstance(t.get("id"),str) or not t["id"].strip():
            raise InputError("each task requires a nonempty string id")
        ident=t["id"]
        reads=strings(t,"reads",True)
        writes=strings(t,"writes",True)
        deps=strings(t,"depends_on",True)
        rscopes,wscopes=[scope(x) for x in reads],[scope(x) for x in writes]
        total_scopes+=len(reads)+len(writes)
        if total_scopes>MAX_SCOPES:
            raise InputError("scope cap exceeded")
        if ident in tasks:
            issue("duplicate_task_id",id=ident,index=i)
            continue
        if len(set(deps))!=len(deps):
            issue("duplicate_dependency",id=ident)
        tasks[ident]=(set(deps),sorted(set(rscopes)),sorted(set(wscopes)))
    dep={name: t[0]&tasks.keys() for name,t in tasks.items()}
    for name,t in tasks.items():
        for missing in sorted(t[0]-tasks.keys()):
            issue("missing_dependency",id=name,dependency=missing)
    indegree={name:len(d) for name,d in dep.items()}
    reverse={name:[] for name in tasks}
    for name,deps in dep.items():
        for d in deps:
            reverse[d].append(name)
    queue=deque(sorted(name for name,v in indegree.items() if not v))
    transitive={name:set() for name in tasks}
    processed=[]
    while queue:
        cur=queue.popleft()
        processed.append(cur)
        for nxt in sorted(reverse[cur]):
            transitive[nxt].add(cur)
            transitive[nxt].update(transitive[cur])
            indegree[nxt]-=1
            if indegree[nxt]==0:
                queue.append(nxt)
    unresolved=sorted(tasks.keys()-set(processed))
    if unresolved:
        issue("dependency_cycle_or_blocked_by_cycle",tasks=unresolved)
    # No safe concurrency schedule can be inferred for cyclic nodes.
    ordered=sorted(processed)
    independent=0
    checked=0
    for i,a in enumerate(ordered):
        ad,ar,aw=tasks[a]
        for b in ordered[i+1:]:
            if a in transitive[b] or b in transitive[a]:
                continue
            independent+=1
            bd,br,bw=tasks[b]
            for label,aa,bb in (("write_write",aw,bw),("write_read",aw,br),("read_write",ar,bw)):
                for p in aa:
                    for q in bb:
                        checked+=1
                        if checked>10_000_000:
                            raise InputError("scope comparison cap exceeded; split the plan")
                        if overlap(p,q):
                            fmt=lambda x:"/".join(x[0])+("/**" if x[1] else "")
                            issue("concurrent_scope_overlap",tasks=[a,b],kind=label,scopes=[fmt(p),fmt(q)])
    # Stable issue ordering across Python hash seeds.
    issues.sort(key=lambda i: json.dumps(i,sort_keys=True))
    return {"status":"FAIL" if count else "PASS","task_count":len(tasks),"independent_pairs":independent,"scope_comparisons":checked,"issue_count":count,"issues":issues,"issues_truncated":count>len(issues)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",required=True,type=Path)
    args=parser.parse_args()
    try:
        with args.input.open("rb") as f:
            raw=f.read(LIMIT+1)
        if len(raw)>LIMIT:
            raise InputError("input exceeds 8 MiB")
        data=json.loads(raw.decode("utf-8-sig"),object_pairs_hook=strict_object)
        result=audit(data)
    except InputError as e:
        result={"status":"BLOCKED","issues":[{"code":"invalid_plan","detail":str(e)}]}
    except (OSError,ValueError,UnicodeError,RecursionError):
        result={"status":"BLOCKED","issues":[{"code":"unreadable_or_invalid_json"}]}
    print(json.dumps(result,ensure_ascii=True,sort_keys=True))
    return {"PASS":0,"FAIL":1,"BLOCKED":2}[result["status"]]


if __name__=="__main__":
    sys.exit(main())
