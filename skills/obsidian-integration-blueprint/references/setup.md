# Optional official companion setup

Use only the official [repository](https://github.com/obsidianmd/obsidian-skills). Its current documented hand-install source is `plugins/obsidian/skills/`; inspect the requested revision rather than assuming this layout will never change. The repository is MIT-licensed; preserve upstream files and notices. Do not vendor these packages into Blueprint.

## Discover first

Ask the active client's skill discovery mechanism for only the required companion names. If not exposed, inspect only the explicitly authorized project skill root(s) or use the client's documented plugin manager; multiple roots can shadow one another. The optional helper checks a single directory, not actual client activation. Identify whether the user already has an official plugin installation before requesting a second copy.

- For ChatGPT/Codex, the official Obsidian plugin is available through the plugin directory; use the supported client install interface if that is the user's choice. Do not start a separate client session or change global settings by default.
- For OpenCode and other Agent Skills clients, the upstream README describes Skills CLI installation and manual copying. Prefer a project-scoped, pinned manual installation when reproducibility is needed; do not run a moving-latest installer silently.

## Plan, acquire and verify

1. Report the exact companion names, target project skill root, existing copies, official source, and proposed revision. If the user has not authorized acquisition/installation, request approval before a download or copy. No installation is required merely to create plain Markdown.
2. Once authorized to acquire public source, use a separate disposable checkout from the exact URL `https://github.com/obsidianmd/obsidian-skills.git` (never upload project files). Resolve a reviewed full commit ID (not just a branch or tag); inspect the selected package files and upstream license at that revision. One way to obtain a pinned checkout is `git -c core.autocrlf=false clone --no-checkout https://github.com/obsidianmd/obsidian-skills.git <temporary-directory>`, then `git -C <temporary-directory> -c core.autocrlf=false checkout --detach <reviewed-full-commit>`. Use an existing verified checkout instead if available. Do not execute upstream scripts during acquisition/review.
3. Present missing or changed packages and the exact local destination before applying. After explicit authorization for that target/revision, copy only the chosen complete official skill directories (SKILL.md plus their resources) into the intended client-supported root, preserving names and notices. Validate paths and reject links that escape either root, reject unexpected executable hooks and preserve any existing local packages. Never overwrite an existing changed or unmanaged copy automatically; for an official plugin-managed installation use its supported update mechanism instead.
4. Verify the copied package with the [local comparison helper](../scripts/README.md) using the reviewed commit and local checkout. If byte-level comparison is blocked by client-managed line conversion, explain and verify through the client/package manager; do not claim exact equality. Read the actual companion instructions in the active client (a new session may be required). No CLI binaries or paid services are installed by this process.
5. Record the approved source URL, exact commit, selected names, installation root, and verified package content digests in the project's existing skill lock/installation record. If no such record exists, use a separate project-local `obsidian-skills.lock.json` in the project's existing local metadata area, with the user's authorization; do not modify the Blueprint collection's lock or imply a client interprets that record. Never include machine credentials or vault contents in the lock.

## Updates

A requested update check is read-only against the installed package until an independently reviewed candidate is available. Query the official source only with authorization; compare candidate revision and file changes, identify previous pin and user modifications, preview exact effects. Do not overwrite or migrate notes, change a client's global settings, or upgrade a live plugin without consent. Back up or preserve user modifications and use the owning client's update workflow; recheck byte integrity/activation and record the new pin. No scheduled updater, implicit fetch or fallback to unrelated repositories.

## Privacy and fallback

A missing companion does not block unrelated Blueprint tasks. If a vault is not registered, do not register it silently; work with authorized local files if adequate. Obsidian Headless can involve a remote account and sync/publish: ask explicitly before those actions, even if the package is already installed. No private vault data belongs in external web retrieval requests or public fixtures.
