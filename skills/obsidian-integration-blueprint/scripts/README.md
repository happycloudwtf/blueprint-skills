# check_obsidian_skills.py

Read-only Python 3.11+ helper; no imports from the collection. Inspect one explicitly chosen skills directory and only the selected companion packages. Git is needed only for a pinned local source comparison.

## Examples

```bash
python -B check_obsidian_skills.py --skills-root /project/.agents/skills --skill obsidian-markdown --skill json-canvas
python -B check_obsidian_skills.py --skills-root /project/.agents/skills --skill obsidian-markdown --source /temporary/obsidian-skills --revision FULL_REVIEWED_COMMIT_ID
```

Replace paths and revision with real authorized inputs. Allowed names: obsidian-markdown, obsidian-bases, json-canvas, obsidian-cli, obsidian-headless, defuddle, knap. Repeat `--skill` to select more than one. The second form reads the immutable Git blob tree at the supplied full local commit under the official source layout, validates the configured HTTPS origin, and compares SHA-256 per relative file; it does not fetch or trust a moving branch. It does not authenticate that a local Git object came from the official remote.

Output is JSON with per-skill status, content-manifest SHA-256, optional expected digest and mismatch counts (no file contents). Exit 0 PASS (entrypoint exists, or exact pinned match), 1 FAIL (invalid entrypoint/mismatch), 2 BLOCKED (missing package, missing source, invalid scope, unsupported linked/case-conflicting files or unavailable check). Missing package is setup work, not permission to install. If both FAIL and BLOCKED appear, overall FAIL takes precedence.

The helper reads only regular package files; it rejects linked or case-colliding entries and bounds file count and bytes. It checks a narrow frontmatter shape, not full Agent Skills schema, security, executable behavior or actual client discovery. A client/plugin may transform bytes, or have a different supported location; compare appropriately and report uncertainty rather than overwriting. Follow [companion setup](../references/setup.md) for user-authorized acquisition, copying and update review; this helper does not perform those actions.
