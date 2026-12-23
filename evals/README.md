# Behavioral evaluations

The [case inventory](cases/) covers all first-party skills with four scenarios each. A case specifies the expected selection, outcome, and domain evidence. These are evaluation tasks, not instructions to automatically run live services. Use only disposable synthetic projects.

List cases:

    python -B tools/blueprint_eval.py list

Prepare exactly one new disposable project outside the collection:

    python -B tools/blueprint_eval.py prepare documentation-blueprint/positive "TEMP_PROJECT"

The tool installs local copies of the skills and the routing template into that synthetic project, and writes task.md and fixture data. It does not start a client or a model. Open **that project**, not your real project, in a client you choose. Read task.md, run the task with a model only after authorizing the cost, and save the result as report.json as requested by the task. Limit runs to a deliberate number of cases; configure the provider's actual hard spending/token controls if available, prefer one-case runs, and stop on budget or time exhaustion. The Blueprint tools never enforce provider billing limits or issue model requests.

Check objective criteria offline:

    python -B tools/blueprint_eval.py check documentation-blueprint/positive "TEMP_PROJECT"

The check verifies reported routing, outcome, evidence paths, and the documentation fixture's exact stale-copy and historical record assertions. It deliberately returns human review REQUIRED. Independently examine the actual client tool trace to verify chosen skill files were read; inspect the real diff and outputs against the case's expected behavior and original fixture. Note provider/model, version, runtime, budget, outcome and limitations in the test report. Failure/blocked cases must not produce invented successes or unauthorized changes. Negative cases must not unnecessarily activate the target skill. A report that merely lists expected names is not a verified behavioral pass.

For regression fixtures, a FAIL is a correct initial diagnosis, not permission to mark a change complete. Confirm the repair in a separately authorized follow-up run. No model evaluations execute automatically in CI.
