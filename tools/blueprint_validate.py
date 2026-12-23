"""Offline checks for the Blueprint collection; never invokes a model."""
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


class UniqueLoader(yaml.SafeLoader):
    pass


def _unique(loader, node, deep=False):
    pairs = loader.construct_pairs(node, deep=deep)
    out = {}
    for key, value in pairs:
        if key in out:
            raise yaml.YAMLError(f"duplicate YAML key: {key}")
        out[key] = value
    return out


UniqueLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique
)


def frontmatter(path: Path):
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError("missing YAML frontmatter")
    data = yaml.load(match[1], Loader=UniqueLoader)
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a mapping")
    return data, match[2]


def markdown_lines(text):
    fence = None
    for n, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^\s*(" + chr(96) + r"{3,}|~{3,})", line)
        if m:
            marker = m[1]
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield n, line


def anchors(path):
    counts = Counter()
    found = set()
    for _, line in markdown_lines(path.read_text(encoding="utf-8-sig")):
        found.update(re.findall(r'<(?:a|span)\s+(?:id|name)=["\']([^"\']+)', line))
        m = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if m:
            title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m[1])
            slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
            suffix = counts[slug]
            counts[slug] += 1
            found.add(slug + (f"-{suffix}" if suffix else ""))
    return found


def relative_target(root, file, link):
    u = urlsplit(link)
    if u.scheme in ("https", "http"):
        m = re.fullmatch(r"/happycloudwtf/blueprint-skills/(?:blob|tree)/main/(.+)", u.path)
        if u.netloc.lower() != "github.com" or not m:
            return None, None
        target = root / unquote(m[1])
    elif u.scheme or u.netloc:
        return None, None
    else:
        target = file.parent / unquote(u.path) if u.path else file
    return target.resolve(), unquote(u.fragment)


