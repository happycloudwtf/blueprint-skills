# Project Automation Blueprint

An independent [Agent Skill](https://agentskills.io/specification) for finding repetitive project operations and turning worthwhile ones into small, safe, tested, discoverable commands. It helps both human developers and coding agents reuse a command instead of re-deriving the same procedure each session.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill project-automation-blueprint
```

Or install the local skill folder using the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#add):

```bash
npx skills add ./project-automation-blueprint
```

## Scope

Use this skill to decide whether repetition is worth removing, design and verify a project command, and link its usage from maintained documentation. It does not run a background watcher and does not replace the skill or project policy that owns Git publication, CI/CD, or runtime deployment. Scripts that publish or change a live target still need explicit authorization and the established safeguards.

## Sources and adaptations

| Reference | What informed this skill |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Independent skill packaging, concise activation metadata, and progressive disclosure. |
| [Agent Skills: Using scripts](https://agentskills.io/skill-creation/using-scripts) | Use bundled scripts for deterministic, repeatable helper logic while keeping them small, documented, and runnable with their stated dependencies. |
| [Google SRE: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/) | Evaluate whether work is repetitive, manual, automatable, and worth a lasting investment instead of automating every possible action. |
| [GitHub Actions: Secure use](https://docs.github.com/en/actions/reference/security/secure-use) | Least privilege, protected secret use, and treating untrusted inputs carefully when a project command delegates to automation. |
| [GitHub Actions: Script injections](https://docs.github.com/en/actions/concepts/security/script-injections) | Keep untrusted values out of dynamically constructed commands; validate data at the command boundary. |
| [GitHub Actions: Control deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/control-deployments) | Keep deployment environments, approval gates, and concurrency policy in the established delivery system rather than hiding them in an ad-hoc script. |
| [GitHub Actions: Concurrency](https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency) | Treat overlapping runs against a shared resource as an explicit safety and serialization concern. |
| [GitHub Actions: Manually run a workflow](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) | Make existing, approved delivery commands discoverable as explicit user-triggered entry points when appropriate. |
| [Git hooks](https://git-scm.com/docs/githooks) and [Pro Git: Hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks) | Hooks are useful local entry points, but local hooks are not guaranteed to be enabled or distributed to every clone. |
| [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | Document installation from a repository or local skill directory. |

## Companion skills

- [Git Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/git-operations-blueprint/SKILL.md) owns Git commit, push, tag, release, and credential safeguards.
- [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) owns automated checks, build artifacts, and promotion gates.
- [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) owns runtime exposure, health evidence, and recovery.
- [Documentation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) owns authoritative docs and discoverable project navigation.

Links are navigation, not automatic loading or dependencies. Read only the companion needed for the actual boundary.

## Manual scenarios

See [references/manual-scenarios.md](references/manual-scenarios.md). These prompts check the decision boundary; they are not claims that a project has passed.

## License

MIT. See [LICENSE](LICENSE).
