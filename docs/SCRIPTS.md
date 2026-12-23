# Standalone skill helpers

Each helper is optional and lives under its owning skill's scripts directory. The scope and accepted input formats are documented in the package-local scripts README. No shared repository imports or model calls are required. These helpers are deterministic aids, not substitutes for the skill's reasoning, source review or authorization.

| Skill / script | Purpose |
| --- | --- |
| [documentation/check_docs.py](../skills/documentation-blueprint/scripts/README.md) | Check local Markdown links and headings, find orphan pages and candidate duplicate passages; review meaning separately. |
| [agent-orchestration/check_ownership.py](../skills/agent-orchestration-blueprint/scripts/README.md) | Validate independent task ownership and dependency ordering before parallel work. |
| [synthetic-data/validate_fixtures.py](../skills/synthetic-data-blueprint/scripts/README.md) | Validate explicit synthetic fixture constraints and cross-table relationships. |
| [git-operations/check_changes.py](../skills/git-operations-blueprint/scripts/README.md) | Inspect staged and worktree changes and common secret indicators without printing secret contents. |
| [api-contract/check_compatibility.py](../skills/api-contract-blueprint/scripts/README.md) | Compare supplied OpenAPI JSON contracts and flag known compatibility risks. |
| [project-roadmap/check_roadmap.py](../skills/project-roadmap-blueprint/scripts/README.md) | Check task identities, dependencies, cycles, and completion evidence. |
| [configuration/check_config.py](../skills/configuration-blueprint/scripts/README.md) | Validate declared configuration schema across explicit environment fixtures without exposing values. |
| [localization/check_translations.py](../skills/localization-blueprint/scripts/README.md) | Compare translation keys and supported placeholder signatures. |
| [project-specification/check_traceability.py](../skills/project-specification-blueprint/scripts/README.md) | Check explicit requirement IDs, sources, approval and acceptance/evidence mappings. |
| [cost-optimization/calculate_cost.py](../skills/cost-optimization-blueprint/scripts/README.md) | Calculate user-priced estimates per completed task, including failures and cached input. |
| [obsidian-integration/check_obsidian_skills.py](../skills/obsidian-integration-blueprint/scripts/README.md) | Check selected local companion packages and compare against an explicit pinned source commit; no install or activation. |
| [dependency-management/check_dependency_graph.py](../skills/dependency-management-blueprint/scripts/README.md) | Validate explicit dependency identities, missing edges and cycles; runtime compatibility remains separate. |
| [asset-pipeline/check_asset_manifest.py](../skills/asset-pipeline-blueprint/scripts/README.md) | Check declared local resource paths, sizes and SHA-256; not client delivery or rights. |

## Operational contract

- Inspect the helper instructions before running it. Supply the intended project path or input fixture explicitly; use only authorized data. No helper automatically fetches remote inputs, installs dependencies, edits project files, changes permissions, or uses paid APIs.
- The helpers use Python 3.11+ standard library. Run with python -B to avoid Python bytecode artifacts. Each installed package includes its own helper and usage guide and does not require the collection root.
- A deterministic result can establish only the stated check. Candidate duplicates, unsupported contract constructs, heuristic indicators and human-provided claims still need independent review. Do not equate any helper's PASS with complete skill validation.
- Never route confidential files or real private data to external tools. Configuration and Git reports are designed to report indicators without printing secret values; do not rely on filename patterns as a comprehensive security boundary.
- Run the existing [collection quality checks](QUALITY.md) after changes; the offline unittest suite includes script regressions. Use synthetic fixtures for testing. Keep scripted checks optional for clients without a supported command environment, and mark this limitation.

Use each package's local scripts README for exact CLI flags, JSON shape, exit status, and limitations; the catalog intentionally does not repeat those interfaces.