def validate(root: Path):
    root = root.resolve()
    errors = []
    stats = Counter()
    def bad(path, message, line=None):
        label = path.relative_to(root).as_posix()
        errors.append(f"{label}{':' + str(line) if line else ''}: {message}")

    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return ["skills/: missing collection"], dict(stats)
    skills = {f.name for f in skills_dir.iterdir() if f.is_dir()}
    if not skills:
        errors.append("skills/: no packages")
    for name in sorted(skills):
        package = skills_dir / name
        stats["skills"] += 1
        for required in ("SKILL.md", "README.md", "LICENSE"):
            if not (package / required).is_file():
                bad(package, f"missing {required}")
        try:
            path = package / "SKILL.md"
            d, body = frontmatter(path)
            if d.get("name") != name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
                bad(path, "invalid or mismatched name")
            desc = d.get("description")
            if not isinstance(desc, str) or not 1 <= len(desc.strip()) <= 1024:
                bad(path, "description must be 1–1024 characters")
            if "compatibility" in d and (not isinstance(d["compatibility"], str) or not 1 <= len(d["compatibility"].strip()) <= 500):
                bad(path, "compatibility must be 1–500 characters")
            if "metadata" in d and (not isinstance(d["metadata"], dict) or not all(isinstance(k, str) and isinstance(v, str) for k,v in d["metadata"].items())):
                bad(path, "metadata must map strings to strings")
            if not body.strip():
                bad(path, "empty skill body")
            if "## Completion evidence" not in body:
                bad(path, "missing skill-specific completion evidence")
            else:
                completion=body.split("## Completion evidence",1)[1]
                if not all(status in completion for status in ("PASS","FAIL","BLOCKED","N/A")):
                    bad(path, "completion evidence must distinguish check statuses")
            if any(k in d for k in ("requires", "dependencies", "required-skills")) or "blueprint.requires" in (d.get("metadata") or {}):
                bad(path, "mandatory cross-package dependency declarations are unsupported; use advisory links")
            scripts=package/"scripts"
            if scripts.is_dir():
                helpers=sorted(x for x in scripts.glob("*.py") if x.is_file())
                if helpers:
                    guide=scripts/"README.md"
                    if not guide.is_file():
                        bad(scripts, "missing local helper guide")
                        guide_text=""
                    else:
                        guide_text=guide.read_text(encoding="utf-8-sig")
                    if "scripts/README.md" not in body:
                        bad(path, "missing link to local helper guide")
                    for helper in helpers:
                        stats["script_helpers"] += 1
                        if helper.name not in guide_text:
                            bad(guide, f"undocumented helper {helper.name}")
                        try:
                            ast.parse(helper.read_text(encoding="utf-8-sig"), filename=helper.name)
                        except (SyntaxError, UnicodeError) as exc:
                            bad(helper, "invalid Python script", getattr(exc,"lineno",None))
        except (OSError, ValueError, yaml.YAMLError) as exc:
            bad(package, str(exc))

    for name in ("README.md", "BLUEPRINTS.md", "GUIDE.md"):
        path = root / name
        if not path.is_file():
            bad(path, "missing catalog/guide")
            continue
        s = path.read_text(encoding="utf-8-sig")
        refs = set(re.findall(r"\]\(skills/([a-z0-9-]+)(?=/|\))", s))
        for ref in sorted(refs - skills):
            bad(path, f"unknown referenced skill {ref}")
        if name != "GUIDE.md":
            rows = re.findall(r"^\|\s*\[[^\]]+\]\(skills/([a-z0-9-]+)(?:/[^)]*)?\)", s, re.M)
            for pkg,n in Counter(rows).items():
                if n>1:
                    bad(path,f"duplicate catalog row {pkg}")
            for pkg in sorted(skills - refs):
                bad(path, f"missing catalog entry for {pkg}")
            count = re.search(r"\b(?:collection (?:contains|of)) (\d+) independent", s)
            if not count or int(count[1]) != len(skills):
                bad(path, f"catalog count must be {len(skills)}")

    roles = root / "agents/roles"
    if (root / "agents").is_dir():
        names = {p.stem for p in roles.glob("*.md")}
        for kind, ext in (("opencode","md"), ("codex","toml")):
            configs = {p.stem: p for p in (root / "agents" / kind).glob(f"*.{ext}")}
            for name in sorted(names ^ set(configs)):
                bad(root / "agents" / kind, f"role/adapter mismatch: {name}")
            for name, f in configs.items():
                stats["adapters"] += 1
                try:
                    d, body = frontmatter(f) if kind == "opencode" else (tomllib.loads(f.read_text(encoding="utf-8")), "")
                    body = body if kind == "opencode" else d.get("developer_instructions", "")
                    if d.get("name") != name or not isinstance(d.get("description"), str) or not d["description"].strip():
                        bad(f, "invalid adapter identity")
                    if not isinstance(body, str) or f".agents/roles/{name}.md" not in body:
                        bad(f, "missing installed portable role path")
                    repeats = [s for s,n in Counter(x.strip() for x in body.splitlines() if x.strip()).items() if n > 1]
                    if repeats:
                        bad(f, f"repeated instruction lines ({len(repeats)})")
                except (OSError, ValueError, yaml.YAMLError) as exc:
                    bad(f, str(exc))
        for f in roles.glob("*.md"):
            line = next((s for s in f.read_text(encoding="utf-8-sig").splitlines() if "Recommended Blueprint Skills:" in s), "")
            for name in set(re.findall(r"\b[a-z0-9-]+-blueprint\b", line)) - skills:
                bad(f, f"unknown first-party skill {name}")

    anchor_cache = {}
    ignored = {".git", ".venv", "venv", "__pycache__", "node_modules", ".blueprint-skills"}
    for f in sorted(root.rglob("*")):
        if any(part in ignored for part in f.relative_to(root).parts):
            continue
        if f.is_symlink():
            bad(f, "symlink requires manual safety review; use ordinary package files")
            continue
        if not f.is_file():
            continue
        if f.name in (".env", "id_rsa", "id_ed25519") or f.name.startswith(".env.") and not f.name.endswith(".example"):
            bad(f, "potential private material by filename")
        if f.suffix.lower() not in (".md", ".toml", ".yaml", ".yml", ".json", ".py", ".txt"):
            continue
        try:
            content = f.read_text(encoding="utf-8-sig")
        except UnicodeError:
            bad(f, "text file is not UTF-8")
            continue
        # Narrow secret indicators, not a substitute for a dedicated secret scanner.
        if re.search(r"-----BEGIN (?:OPENSSH |RSA |EC |DSA |ENCRYPTED )?PRIVATE KEY-----", content):
            bad(f, "private-key marker detected")
        if f.suffix.lower() != ".md":
            continue
        stats["markdown"] += 1
        for n, line in markdown_lines(content):
            for m in re.finditer(r"\]\(([^)\s]+)\)", line):
                target, fragment = relative_target(root, f, m[1])
                if target is None:
                    continue
                stats["links"] += 1
                if not target.is_relative_to(root):
                    bad(f, "link escapes collection", n)
                elif not target.exists():
                    bad(f, f"missing link: {m[1]}", n)
                elif f.is_relative_to(skills_dir) and not urlsplit(m[1]).scheme and not target.is_relative_to(skills_dir / f.relative_to(skills_dir).parts[0]):
                    bad(f, f"package-relative link escapes standalone skill: {m[1]}", n)
                elif fragment and target.is_file() and target.suffix.lower() == ".md" and not re.fullmatch(r"L\d+(?:-L\d+)?", fragment):
                    if target not in anchor_cache:
                        anchor_cache[target] = anchors(target)
                    stats["anchors"] += 1
                    if fragment not in anchor_cache[target]:
                        bad(f, f"unknown Markdown anchor: {m[1]}", n)
    scenario_file = root / "evals/cases"
    try:
        cases = [row for part in sorted(scenario_file.glob("*.json")) for row in json.loads(part.read_text(encoding="utf-8"))]
        fixtures = json.loads((root / "evals/fixtures.json").read_text(encoding="utf-8"))
        if set(fixtures) != {name.removesuffix("-blueprint") for name in skills}:
            bad(scenario_file, "fixture inventory must match skills")
        if not all(isinstance(item, list) and len(item) == 2 and all(isinstance(s, str) and s.strip() for s in item) for item in fixtures.values()):
            bad(scenario_file, "missing synthetic input or independent oracle")
        ids = [row["skill"] for row in cases]
        if len(set(ids)) != len(ids) or set(ids) != skills:
            bad(scenario_file, "case inventory must match skills exactly")
        for row in cases:
            if set(row["cases"]) != {"positive", "negative", "blocked", "regression"}:
                bad(scenario_file, f"{row['skill']}: missing scenario type")
            for case in row["cases"].values():
                stats["scenarios"] += 1
                if not all(isinstance(case.get(k), str) and case[k].strip() for k in ("prompt", "expected")):
                    bad(scenario_file, f"{row['skill']}: incomplete scenario")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        bad(scenario_file, f"invalid case inventory: {exc}")
    return errors, dict(stats)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors, stats = validate(args.root)
    for problem in errors:
        print("FAIL", problem)
    print(json.dumps({"status": "FAIL" if errors else "PASS", "errors": len(errors), **stats}, ensure_ascii=False))
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
