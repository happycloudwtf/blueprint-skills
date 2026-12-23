---
name: dependency-management-blueprint
description: >-
  Maps and governs direct and transitive dependencies, component compatibility, loading order,
  upgrades, vulnerability status, and rollback across applications, plugins, extensions, and
  distributed services. Use when adding, upgrading, removing, pinning, or diagnosing dependencies
  or supported component combinations. Do not use to redesign module boundaries or configure a
  specific package manager; hand those decisions to the owning architecture and configuration
  skills.
license: MIT
---

# Dependency Management Blueprint

Make the dependency graph and compatibility claims explicit before changing versions. A successful install or build does not prove that a plugin can load, an ABI is compatible, or mixed service versions can communicate.

## When to use and when not to use

- Use when introducing/updating/removing a library, runtime, service, plugin, extension, game-server mod, SDK, or toolchain; auditing direct/transitive exposure; defining supported version combinations; or diagnosing load/order/cycle failures.
- Do not use to choose module ownership or reverse dependency direction; use [Codebase](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md).
- Do not use to configure environment settings or a package-manager-specific file; hand configuration details to [Configuration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md).
- Do not replace vulnerability triage or trust-boundary review; hand security severity and mitigation decisions to [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md).
- Do not define a remote service's caller contract; use [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md). Use [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) for pipeline gates and artifact promotion.

## Inputs and boundaries

Collect package/component manifests and lockfiles; direct/transitive inventory and provenance; supported runtime/platform/host versions; consumer plugin or extension API and ABI promises; required/optional relationships; load/initialization order; mixed-version service protocol expectations; version constraints and release notes; vulnerability/advisory sources and assessment date; current known-good revision; isolated test environment; rollback artifact and owner. Do not upload private lockfiles or source inventories to an external service without approval.

This skill owns the dependency inventory, compatibility evidence, and change/recovery decision. It does not choose project architecture, invent semantic-version guarantees, implement a package manager, or assert that “latest” is safe. Treat API, ABI, data format, protocol, runtime and platform compatibility as separate claims. Dependencies shown in an SBOM or manifest are evidence of declared contents, not proof of safe behavior.

## Workflow

1. **Scope the change.** Name the consumer(s), supported environments, requested outcome, allowed downtime/overlap, owner, and whether this is review-only or an authorized change. Record current artifact/lock revision as rollback baseline.
2. **Inventory the graph.** Reuse the project's package-manager, platform, plugin-host, or SBOM output. Identify direct and transitive nodes, versions, source/registry, license/advisory state, and which runtime components actually load them. Distinguish declared, resolved, bundled and dynamically discovered dependencies.
3. **Record relationships and order.** For each edge, mark required or optional, version/range, reason, load/start order, and failure behavior if absent. Detect unresolved references and cycles. Explain intentional deferred-registration cycles and how readiness is established; never silently break a cycle by changing order without evidence.
4. **Build a compatibility matrix.** Rows are consumer/runtime/host versions; columns are provider library/API/ABI, plugin/extension, wire/data protocol, and platform/build combinations. Mark supported, tested, unsupported, or unknown with exact evidence/version. Include old/new overlap when rolling upgrades or independently deployed services coexist. Do not infer ABI or plugin compatibility from matching major numbers unless the publisher guarantees it.
5. **Assess risk and pinning.** Confirm lock/reproducibility policy, integrity/provenance, release notes, deprecation and vulnerability data with source/date. Separate a known exploitable path from a merely reported CVE; route mitigation and disclosure decisions to Security. Choose the narrowest supported version range and record why pins or ranges are appropriate.
6. **Test the candidate in isolation.** Use a disposable environment and representative synthetic inputs. Install/build from the reviewed lock; run existing unit/integration/host-loader checks; exercise optional absence, required absence, startup order, extension discovery, mixed-version communication, and critical paths. Record environment, exact artifacts and results. Do not mutate a live server or production environment.
7. **Define recovery before adoption.** Keep the previous resolved lock/artifact and configuration. Specify the rollback trigger, owner, compatible state/data expectations, and how to restore if the new component wrote a format that old versions cannot read. A package downgrade alone is not a recovery plan.
8. **Decide and hand off.** Report adopt, reject, defer, or blocked; exact changed dependency and evidence; security follow-up; pipeline checks; and links to authoritative manifests. Require separate authorization for publishing, rollout, or production changes.

## Expected result

Return a dated inventory and dependency graph, required/optional and load-order table, compatibility matrix with evidence status, vulnerability/deprecation assessment and source dates, proposed resolved versions, isolated test evidence, known-good rollback point, owner/decision, and unresolved unknowns.

## Limitations

Version metadata and advisory feeds can be incomplete or delayed. A generic graph check cannot establish API/ABI or runtime compatibility, prove a plugin host's discovery order, or validate an upgrade's data writes. Report missing vendor guarantees and runtime tests as BLOCKED or unverified; do not replace them with a successful compile.

## Sources and handoffs

- [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) informs version claims only when a dependency declares a public API and follows the scheme; it does not cover every ABI, plugin, data or runtime contract.
- [CycloneDX SBOM standard](https://cyclonedx.org/specification/overview/) informs component inventory and dependency relationships; an SBOM is an inventory, not a compatibility certificate.
- [Codebase](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) owns architectural dependency direction; [Configuration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md) owns environment/config file semantics.
- [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) owns vulnerability impact and security response; [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) owns remote interface behavior; [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) owns pipeline execution and promotion gates.
- Optional [dependency graph check](scripts/README.md) detects malformed inventory references and cycles in a synthetic or exported graph. It does not resolve versions or assess compatibility.

## Completion evidence

- **PASS** when the scoped graph and required/optional edges are traceable to current manifests, the relevant compatibility cells have dated evidence, the isolated candidate checks pass, and a known-good recovery point is identified.
- **FAIL** when the change introduces an unsupported combination, unresolved required dependency, unsafe load cycle, failed security gate, or regression in a supported consumer.
- **BLOCKED** when manifests, vendor compatibility guarantees, isolated host, advisory evidence, owner approval or rollback path are missing; name the exact prerequisite.
- **N/A** for a dependency type or compatibility surface outside scope, with reason. A successful resolver/build alone is not compatibility PASS.
