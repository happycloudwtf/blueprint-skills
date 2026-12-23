---
name: skill-validation-blueprint
description: >-
  Guides design, audit, and testing of portable Agent Skills and their instruction-following
  behavior. Use when authoring or reviewing skill activation, method completeness, portability,
  completion evidence, negative selection, blocked prerequisites, or behavioral regressions.
  Do not use as a substitute for a collection's existing structural validator, test runner, or
  evaluation implementation; use those tools and this skill to define and assess their evidence.
license: MIT
---

# Skill Validation Blueprint

Assess whether a skill is discoverable, usable, bounded, portable, and verifiable. Keep static validity, observed model behavior, and human judgment as separate evidence classes. Reuse the repository's validator, tests, and evaluation harness; do not recreate their implementation.

## When to use and when not to use

- Use when creating or materially revising a skill, auditing activation or handoff boundaries, adding evaluation cases, or investigating a skill-selection or instruction-following regression.
- Do not use for ordinary feature test strategy; use [Testing & Quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md).
- Do not use just to run existing collection checks. Follow the repository's quality guide and report their actual outputs.
- Do not treat passing metadata, links, or static validators as proof that a model followed the instructions.

## Inputs and boundaries

Collect the skill package and its adjacent catalog/routing entries; the collection's authoring and quality instructions; existing validator, test, eval and CI commands; intended user tasks; directly related skills; supported installation/client constraints; and any failure reports or prior behavioral traces. Record unavailable client/model versions and whether model runs are authorized.

This skill owns the assessment method, coverage rationale, and evidence interpretation. It does not own the implementation of a validator, scenario runner, CI workflow, or unrelated skill method. Do not send private project content to an external model or run paid/model-based evaluations without explicit authorization.

## Workflow

1. **Define the claim.** State which skill behavior is under review: activation, non-activation, method execution, portability, output, completion evidence, or regression. Identify the user/task, expected handoff and failure cost.
2. **Map the package and neighbors.** Read its metadata and method, README/license/resources, collection routes, direct companion skills and relevant client constraints. Find overlap, missing boundaries, stale routes, implicit dependencies and assumptions that only hold in one host.
3. **Check static quality with existing tools.** Run documented metadata/package/link/catalog/anchor checks and relevant unit tests. Inspect each finding; repair the source or clearly report a false positive. Do not weaken a shared check merely to accept one package. Static success proves syntax/structure only.
4. **Build a behavior matrix.** Define positive selection, negative selection for a nearby unrelated task, blocked prerequisite/authorization, and regression cases. Each case must state task input, expected skill choice, status, domain result, evidence paths, and a synthetic fixture with an independent oracle. Choose an oracle observable without trusting the model's self-assessment.
5. **Review method completeness.** Check inputs, ordered actions, boundaries, failure handling, outputs, verification and completion evidence. Include relevant edge cases and a minimal safe route. Verify companion links say when to hand off and do not make installation or activation a hidden prerequisite.
6. **Run evaluations only when authorized.** Prepare one disposable synthetic project using the existing harness. Do not start a model automatically. If a human-authorized run occurs, record client/model/version, loaded skill trace, prompt/task, outputs, actual changes, oracle result, cost/runtime if available, and limitations. Independently compare evidence with the oracle.
7. **Triage and report.** Separate observed defect, unverified risk and proposal. Fix the smallest supported issue, add a case that fails before the fix, and rerun relevant existing checks. Report static, automated, human-reviewed and model-observed evidence separately.

## Expected result

Provide the claim and scope, package/companion boundary findings, exact checks and outputs, behavior-matrix cases and oracle, changed paths, evidence classes, unresolved risks, and next owner/action. For each case, show expected versus observed selection, status, domain artifact, and independent oracle result. Never label unrun model behavior PASS.

## Limitations

Static validation cannot establish client discovery, instruction adherence, semantic correctness, or transfer across models. A single model run is not general reliability evidence. Human review and domain-specific oracles remain necessary; report missing client traces or unavailable runs as BLOCKED or N/A with the reason.

## Sources and handoffs

- [Agent Skills specification](https://agentskills.io/specification) informs package metadata, naming and progressive disclosure; it does not certify behavior.
- [Testing & Quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) owns software risk-to-test strategy; use this skill when the subject being assessed is the Agent Skill itself.
- [CI/CD](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ci-cd-blueprint/SKILL.md) owns automated pipeline execution and gates; hand off changes to when/how checks run.
- Use the repository's [quality guide](https://github.com/happycloudwtf/blueprint-skills/blob/main/docs/QUALITY.md) and [behavioral evaluation guide](https://github.com/happycloudwtf/blueprint-skills/blob/main/evals/README.md) for existing commands and harness semantics. Neither is a runtime dependency of this package.

## Completion evidence

- **PASS** only when the exact existing static checks/tests ran successfully, the case matrix has an independent oracle, and any claimed behavioral result has a reviewed client trace and artifact matching that oracle.
- **FAIL** when observed output violates selection, boundaries, method, portability, or oracle expectations; preserve the failing case and evidence.
- **BLOCKED** when required client, authorization, fixture, owner decision, or evidence is unavailable; name the missing prerequisite and safe next action.
- **N/A** for checks that do not apply, with a reason. Keep unrun model evaluations separate; a passing validator is not behavioral PASS.
