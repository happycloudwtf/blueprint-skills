# Cost Optimization Blueprint

A portable method for measuring task and operating costs against useful completed outcomes, then comparing optimizations with explicit quality and operational guardrails.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill cost-optimization-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, and `LICENSE` together; the package has no runtime dependencies.

## Use it

- “Estimate cost per completed support task across model calls, retries, cache and human review. Show data gaps and define a budget decision without sending prompts externally.”
- “Compare two worker configurations using the same approved workload. Report cost, successful completion rate, latency and failure trade-offs.”

Use [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) for performance measurement and [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) for telemetry contracts. Cost comparisons require an owner-approved budget and comparable usage evidence.

The repository currently also contains a local deterministic token-cost estimator under `scripts/`. That helper is optional, not required to install or use the skill, and its presence may change as the package is maintained; review its own instructions and tests before running it. It uses user-supplied rates and does not establish invoice totals, quality, or savings.

## Research and adaptations

- [FinOps Framework](https://www.finops.org/framework/) informed accountable allocation and unit economics.
- [AWS Well-Architected Cost Optimization](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html) informed measurement and cost-aware trade-offs; recommendations are adapted to remain provider-neutral.
- [Agent Skills specification](https://agentskills.io/specification) informed package structure and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
