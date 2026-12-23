# Agent routing and collaboration

Choose one lead agent from the task's primary outcome. Add specialists only for independent evidence or clearly bounded work. A role name is not a requirement to start another agent.

## Route by task

| Task | Lead | Add only when needed |
| --- | --- | --- |
| Reconstruct an old system or resolve conflicting source material | `analyst` | `debugger` for one reproducible defect; `ux-researcher` for user behavior; `architect` for target design after AS-IS is known |
| Produce a project technical specification | `analyst` | `architect` for structural options; `ux-researcher` for user evidence; `technical-writer` for a persisted document pass |
| Integrate an existing Obsidian-backed project knowledge base | `technical-writer` | `analyst` for source/requirements, `architect` for maps; Obsidian Integration for optional companion routing; orchestrator owns installation consent and integration |
| Implement an agreed feature | `developer` | `architect` before unclear boundary changes; `qa-engineer` for independent acceptance coverage; `reviewer` after the diff is stable |
| Diagnose a bug or regression | `debugger` | `analyst` only if the execution path is broadly unknown; `developer` after cause is established; `qa-engineer` for regression verification |
| Review a completed change | `reviewer` | `security-auditor` or `qa-engineer` only for a distinct specialist check |
| Change data storage, migration, or fixture strategy | `database-engineer` | `architect` for system boundaries; `qa-engineer` for migration verification; `security-auditor` for data/tenant controls |
| Change deployment or operational recovery | `devops-engineer` | `security-auditor` for access controls; `qa-engineer` for release checks; `database-engineer` for schema recovery |
| Research interface needs or develop a visual concept | `ux-researcher` for evidence; `ui-designer` for visual direction | `technical-writer` for maintained guidance; `qa-engineer` or accessibility skill owner for verification |

## Collaboration examples

### Legacy admin panel to approved specification

1. `orchestrator` confirms scope and assigns `analyst` the documentation/source inventory (read-only).
2. In parallel only if independently useful, `ux-researcher` investigates user tasks and friction; it owns its research evidence, not system behavior claims.
3. `analyst` returns a cited AS-IS map and conflicts. `architect` then reviews target boundaries and options, not legacy facts.
4. `orchestrator` resolves open decisions with the user/owner and integrates a draft specification. `technical-writer` may edit the assigned specification files after approval of the location.
5. `reviewer` checks traceability and consistency without editing the draft. The orchestrator verifies all citations and reports unresolved questions.

### Reproduced production defect

1. `debugger` investigates a bounded reproduction and reports hypotheses/evidence without modifying source.
2. `developer` owns the fix after the root cause is supported. `qa-engineer` independently defines/checks a regression scenario if it does not overlap the implementation file set.
3. `reviewer` examines the final diff read-only. The orchestrator reconciles findings and runs the agreed checks.

### Database migration

`architect` settles boundaries when needed; `database-engineer` owns migration/schema and synthetic fixtures; `qa-engineer` owns migration scenarios; `security-auditor` reviews tenant/privacy controls. Parallelize only when file ownership and shared contract are explicit. No agent gets approval to run a live migration, restore, or destructive SQL from this routing guide.

## Integration contract

Every contributor returns: **result; files and source links; evidence; checks and observed results; risks; open questions**. Keep the report concise. The orchestrator must inspect integrated files/results, resolve overlaps and disagreements, run final checks, and provide the user a single outcome. Never treat a summary as proof that a change or check succeeded.

For read-only `reviewer` and `debugger`, the orchestrator supplies the exact diff and relevant connected files; for debugger, also supply logs and reproduction/test output. These roles cannot use shell, MCP, web, or other external tools to obtain missing material. They must request it from the orchestrator rather than ask for broader permissions or write access.
