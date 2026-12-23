# Git change inventory and staged secret indicators

Run with Python 3.11+ and Git on PATH:

```powershell
python skills/git-operations-blueprint/scripts/check_changes.py --root .
```

Select the exact repository root. Optional limits: `--max-blob-bytes`, `--max-total-bytes`, `--max-files`.

JSON contains staged and unstaged inventories, untracked paths, skipped coverage and probable key/token findings (path, line, pattern category only). The script reads indexed blobs, not current worktree versions. It does not stage, commit, push or make network requests. External diff and text conversion are disabled.

PASS (0): supported checks completed with no observed indicators. FAIL (1): at least one potential credential shape, requiring review. BLOCKED (2): invalid input or incomplete scan; FAIL takes priority over incomplete coverage. Also reports selected potentially sensitive filenames (.env excluding common templates, private key names/extensions) and generated cache/dependency paths in staged changes; review false positives. Trusted repositories only: local repository configuration and filters may affect unstaged inspection; this is not an OS sandbox. Does not verify token validity, scan history or unstaged file contents, or replace a dedicated secret scanner. Binary, symlink, submodule and oversized blobs are skipped. No credential values are emitted from file contents.
