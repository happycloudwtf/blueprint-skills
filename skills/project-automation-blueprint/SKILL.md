---
name: project-automation-blueprint
description: Identifies recurring project maintenance tasks and designs, creates, tests, and documents reusable commands or scripts. Use when the same bounded action is repeated by people or agents, or when asking what to automate, when to create it, how to run it, or how to make it discoverable. Don't use for one-off execution, business workflows, CI/CD pipeline design, or runtime deployment decisions; hand those boundaries to their owning skills.
license: MIT
---

# Project Automation Blueprint

Replace avoidable repetition with small, understandable project commands. Treat a script as a maintained interface: it needs a clear purpose, safe inputs, an appropriate execution moment, failure behavior, an owner, and a discoverable usage note. Do not create automation merely because an action can be scripted.

## Procedures

**Step 1: Notice repetition and bound the task**

1. Activate this skill when the user asks to automate a task or when the same bounded project action recurs in the current work. Before creating anything, tell the user what will be automated, why it is worth doing, where the command will live, how to invoke it, and at what point it should be run. If the user's request authorizes project edits, proceed with a proportionate implementation; otherwise propose the contract and ask before editing. Do not silently expand a one-off request into an automation project.
2. Do not claim to watch the repository in the background: this skill is activated during project work, not a resident monitor. Inspect the current task, project entry point, and relevant command/configuration files when invoked. Mention a verified repetition as an automation candidate; treat future opportunities as a project convention only if the user asks to establish that convention.
3. Count or estimate frequency, time/coordination cost, variation between runs, impact of mistakes, and current failure/recovery. Ask only for decisions that change target, permissions, or behavior.
4. If a maintained script, package command, Make target, task runner, workflow, or documented procedure already solves the need, improve or expose that source rather than creating a duplicate.

**Step 2: Choose the smallest safe automation**

1. Automate stable, repeated steps; keep variable judgment, approvals, and incident decisions with the responsible person.
2. Prefer a named, single-purpose project command with clear arguments and a useful `--help`. Reuse the repository's language, task runner, dependencies, conventions, and supported platforms. Avoid a new framework or generic orchestration layer for a small task.
3. Specify the command contract before editing: purpose, operator, exact target, invocation moment, required inputs, prerequisites, permissions, expected output, side effects, failure behavior, and recovery/stop method. Keep untrusted input as data; validate it rather than interpolating it into shell code, URLs, or privileged workflow expressions.
4. Make safe behavior the default. Use a preview or dry-run for consequential changes where feasible; require an explicit, scoped apply/publish/deploy choice for writes or externally visible effects. Validate targets and arguments; fail closed on ambiguity. Never put credentials in source, arguments, logs, or documentation.
5. For repeated Git operations, keep repository discovery and per-repository status, outgoing history, remote/ref checks, and stop-on-error behavior explicit; never replace review with a blind `push --all`, `--mirror`, or force push. Hand actual commit/push/tag/release policy to [Git Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/git-operations-blueprint/SKILL.md).
6. For server releases, prefer a thin, documented entry point to the project's existing approved delivery path. Do not put production credentials or ad-hoc remote execution in a helper script. Hand pipeline/artifact gates to [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) and target exposure, health, and recovery to [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md). A script does not grant permission to deploy.
7. Use local hooks only for convenient fast feedback, not as the sole enforcement of a shared policy: hooks may not be installed or enabled for every clone. Keep required checks in the project's CI or server-side controls.

**Step 3: Implement and verify**

1. Inspect project instructions, status, existing tests, tooling versions, and script conventions. Preserve unrelated user changes and follow the requested read/write mode.
2. Put the command in the established location (for example `scripts/`, package scripts, or a task-runner file). Avoid editing agent instruction files just to make the command easy to find unless the project explicitly uses that index.
3. Add focused validation for input parsing, target selection, dry-run output, failure paths, and idempotency when applicable. If multiple invocations could change the same shared target, define serialization or concurrency behavior. Use harmless fixtures or a disposable target; do not test a publish/deploy against production merely to validate the wrapper.
4. Run the smallest relevant checks, invoke the help/usage path, and exercise a safe preview or fixture. Confirm the command fails clearly when prerequisites or target identity are missing. Report checks not run and why.

**Step 4: Document and make it discoverable**

1. Update the existing authoritative project operations guide, command catalog, or runbook. If none exists and documentation changes are authorized, create a concise `docs/automation.md` (or the repository's established equivalent) and link it from the nearest maintained project entry point, such as the README or docs index. Do not create duplicate catalogs.
2. For each command, record its purpose, when to use it, exact invocation and example, prerequisites, target/side effects, permission boundary, safe preview, expected result, failure/stop/recovery behavior, owner, and link to relevant canonical deployment or Git procedure. Use [the record template](assets/automation-record.template.md) as a checklist when useful; omit fields that truly do not apply.
3. Keep usage next to the command where local convention supports it, and add a short index link rather than copying the full runbook into `AGENTS.md` or another agent entry point.
4. In read-only or advice-only mode, do not edit files or systems. Return the proposed command, suggested path, documentation link location, and evidence for the repetition instead.

**Step 5: Review lifecycle and hand off**

1. Report what was automated, where it lives, who should use it and at what point, invocation and expected output, safeguards, verification performed, and remaining manual approvals.
2. Record maintenance owner and conditions for change/removal. Revisit the command if its underlying workflow, permission, target, or recovery path changes; do not let a stale wrapper silently become authoritative.
3. Keep context proportional: inspect only the relevant scripts and documentation. Load a companion skill only when its decision boundary is reached.

## Error Handling

- If the task is rare, highly variable, or cheaper to perform safely than to maintain, explain why no script is warranted and document a reusable procedure only if it adds value.
- If authorization, target identity, credentials source, recovery, or side effects are unclear, stop before implementation or execution of the consequential operation and ask for the missing decision.
- If a command can succeed partially across multiple repositories or targets, report each outcome and stop according to the agreed policy; never report overall success while a target is unresolved.
- If help, preview, fixtures, or documentation links do not match actual behavior, fix them before declaring the automation ready.


## Completion evidence

- Provide safe command contract, dry-run or scope guard, tested outputs and discovery path.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
