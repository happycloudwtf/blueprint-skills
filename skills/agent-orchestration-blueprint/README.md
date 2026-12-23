# Agent Orchestration Blueprint

A platform- and model-neutral skill for deciding when to delegate, dividing bounded work, managing dependencies and ownership, limiting duplicated context, integrating results, and verifying the combined outcome.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill agent-orchestration-blueprint
```

## Related skills

Use Feature for outcome/slice planning, Project Roadmap for durable prioritization, Testing & Quality for test strategy, and Project Automation when recurring orchestration merits a reusable command. This skill works with any agent interface or no delegation tool at all.

## Research and adaptations

- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax): informed explicit dependency graphs, parallel jobs, and bounded matrix work as general scheduling concepts.
- [Agent Skills specification](https://agentskills.io/specification): informed the package format and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
