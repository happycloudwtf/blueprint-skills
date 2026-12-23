# Versioned local skill installation

The optional manager works from a reviewed local Blueprint Skills checkout; install the check dependencies documented in [QUALITY.md](QUALITY.md) first. It writes only the selected project's `.agents/skills/` and `.blueprint-skills/` when `--apply` is supplied. No remote downloads, global settings, agent adapters or project instructions are changed. Install agent adapters separately per [agent guide](../agents/README.md). Merge the [routing template](../templates/AGENTS.blueprint.md) into existing instructions manually.

## Preview and apply

From the collection root, replace PROJECT_PATH with an existing separate project directory:

    python -B tools/skill_sync.py --project "PROJECT_PATH" --skill documentation-blueprint
    python -B tools/skill_sync.py --project "PROJECT_PATH" --skill documentation-blueprint --apply

Audit existing matching installed skills without writing, including unmanaged copies:

    python -B tools/skill_sync.py --project "PROJECT_PATH" --audit

The audit lists local overrides, missing or different resource paths, and the recorded/source revisions. Repeat `--skill` to select more packages. Use `--all-installed` to preview updating only previously managed packages. This never requires all skills. The manifest is local to the target project and records the originating Git HEAD, dirty state, content digest and every managed resource's SHA-256. For reproducible releases use a clean reviewed checkout and pass `--expect-revision FULL_COMMIT_SHA`; a dirty working tree has exact content hashes but the commit alone cannot reproduce those bytes. Never represent a dirty tree as a released revision.

The preview shows creates, updates, deletes, unchanged/adopted files and conflicts. A previously unmanaged identical file may be adopted, but a divergent unmanaged file or a locally edited/missing tracked file blocks the entire apply. Local extra files are not managed or deleted. Resolve conflicts in a reviewed copy (or preserve the local custom package under a separate name) before retrying. Do not overwrite or reset user edits automatically.

## Rollback

A successful apply returns a unique rollback ID with the previous file bytes and manifest. Preview first, then apply:

    python -B tools/skill_sync.py --project "PROJECT_PATH" --rollback BACKUP_ID
    python -B tools/skill_sync.py --project "PROJECT_PATH" --rollback BACKUP_ID --apply

Rollback refuses changed post-update files or a different manifest. It restores only the managed file preimages and removes only files recorded as newly created. It preserves unrelated files. Backups and manifests are private local operational records; do not publish their contents unintentionally (exclude `.blueprint-skills/` using the project's existing privacy/ignore policy). Keep backups until the verified release is accepted.

This local manager is intentionally conservative: it does not merge conflicting prose automatically, fetch Git history, or modify a remote. The tool locks concurrent manager apply/rollback operations and detects conflicts in ordinary sequential use; do not edit the same selected package concurrently through another tool. If a crashed process leaves an operation.lock, confirm no manager is running before removing that lock. If a rollback or apply is blocked, inspect its exact reported path rather than deleting the manifest.
