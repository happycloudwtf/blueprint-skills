# Collection quality and release checks

This page owns collection-maintenance checks; the individual skill files remain independently usable. [AGENTS.md](../AGENTS.md) is the repository entry point.

## Activation and completion

Install the [minimal project routing template](../templates/AGENTS.blueprint.md) only into an authorized project. Merge rather than overwrite existing instructions. Record the chosen skill and exact installed source in the current task; read the actual SKILL.md before doing its work. A link is not an invocation. Choose relevant companions at their decision boundaries, then re-evaluate after scope changes, handoffs or recovery. Missing skills are visible blockers, not permission to pretend to have used them. For routine tasks, avoid unnecessary skills and plans.

Every skill has its own completion evidence. Use the smallest relevant evidence, with explicit PASS (observed success), FAIL (observed violation), BLOCKED (missing prerequisite or execution), or N/A (not applicable, explained). A test that was merely planned, a static file check, a speculative finding, and a live result are different things. Do not equate any of them.

## Run locally

Requires Python 3.11+ and PyYAML. From the collection root:

    python -m pip install -r requirements-checks.txt
    python -B tools/blueprint_validate.py
    python -B -m unittest discover -s tests -v
    python -B -m unittest discover -s agents/tests -v
    git diff --check
    git diff --cached --check

CI runs the same offline Python checks on Windows and Linux with read-only repository permissions. No model calls, credentials, live service checks, or installation into existing projects are part of CI. The validator checks package structure, unique metadata keys, Agent Skills name/description constraints, catalog membership/count, repository-local Markdown links and common heading anchors, adapter identity and installed role paths, duplicate instruction lines, first-party role references, and the scenario inventory. It flags common private-file names and private-key markers; it is **not** a comprehensive secret scanner or Markdown parser. Cross-skill links are advisory, so cycles in those links are allowed. No mandatory cross-package dependency mechanism is supported. Provider permissions and actual client loading still require client-version-specific verification.

## Behavioral evaluations

See [evaluation guide](../evals/README.md). Each skill has four cases: positive selection, unrelated task, blocked prerequisite, and regression. The evaluator checks the selected skill and status reported by the model, evidence paths, and an objective documentation fixture. It does not certify that the agent read or complied with the skill: inspect actual client trace, diff, and domain result. Do not report a behavioral PASS until the independent reviewer verifies the expected result. The ordinary offline unit tests test the validators, not the model.

## Documentation ownership

The authoritative project facts live in their owner record (requirements, contracts, module facts, decision, status, evidence). A generated or derived reader view must identify its source; only approved concise context or independent historical evidence may repeat a fact. The documentation scenario explicitly includes a stale paraphrase, a duplicate, a canonical document, and a historical record: the historical record is not a stale current claim.

## Related guides

- [Skill catalog](../BLUEPRINTS.md)
- [Agent configurations and their separate install paths](../agents/README.md)
- [Local versioned skill manager](INSTALLATION.md)
- [Agent Skills specification](https://agentskills.io/specification)
- [Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [OpenCode skills](https://opencode.ai/docs/skills/)

## Optional skill scripts

See the [standalone helper catalog](SCRIPTS.md) for individual package tools, boundaries, and script regression tests. The collection validator is separate from target-project checks.
