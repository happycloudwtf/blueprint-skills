"""Locally plan, install, update and roll back selected Blueprint skill packages."""
from __future__ import annotations

import argparse
import hashlib
from contextlib import contextmanager
import json
import re
import stat
import subprocess
import sys
import uuid
from pathlib import Path

from blueprint_validate import frontmatter, yaml


def digest(b):
    return hashlib.sha256(b).hexdigest()


def read(path):
    return path.read_bytes() if path.is_file() else None


def linked(path):
    if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
        return True
    try:
        # Windows junction/reparse points also on Python 3.11.
        return bool(getattr(path.lstat(), "st_file_attributes", 0) &
                    getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0))
    except FileNotFoundError:
        return False


def path_under(root, rel):
    # Reject drive-qualified, rooted, traversal and symlink/junction paths.
    raw = Path(rel)
    if raw.is_absolute() or raw.anchor or ".." in raw.parts:
        raise ValueError(f"unsafe relative path: {rel}")
    target = root.joinpath(raw)
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"escaped root: {rel}")
    for component in [target, *target.parents]:
        if component == root:
            break
        if linked(component):
            raise ValueError(f"linked destination: {rel}")
    if target.exists() and not target.is_file() and target == root / raw:
        raise ValueError(f"not a regular file: {rel}")
    return target


def source_files(source, name):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError(f"bad skill name: {name}")
    root = source / "skills" / name
    if not root.is_dir() or not (root / "SKILL.md").is_file() or linked(root) or linked(root.parent) or not root.resolve().is_relative_to(source.resolve()):
        raise ValueError(f"skill not found or linked: {name}")
    try:
        meta,body=frontmatter(root/"SKILL.md")
        if meta.get("name")!=name or not isinstance(meta.get("description"),str) or not meta["description"].strip() or not body.strip():
            raise ValueError(f"invalid source skill metadata: {name}")
    except yaml.YAMLError as exc:
        raise ValueError(f"invalid source skill YAML: {name}: {exc}") from exc
    out = {}
    for item in sorted(root.rglob("*")):
        if linked(item) or not item.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"linked resource: {item}")
        if item.is_file():
            rel = item.relative_to(root)
            if any(x in (".git", "__pycache__", ".env", "id_ed25519", "id_rsa") or x.startswith(".env.") and not x.endswith(".example") for x in rel.parts):
                raise ValueError(f"private/generated resource: {item}")
            out[(Path(".agents/skills") / name / rel).as_posix()] = item.read_bytes()
    return out


def load_manifest(project):
    path = path_under(project, ".blueprint-skills/manifest.json")
    raw = read(path)
    if raw is None:
        return {"format": 1, "skills": {}}, None
    data = json.loads(raw)
    if data.get("format") != 1 or not isinstance(data.get("skills"), dict):
        raise ValueError("unrecognized manifest")
    for name,item in data["skills"].items():
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or not isinstance(item.get("files"), dict):
            raise ValueError("invalid manifest package")
        for rel,h in item["files"].items():
            if not rel.startswith(f".agents/skills/{name}/") or not re.fullmatch(r"[0-9a-f]{64}", h):
                raise ValueError("invalid managed file")
            path_under(project, rel)
    return data, raw


def revision(source):
    def git(*args):
        r = subprocess.run(["git", "-C", str(source), *args], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None
    return {"head": git("rev-parse","HEAD"), "dirty": bool(git("status","--porcelain"))}


def plan(source, project, names):
    old, raw = load_manifest(project)
    new = json.loads(json.dumps(old))
    changes, conflicts, observations = [], [], []
    rev = revision(source)
    for name in sorted(set(names)):
        fresh = source_files(source, name)
        hashes = {k:digest(b) for k,b in fresh.items()}
        prior = old["skills"].get(name, {}).get("files", {})
        for rel in sorted(set(fresh) | set(prior)):
            dest = path_under(project, rel)
            disk = read(dest)
            before = digest(disk) if disk is not None else None
            wanted = hashes.get(rel)
            base = prior.get(rel)
            # Adopt an identical unmanaged file, but never overwrite a local edit.
            if before == wanted:
                observations.append((rel, "same" if base else "adopt"))
                continue
            if base is None and before is not None or base is not None and before != base:
                conflicts.append((rel,"unmanaged or locally modified/missing"))
            else:
                changes.append((rel,disk,fresh.get(rel)))
        # Preserve and report unmanaged local additions, never absorb them.
        local = project / ".agents/skills" / name
        if local.is_dir():
            for child in sorted(local.rglob("*")):
                if linked(child):
                    conflicts.append((child.relative_to(project).as_posix(), "linked resource"))
                elif child.is_file():
                    rel = child.relative_to(project).as_posix()
                    if rel not in hashes and rel not in prior:
                        observations.append((rel, "local-extra-preserved"))
        new["skills"][name] = {
            "files": hashes,
            "source": "happycloudwtf/blueprint-skills",
            "revision": rev,
            "content_sha256": digest(json.dumps(hashes,sort_keys=True).encode()),
        }
    return raw,new,changes,conflicts,observations


def write_file(path, b):
    if b is None:
        if path.exists():
            path.unlink()
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b)


