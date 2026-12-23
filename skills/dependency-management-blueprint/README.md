# Dependency Management Blueprint

A stack-neutral method for inventorying dependency graphs and assessing version, API, ABI, plugin, extension, and mixed-service compatibility before an isolated upgrade.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill dependency-management-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, `LICENSE`, and optional `scripts/` together. The package manager and project lockfile remain project-owned.

## Use it

- “Review this web service's direct/transitive dependencies and plan a pinned framework update. Compare supported runtime versions, advisory evidence, isolated tests, and rollback state.”
- “Check a game server plugin set for required versus optional plugins, load order, host API/ABI support, cycles, and safe staging-server rollback.”
- “Assess a rolling service-client update where old and new instances overlap. Separate protocol compatibility from library version claims.”

Use [Codebase](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) for module architecture, [Configuration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md) for manager/environment files, [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for vulnerability decisions, [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) for remote contracts, and [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) for automated gates.

## Optional deterministic helper

[`check_dependency_graph.py`](scripts/README.md) checks declared graph references, dependency kinds, and cycles in a small JSON inventory. It is not a resolver, advisory scanner, or compatibility tester.

## Research and adaptations

- [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) informed conditional version-compatibility claims.
- [CycloneDX SBOM](https://cyclonedx.org/specification/overview/) informed direct/transitive component and relationship inventory.
- [Agent Skills specification](https://agentskills.io/specification) informed standalone package structure.

## License

MIT. See [LICENSE](LICENSE).
