# Feature Blueprint

An agent-agnostic [Agent Skills](https://agentskills.io/) skill for taking a feature from initial request to verified behavior and a safe release plan. It works for libraries, CLIs, services, apps, and pipelines without assuming a particular stack or delivery process.

## Install

Install from the collection with the Skills CLI:

```bash
npx skills add happycloudwtf/blueprint-skills --skill feature-blueprint
```

Copy [SKILL.md](SKILL.md) into a `feature-blueprint` folder in your agent's supported skills directory. For example, a project that loads skills from `.agents/skills/` would use `.agents/skills/feature-blueprint/SKILL.md`. Check your agent's documentation for the correct location and activation behavior.

The skill is plain Markdown with YAML frontmatter. It requires no scripts, packages, services, or companion skills.

## Use it

- **Discovery and planning:** “Use Feature Blueprint to scope CSV export for project owners. Inspect the existing report flow and propose the first testable slice. Don't edit code.”
- **Implementation and verification:** “Implement the first CSV export slice. Preserve report access rules and show which acceptance checks passed.”
- **Release review:** “Review this export change for rollout readiness. What tells us to stop, and what happens to exports already delivered if we disable it?”

For example, the first export slice might serve only the current filtered report to project owners. It can be verified end to end: an owner receives a CSV containing only authorized matching rows; a non-owner receives no file. Scheduling and bulk export stay out of scope. If the feature is rolled out behind a flag, disabling it stops new exports but cannot recall files already downloaded. That distinction belongs in the recovery plan.

## How it fits with the other blueprints

Feature Blueprint tracks the outcome, scope, delivery sequence, acceptance evidence, and rollback across surfaces. When present, specialist blueprints govern their own concerns: codebase and product structure, API and data contracts, events and integrations, UI and workflows, configuration, security, observability, and documentation. See [the coordination table in SKILL.md](SKILL.md#2-map-impact-and-coordinate-specialists) for the handoff for each surface. The skill also works on its own.

See the [Blueprint Skills catalog](https://github.com/happycloudwtf/blueprint-skills/blob/main/BLUEPRINTS.md) to choose which specialists to install.

## Design references

- [GitHub Spec Kit](https://github.com/github/spec-kit) separates specification, planning, and implementation. This skill adapts that separation into a lightweight workflow without mandating commands, templates, or persistent artifacts.
- [Context Engineering Kit: Spec-Driven Development](https://neolab.gitbook.io/cek/plugins/sdd) informs the impact analysis and acceptance checks. This skill favors the smallest verifiable slice and uses the repository's existing checks.

## License

[MIT](LICENSE)
