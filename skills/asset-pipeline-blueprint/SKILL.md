---
name: asset-pipeline-blueprint
description: >-
  Inventories, transforms, validates, versions, packages, caches, and delivers application assets
  such as images, models, textures, audio, fonts, localization bundles, shaders, and static files.
  Use when resource build or delivery failures affect web clients, games, plugins, or distributed
  applications. Do not use to set visual direction, define UI behavior, or operate deployment
  infrastructure.
license: MIT
---

# Asset Pipeline Blueprint

Treat resources as versioned deliverable inputs with traceable transformations and runtime evidence. A build that succeeds does not prove the deployed client can fetch, decode, resolve, or display the resource.

## When to use and when not to use

- Use for asset/source inventories, format conversion, generated bundles, manifests, compression/optimization, naming/path conflicts, licensing/provenance, size budgets, cache invalidation, content delivery, and missing/stale/incompatible resources.
- Use [Design Direction](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/design-direction-blueprint/SKILL.md) for visual language and [UI Consistency](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md) for interface patterns. This skill transports approved assets; it does not approve their design.
- Use [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) for runtime rollout and [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) for pipeline execution/gates. This skill defines asset correctness and evidence.
- Use [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) for end-user latency/memory/frame-time budgets; hand resource size/format trade-offs to it when they affect workload performance.

## Inputs and boundaries

Collect resource source roots and ownership; intended runtime/platform/client versions; formats/codecs/resolutions; source-to-output transformation steps and tool versions; naming/path/case rules; dependency/reference manifests; license and attribution records; delivery origin/CDN/bundle behavior; cache keys, immutable versions and invalidation; size/load budgets; representative client devices/hosts; and missing-resource policy/fallbacks. Use synthetic or public samples; do not copy private project assets to external services without approval.

This skill owns asset inventory, build/package integrity, compatibility evidence and delivery verification. It does not invent license rights, make visual decisions, change a deployment target, or guarantee browser/engine decoding from a hash check. Keep source assets and derived outputs distinguishable.

## Workflow

1. **Inventory and ownership.** List source and generated assets, type, owner, license/provenance, intended uses/platforms, dimensions/duration/format, dependencies/references, and which outputs are shipped. Separate generated bundles from editable source.
2. **Define stable identity and paths.** Specify canonical path/name rules including case sensitivity, locale, namespace and collision behavior. Identify references from code/scenes/templates/manifests. Detect missing targets, duplicate/case-folded names, cycles in asset references where the format supports them, and obsolete unreferenced outputs; preserve intentionally dynamic assets.
3. **Review transformations.** Record tool and version, inputs, deterministic settings, color/audio/coordinate/metadata handling, compression, output location and reproducibility. Confirm source remains recoverable and generated files are not hand-edited as canonical content.
4. **Set quality and size budgets.** Define format/codec support, visual/audio fidelity, texture dimensions/mipmaps, font glyph coverage, bundle count, transfer size, memory and load-time limits by client class. Use representative assets and documented owner-approved tolerances; do not silently discard quality or accessibility metadata to hit a budget.
5. **Verify build outputs.** Rebuild in a clean isolated directory. Compare manifest paths, sizes and cryptographic hashes; detect missing, unexpected, duplicate or stale outputs. Where output is expected deterministic, compare repeat builds; if tool metadata makes bytes vary, compare normalized properties and explain the exception.
6. **Check provenance and licensing.** Trace shipped output to source and transformation. Confirm license/attribution/redistribution for every shipped asset with an authorized owner; flag unknown rights as BLOCKED. Do not infer permission from public download access.
7. **Verify delivery and caching.** Confirm route/origin/package inclusion, content type/range behavior where relevant, cache key/versioning, immutable URL or invalidation policy, and fallback behavior. Check that an updated asset cannot be shadowed by a stale client/CDN cache or incompatible old bundle. Do not purge production caches without authorization.
8. **Test on a real target or isolated equivalent.** Fetch/load representative resources using supported web clients, plugin hosts, game clients or servers. Verify successful decode/reference resolution, expected appearance/sound/behavior, missing-resource fallback, locale variants, and cold/warm cache paths. Record client/host version, artifact ID, network/cache condition and actual evidence; hashes alone are insufficient.
9. **Report release readiness.** List inventory/build manifest revision, source and generated deltas, license status, size/quality results, compatibility matrix, delivery/runtime checks, owners, and unresolved items. Hand rollout to Deployment/CI/CD owners.

## Expected result

Provide an owned asset inventory and dependency/reference map, transformation toolchain, reproducible output manifest, integrity/size/quality results, rights evidence, supported-client compatibility, cache/delivery policy, runtime load/display evidence, and blocked decisions.

## Limitations

Hash, size and path checks cannot establish visual quality, correct color space, font readability, codec support, license scope, or successful delivery through a live CDN. Generic format parsers do not replace target-client testing. Report client coverage and untested device/runtime combinations explicitly.

## Sources and handoffs

- [RFC 9111 HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111) informs web cache freshness and validation; adapt cache policy for non-HTTP game/plugin delivery rather than requiring HTTP.
- [Unity AssetBundle integrity documentation](https://docs.unity.com/en-us/engine/6000.0/manual/assets-and-media/assets-managing-runtime/assetbundles-section/asset-bundles-integrity) is an example of downloaded-bundle verification, not a required engine.
- [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) owns rollout/traffic; [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) owns job execution and gates.
- [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) owns workload budgets; [Design Direction](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/design-direction-blueprint/SKILL.md) and [UI Consistency](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md) own design decisions.
- Optional [asset manifest check](scripts/README.md) verifies file presence, byte size and SHA-256 for a local manifest; it does not parse media or validate a remote CDN.

## Completion evidence

- **PASS** when all required manifest paths resolve with expected integrity/size, rights and target compatibility are owner-evidenced, and representative supported clients load/decode/render the built output with cache/fallback behavior checked.
- **FAIL** when a required resource is missing/corrupt/incompatible, a path collision changes resolution, a license gate fails, a budget exceeds its approved limit, or a supported client fails to load it.
- **BLOCKED** when source/rights owner, target client, manifest, delivery route, expected quality/budget or runtime access is unavailable; specify what is needed.
- **N/A** for a format, delivery mechanism or target not used by this project, with reason. A valid hash or successful build is not runtime asset PASS.
