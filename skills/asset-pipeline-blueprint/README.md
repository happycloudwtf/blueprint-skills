# Asset Pipeline Blueprint

A platform-neutral method for tracking resource sources, transformations, integrity, licenses, packaging, caching, compatibility and actual client delivery.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill asset-pipeline-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, `LICENSE`, and optional `scripts/` together. No specific image tool, game engine, CDN or bundler is required.

## Use it

- “Audit this web app's images, fonts and localization bundles for missing paths, stale cache keys, license records and client loading evidence.”
- “Review a game asset build for model/texture references, bundle size, target compatibility, checksums and appearance on an isolated client.”
- “A plugin package builds but users see missing icons. Trace source-to-output paths, archive contents, cache/version policy and host runtime loading.”

Use [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) for rollout, [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) for build gates, [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) for measured load/memory budgets, and [Design Direction](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/design-direction-blueprint/SKILL.md) for visual choices.

## Optional deterministic helper

[`check_asset_manifest.py`](scripts/README.md) verifies a JSON manifest's local files, sizes and SHA-256 digests without modifying assets. It does not decode media, check licensing or verify remote delivery.

## Research and adaptations

- [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111) informed HTTP caching guidance.
- [Unity AssetBundle integrity documentation](https://docs.unity.com/en-us/engine/6000.0/manual/assets-and-media/assets-managing-runtime/assetbundles-section/asset-bundles-integrity) informed bundle-verification examples; the workflow stays engine-neutral.
- [Agent Skills specification](https://agentskills.io/specification) informed package structure.

## License

MIT. See [LICENSE](LICENSE).
