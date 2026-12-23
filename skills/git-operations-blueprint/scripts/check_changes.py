#!/usr/bin/env python3
"""Read only the selected Git repository and scan staged regular-file blobs."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

PATTERNS = {
    "private_key_header": rb"-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY-----",
    "github_token_shape": rb"\b(?:gh[pousr]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{40,255})\b",
    "aws_key_shape": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "slack_token_shape": rb"\bxox[baprs]-[A-Za-z0-9-]{20,200}\b",
}
def redact(path):
    s = path.decode("utf-8", "replace")
    if any(re.search(p, path) for p in PATTERNS.values()):
        return "<redacted-path>"
    return s

def run(root, max_blob, max_total, max_files):
    env = {k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_CONFIG_GLOBAL"] = os.devnull
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_NO_LAZY_FETCH"] = "1"
    env["GIT_NO_REPLACE_OBJECTS"] = "1"
    def git(*args):
        p = subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
                            "-c", "core.hooksPath=" + os.devnull, "-C", str(root), *args],
                           env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
        if p.returncode:
            raise RuntimeError("git command failed")
        return p.stdout

    if Path(os.fsdecode(git("rev-parse","--show-toplevel").strip())).resolve() != root:
        raise RuntimeError("select exact repository root")
    def inventory(*args):
        fields = git("diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--name-status", "-z", *args).split(b"\0")
        if fields[-1] == b"": fields.pop()
        if len(fields) % 2:
            raise RuntimeError("unexpected diff record")
        return [(fields[i].decode("ascii"), fields[i+1]) for i in range(0,len(fields),2)]
    staged = inventory("--cached")
    unstaged = inventory()
    untracked = [p for p in git("ls-files","--others","--exclude-standard","-z").split(b"\0") if p]
    records={}
    for rec in git("ls-files","--stage","-z").split(b"\0"):
        if not rec: continue
        meta,path = rec.split(b"\t",1)
        mode,oid,stage=meta.split()
        if stage == b"0": records[path]=(mode,oid)
    skipped=[]
    findings=[]
    scanned=0
    total=0
    attempted=0
    for status,path in staged:
        if status=="D": continue
        attempted+=1
        if attempted > max_files:
            skipped.append({"reason":"remaining_staged_files_over_limit"})
            break
        parts=path.lower().replace(b"\\",b"/").split(b"/")
        name=parts[-1]
        if ((name==b".env" or name.startswith(b".env.")) and name not in {b".env.example",b".env.sample",b".env.template"}
            or name in {b"id_rsa",b"id_dsa",b"id_ecdsa",b"id_ed25519"}
            or name.endswith((b".key",b".p12",b".pfx"))):
            findings.append({"path":redact(path),"kind":"potential_sensitive_filename"})
        if any(p in {b"__pycache__",b".pytest_cache",b".mypy_cache",b".ruff_cache",b"node_modules"} for p in parts) or name.endswith((b".pyc",b".pyo")):
            findings.append({"path":redact(path),"kind":"generated_cache_or_dependency_path"})
        if len(findings)>=200:
            skipped.append({"reason":"findings_limit_reached"})
            break
        entry=records.get(path)
        if entry is None or entry[0] not in (b"100644",b"100755"):
            skipped.append({"path":redact(path),"reason":"unmerged_non_regular_or_submodule"})
            continue
        oid=entry[1].decode("ascii")
        if not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}",oid):
            raise RuntimeError("invalid index object ID")
        size=int(git("cat-file","-s",oid))
        if size > max_blob or total + size > max_total:
            skipped.append({"path":redact(path),"reason":"blob_or_total_byte_limit"})
            continue
        data=git("cat-file","blob",oid)
        total+=len(data)
        if len(data)!=size or b"\0" in data:
            skipped.append({"path":redact(path),"reason":"binary_or_unexpected_blob"})
            continue
        scanned+=1
        for kind,pattern in PATTERNS.items():
            for match in re.finditer(pattern,data):
                findings.append({"path":redact(path),"line":data.count(b"\n",0,match.start())+1,"kind":kind})
                if len(findings)>=200: break
            if len(findings)>=200: break
        if len(findings)>=200:
            skipped.append({"reason":"findings_limit_reached"})
            break
    def rows(records):
        return [{"change":s,"path":redact(p)} for s,p in records[:max_files]]
    if any(len(x)>max_files for x in (staged,unstaged,untracked)):
        skipped.append({"reason":"inventory_output_limit"})
    status="FAIL" if findings else "BLOCKED" if skipped else "PASS"
    return {"status":status,"staged":rows(staged),"unstaged":rows(unstaged),
            "untracked":[redact(p) for p in untracked[:max_files]],"findings":findings,
            "skipped":skipped,"scanned_blobs":scanned,"bytes_read":total,
            "limitations":["Only regular staged index blobs are secret-scanned; unstaged and untracked paths are inventoried only.",
            "Known token/key shapes and selected sensitive/generated filenames only; no entropy, validity, historical or semantic checks.",
            "Trusted repositories only: local Git configuration and filters may affect unstaged inspection; no OS sandbox is provided.",
            "Binary, non-regular, oversized and unresolved entries are not scanned. Git commands have local timeouts."]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True,type=Path)
    p.add_argument("--max-blob-bytes",type=int,default=2_000_000)
    p.add_argument("--max-total-bytes",type=int,default=30_000_000)
    p.add_argument("--max-files",type=int,default=5000)
    a=p.parse_args()
    try:
        if min(a.max_blob_bytes,a.max_total_bytes,a.max_files)<1 or not a.root.is_dir():
            raise ValueError()
        result=run(a.root.resolve(),a.max_blob_bytes,a.max_total_bytes,a.max_files)
    except (ValueError,OSError,RuntimeError,subprocess.TimeoutExpired):
        result={"status":"BLOCKED","reason":"invalid input, repository root, unreadable index or Git failure"}
    print(json.dumps(result,ensure_ascii=True,indent=2))
    return {"PASS":0,"FAIL":1,"BLOCKED":2}[result["status"]]
if __name__=="__main__":
    sys.exit(main())