def apply_plan(project, raw, new, changes):
    manifest = path_under(project, ".blueprint-skills/manifest.json")
    if read(manifest) != raw:
        raise ValueError("manifest changed since planning")
    for rel,before,after in changes:
        if read(path_under(project,rel)) != before:
            raise ValueError(f"changed since planning: {rel}")
    backup_id = uuid.uuid4().hex
    backup = project / ".blueprint-skills" / "backups" / backup_id
    backup_marker = path_under(project, f".blueprint-skills/backups/{backup_id}/rollback.json")
    backup_marker.parent.mkdir(parents=True, exist_ok=False)
    new_raw = (json.dumps(new,indent=2,sort_keys=True)+"\n").encode()
    records=[]
    # Store every preimage before modifying any managed file.
    for i,(rel,before,after) in enumerate(changes):
        if before is not None:
            (backup / f"{i}.before").write_bytes(before)
        records.append({"path":rel,"before":i if before is not None else None,
                        "before_hash":digest(before) if before is not None else None,
                        "after_hash":digest(after) if after is not None else None})
    if raw is not None:
        (backup/"manifest.before").write_bytes(raw)
    backup_marker.write_text(json.dumps({"files":records,"manifest_before":raw is not None,
                                        "manifest_after_sha256":digest(new_raw),
                                        "manifest_before_sha256":digest(raw) if raw is not None else None},indent=2),encoding="utf-8")
    applied=[]
    try:
        for rel,before,after in changes:
            target=path_under(project,rel)
            if read(target)!=before:
                raise ValueError(f"changed while applying: {rel}")
            applied.append((target,before))
            write_file(target,after)
            if read(target)!=after:
                raise ValueError(f"post-write verification failed: {rel}")
        write_file(manifest,new_raw)
        if read(manifest)!=new_raw:
            raise ValueError("manifest post-write verification failed")
    except Exception:
        for target,before in reversed(applied):
            write_file(target,before)
        write_file(manifest,raw)
        raise
    return backup_id


def rollback(project, backup_id, apply):
    if not re.fullmatch(r"[0-9a-f]{32}",backup_id):
        raise ValueError("invalid rollback id")
    marker=path_under(project,f".blueprint-skills/backups/{backup_id}/rollback.json")
    data=json.loads(marker.read_text(encoding="utf-8"))
    backup=marker.parent
    manifest=path_under(project,".blueprint-skills/manifest.json")
    current=read(manifest)
    if current is None or digest(current)!=data["manifest_after_sha256"]:
        raise ValueError("manifest differs; refuse rollback after another update")
    restore=[]
    for row in data["files"]:
        if not row["path"].startswith(".agents/skills/"):
            raise ValueError("invalid rollback path")
        f=path_under(project,row["path"]); b=read(f)
        if (digest(b) if b is not None else None)!=row["after_hash"]:
            raise ValueError(f"locally modified after update: {row['path']}")
        i=row["before"]
        if i is not None and (not isinstance(i,int) or i<0):
            raise ValueError("invalid backup index")
        prior=read(path_under(project,f".blueprint-skills/backups/{backup_id}/{i}.before")) if i is not None else None
        if (digest(prior) if prior is not None else None)!=row["before_hash"]:
            raise ValueError("backup is missing or damaged")
        restore.append((f,b,prior))
    print("rollback plan:",len(restore),"files")
    if apply:
        prior=read(path_under(project,f".blueprint-skills/backups/{backup_id}/manifest.before")) if data["manifest_before"] else None
        if (digest(prior) if prior is not None else None) != data.get("manifest_before_sha256"):
            raise ValueError("previous manifest missing or damaged")
        done=[]
        try:
            for f,b,old in restore:
                if read(f)!=b:
                    raise ValueError(f"changed during rollback: {f}")
                done.append((f,b))
                write_file(f,old)
            write_file(manifest,prior)
        except Exception:
            for f,b in reversed(done):
                write_file(f,b)
            write_file(manifest,current)
            raise
        print("rollback applied")


