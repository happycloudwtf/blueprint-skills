# Local asset manifest check

Standard-library-only, read-only check for local packaged files. Input:

```json
{
  "assets": [
    {"path": "images/logo.bin", "size_bytes": 4, "sha256": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"}
  ]
}
```

Run from the asset package root:

```bash
python -B scripts/check_asset_manifest.py scripts/asset-manifest.json --root .
```

The manifest path is relative to the current working directory; `--root` is the resource package root. Exit 0 / `PASS` requires unique case-insensitive relative paths, exact-case filesystem entries, regular files contained under the package root, exact byte sizes and SHA-256 values. Exit 1 / `FAIL` reports invalid or mismatched entries; exit 2 / `BLOCKED` reports unreadable/invalid JSON input. The tool does not inspect media contents, verify rights, or fetch remote files.
