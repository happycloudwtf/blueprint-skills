"""Read-only inventory and pinned comparison of selected official Obsidian skills."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys

NAMES = ("obsidian-markdown", "obsidian-bases", "json-canvas", "obsidian-cli",
         "obsidian-headless", "defuddle", "knap")
ORIGINS = {"https://github.com/obsidianmd/obsidian-skills",
           "https://github.com/obsidianmd/obsidian-skills.git"}
PREFIX = "plugins/obsidian/skills/"
MAX_FILE = 8 * 1024 * 1024
MAX_TOTAL = 32 * 1024 * 1024
MAX_FILES = 400


class Blocked(Exception):
    """The check cannot be established from the supplied local scope."""


def git(root: Path, *args: str) -> bytes:
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0",
               GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
    # Ignore ambient repo/index redirection. Git commands below are local reads.
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES"):
        env.pop(key, None)
    try:
        result = subprocess.run(
            ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
             "-c", "protocol.allow=never", "-C", str(root), *args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=20,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Blocked("local Git unavailable or timed out") from exc
    if result.returncode:
        raise Blocked("local Git could not read requested repository data")
    return result.stdout


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def manifest_id(items: dict[str, str]) -> str:
    return digest(json.dumps(items, sort_keys=True, ensure_ascii=True,
                             separators=(",", ":")).encode("ascii"))


def reparse(path: Path) -> bool:
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0)
        & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    )


def safe_relative(name: str) -> bool:
    path = PurePosixPath(name)
    return (not path.is_absolute() and path.as_posix() == name
            and all(part not in ("", ".", "..")
                    and not re.search(r'[<>:"\\|?*\x00-\x1f]', part)
                    and not part.endswith((".", " "))
                    and part.upper().split(".")[0] not in
                    {"CON", "PRN", "AUX", "NUL",
                     *("COM" + str(i) for i in range(1, 10)),
                     *("LPT" + str(i) for i in range(1, 10))}
                    for part in path.parts))


def valid_entrypoint(data: bytes, name: str) -> bool:
    try:
        lines = data.decode("utf-8-sig").splitlines()
        end = lines.index("---", 1)
    except (UnicodeError, ValueError):
        return False
    if not lines or lines[0] != "---":
        return False
    entries = [line for line in lines[1:end] if re.match(r"^name\s*:", line)]
    descriptions = [line for line in lines[1:end] if re.match(r"^description\s*:", line)]
    return (len(entries) == 1 and entries[0].split(":", 1)[1].strip().strip("\"'") == name
            and len(descriptions) == 1 and bool(descriptions[0].split(":", 1)[1].strip())
            and bool("\n".join(lines[end + 1:]).strip()))


def read_installed(root: Path, name: str) -> tuple[dict[str, str] | None, bool]:
    package = root / name
    # lstat also catches a dangling junction/symlink.
    try:
        package.lstat()
    except FileNotFoundError:
        return None, False
    if reparse(package) or not package.is_dir():
        raise Blocked("package is not an ordinary directory")
    items: dict[str, str] = {}
    seen: set[str] = set()
    total = 0
    valid = False
    def visit(directory: Path) -> None:
        nonlocal total, valid
        for child in sorted(directory.iterdir()):
            rel = child.relative_to(package).as_posix()
            if not safe_relative(rel) or rel.casefold() in seen or reparse(child):
                raise Blocked("unsafe, linked, or case-colliding package entry")
            seen.add(rel.casefold())
            if child.is_dir():
                visit(child)
                continue
            if not child.is_file():
                raise Blocked("non-regular package entry")
            size = child.stat().st_size
            total += size
            if size > MAX_FILE or total > MAX_TOTAL or len(items) >= MAX_FILES:
                raise Blocked("package exceeds bounded inventory limits")
            with child.open("rb") as stream:
                data = stream.read(MAX_FILE + 1)
            if len(data) != size:
                raise Blocked("package changed during inventory")
            items[rel] = digest(data)
            if rel == "SKILL.md":
                valid = valid_entrypoint(data, name)
    visit(package)
    return items, valid


def verify_source(source: Path, revision: str) -> None:
    if not re.fullmatch(r"[0-9a-f]{40,64}", revision) or len(revision) not in (40, 64):
        raise Blocked("use a full lower-case Git commit ID")
    top = Path(os.fsdecode(git(source, "rev-parse", "--show-toplevel").strip())).resolve()
    if top != source:
        raise Blocked("source must be the checkout root")
    if git(source, "remote", "get-url", "origin").decode("utf-8").strip() not in ORIGINS:
        raise Blocked("source origin is not the documented official HTTPS URL")
    commit = git(source, "rev-parse", "--verify", revision + "^{commit}").decode("ascii").strip()
    if commit != revision:
        raise Blocked("requested revision is not the exact local commit")


def expected_manifest(source: Path, revision: str, name: str) -> dict[str, str]:
    prefix = PREFIX + name + "/"
    raw = git(source, "ls-tree", "-r", "-z", revision, "--", prefix)
    items: dict[str, str] = {}
    seen: set[str] = set()
    total = 0
    valid = False
    for row in raw.split(b"\0"):
        if not row:
            continue
        meta, full = row.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        path = full.decode("utf-8")
        if not path.startswith(prefix):
            raise Blocked("unexpected source tree path")
        rel = path[len(prefix):]
        if (mode not in ("100644", "100755") or kind != "blob"
                or not safe_relative(rel) or rel.casefold() in seen):
            raise Blocked("unsafe, linked, or case-colliding source entry")
        seen.add(rel.casefold())
        size = int(git(source, "cat-file", "-s", oid))
        total += size
        if size > MAX_FILE or total > MAX_TOTAL or len(items) >= MAX_FILES:
            raise Blocked("source package exceeds bounded inventory limits")
        data = git(source, "cat-file", "blob", oid)
        if len(data) != size:
            raise Blocked("source blob size changed")
        items[rel] = digest(data)
        if rel == "SKILL.md":
            valid = valid_entrypoint(data, name)
    if not valid:
        raise Blocked("selected skill absent or unrecognized in pinned source")
    return items


def report(args: argparse.Namespace) -> dict:
    root = Path(args.skills_root).expanduser().absolute()
    if root.exists() and (reparse(root) or not root.is_dir()):
        raise Blocked("skills root must be an ordinary directory")
    if bool(args.source) != bool(args.revision):
        raise Blocked("supply both --source and --revision for comparison")
    source = None
    if args.source:
        source = Path(args.source).expanduser().resolve(strict=True)
        verify_source(source, args.revision)
    results = []
    for name in dict.fromkeys(args.skill):
        row = {"skill": name}
        try:
            actual, valid = read_installed(root, name)
            expected = expected_manifest(source, args.revision, name) if source else None
            if expected is not None:
                row["expected_sha256"] = manifest_id(expected)
            if actual is None:
                row.update(status="BLOCKED", reason="selected companion not installed")
            else:
                row["installed_sha256"] = manifest_id(actual)
                row["file_count"] = len(actual)
                if not valid:
                    row.update(status="FAIL", reason="missing or invalid skill entrypoint")
                elif expected is not None and actual != expected:
                    row.update(status="FAIL", reason="package differs from pinned source",
                               missing_files=len(expected.keys() - actual.keys()),
                               extra_files=len(actual.keys() - expected.keys()),
                               modified_files=sum(actual[k] != expected[k]
                                                  for k in actual.keys() & expected.keys()))
                else:
                    row.update(status="PASS", reason=("exact pinned blob match" if expected is not None
                                                      else "entrypoint present; provenance unverified"))
        except (Blocked, OSError, UnicodeError, ValueError) as exc:
            row.update(status="BLOCKED", reason=str(exc) if isinstance(exc, Blocked)
                       else "package inventory could not be completed")
        results.append(row)
    states = {row["status"] for row in results}
    return {"status": "FAIL" if "FAIL" in states else "BLOCKED" if "BLOCKED" in states else "PASS",
            "source_revision": args.revision, "skills": results,
            "client_activation": "NOT_CHECKED", "origin_authentication": "NOT_CHECKED"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-root", required=True, help="one explicit installed skill directory")
    parser.add_argument("--skill", choices=NAMES, action="append", required=True)
    parser.add_argument("--source", help="existing local official checkout root; never fetched")
    parser.add_argument("--revision", help="full locally available reviewed commit ID")
    args = parser.parse_args()
    try:
        result = report(args)
    except (Blocked, OSError, UnicodeError, ValueError) as exc:
        result = {"status": "BLOCKED", "reason": str(exc) if isinstance(exc, Blocked)
                  else "specified local scope is unavailable"}
    print(json.dumps(result, ensure_ascii=True))
    return {"PASS": 0, "FAIL": 1, "BLOCKED": 2}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