@contextmanager
def operation_lock(project):
    lock=path_under(project,".blueprint-skills/operation.lock")
    lock.parent.mkdir(parents=True,exist_ok=True)
    with lock.open("x", encoding="utf-8") as f:
        f.write("Blueprint manager operation in progress\n")
    try:
        yield
    finally:
        lock.unlink()


def audit(source, project, names):
    manifest,_ = load_manifest(project)
    result=[]
    for name in sorted(set(names)):
        fresh=source_files(source,name)
        managed=manifest["skills"].get(name)
        record={"skill":name,"installed_revision":managed.get("revision") if managed else None,
                "source_revision":revision(source),"changed":[], "missing":[], "local_overrides":[]}
        for rel,expected in fresh.items():
            current=read(path_under(project,rel))
            if current is None: record["missing"].append(rel)
            elif digest(current)!=digest(expected): record["changed"].append(rel)
        if managed:
            for rel,base in managed["files"].items():
                current=read(path_under(project,rel))
                if (digest(current) if current is not None else None)!=base:
                    record["local_overrides"].append(rel)
        record["status"]=("local-override" if record["local_overrides"] else
            "update-available" if managed and (record["changed"] or record["missing"] or set(managed["files"])!=set(fresh)) else
            "unmanaged-different" if not managed and (record["changed"] or record["missing"]) else
            "managed-current" if managed else "unmanaged-identical")
        result.append(record)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument("--project",type=Path,required=True)
    parser.add_argument("--skill",action="append",default=[])
    parser.add_argument("--all-installed",action="store_true")
    parser.add_argument("--audit",action="store_true",help="compare installed copies and manifest without writes")
    parser.add_argument("--apply",action="store_true",help="otherwise preview only")
    parser.add_argument("--rollback")
    parser.add_argument("--expect-revision",help="require a clean checkout at this exact commit")
    a=parser.parse_args()
    source=a.source.resolve(); project=a.project.resolve()
    try:
        if not project.is_dir() or project==source or project.is_relative_to(source) or source.is_relative_to(project):
            raise ValueError("choose a separate existing project directory")
        if project==Path.home().resolve():
            raise ValueError("global home is not a project")
        if a.rollback:
            if a.skill or a.all_installed or a.audit:
                raise ValueError("rollback is separate from installation")
            if a.apply:
                with operation_lock(project):
                    rollback(project,a.rollback,True)
            else:
                rollback(project,a.rollback,False)
            return 0
        if a.expect_revision and revision(source)!={"head":a.expect_revision,"dirty":False}:
            raise ValueError("expected clean pinned revision does not match")
        names=a.skill[:]
        if a.all_installed:
            names+=list(load_manifest(project)[0]["skills"])
        if a.audit:
            if a.apply:
                raise ValueError("audit is read-only")
            if not names:
                path_under(project, ".agents/skills/.blueprint-directory-check")
                installed=project/".agents/skills"
                names=[d.name for d in installed.iterdir() if d.is_dir() and (source/"skills"/d.name/"SKILL.md").is_file()] if installed.is_dir() else []
            print(json.dumps(audit(source,project,names),indent=2))
            return 0
        if not names:
            raise ValueError("select --skill NAME or --all-installed")
        raw,new,changes,conflicts,observations=plan(source,project,names)
        for rel,kind in observations:
            print(kind.upper(),rel)
        for rel,before,after in changes:
            print("DELETE" if after is None else "CREATE" if before is None else "UPDATE",rel)
        for rel,reason in conflicts:
            print("CONFLICT",rel,reason)
        print(json.dumps({"mode":"apply" if a.apply else "preview","changes":len(changes),"conflicts":len(conflicts),"source":revision(source)}))
        if conflicts:
            return 2
        if a.apply:
            new_raw=(json.dumps(new,indent=2,sort_keys=True)+"\n").encode()
            if not changes and raw==new_raw:
                print("already current; no writes")
            else:
                with operation_lock(project):
                    print("applied; rollback id:",apply_plan(project,raw,new,changes))
        return 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        print("BLOCKED",e,file=sys.stderr)
        return 2


if __name__=="__main__":
    sys.exit(main())
