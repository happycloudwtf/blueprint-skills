---
name: documentation-blueprint
description: Create, restructure, review, and maintain technical documentation and its navigation. Use for README files, guides, API and architecture docs, runbooks, examples, changelogs, ADRs, project maps, agent navigation, or stale and hard-to-find documentation. During implementation, update affected authoritative claims proportionately; an ordinary code change with no documentation impact does not need a documentation project. Verify links, examples, and claims against evidence.
---

# Documentation Blueprint

Make documentation useful at the moment a reader needs it. Documentation is a maintained product interface: it should help a specific reader complete a task, understand a system, look up a fact, or make a decision. Do not create prose merely to increase coverage. Prefer a small accurate document over a large aspirational one.

## Scope and boundaries

Use this blueprint for project documentation, user and developer guides, API/reference material, architecture descriptions, ADRs, runbooks, examples, onboarding, changelogs, and documentation information architecture. It complements [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/codebase-blueprint) for repository placement, [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/feature-blueprint) for behavior, [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/ui-consistency-blueprint) for UI guidance, and [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/api-contract-blueprint) for caller-visible guarantees. When a large documentation corpus must become a reconciled requirements baseline, use [Project Specification Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/project-specification-blueprint) to synthesize evidence and open decisions; this skill remains responsible for source navigation and documentation integrity.

For a broad, evidence-backed reconstruction of an existing system's actual behavior and dependencies, use [Legacy Analysis Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/legacy-analysis-blueprint/SKILL.md). Documentation Blueprint owns source discovery, document authority, and navigation; Legacy Analysis owns the synthesized AS-IS system map.

Do not turn every implementation detail into prose. Do not use generated API output as a substitute for task guidance, or an ADR as a changelog. Do not claim a command works until it has been run in a representative environment. Do not impose every architecture section on a small project.

## Workflow

### 1. Find the reader and job

Before writing, inspect the repository, existing docs, manifests, source of truth, recent changes, generated-doc configuration, and link/navigation structure. Identify:

- reader, prerequisite knowledge, and moment of need;
- job to be completed or question to be answered;
- authoritative source and likely change owner;
- scope, supported versions, platform, and security sensitivity;
- evidence available and what must be tested.

State the document's job in one sentence. If no reader or job can be named, do not add the document yet; improve discoverability or ask for context.

### 2. Choose the lightest useful form

Use the four Diátaxis modes as a navigation aid, not a rigid taxonomy ([Diátaxis](https://diataxis.fr/)):

- **Tutorial:** a safe, guided learning experience with a known outcome;
- **How-to:** a focused path for a reader who needs to accomplish a task;
- **Reference:** precise, complete facts, options, contracts, and constraints;
- **Explanation:** context, rationale, trade-offs, and conceptual models.

A document may link to another mode, but do not mix goals so heavily that a reader cannot tell what to do. Put short orientation and next steps near the top. Use headings, examples, tables, diagrams, and warnings only when they improve retrieval or understanding.

### Organize documentation as a connected system

Keep project documentation in a dedicated documentation directory rather than scattering guides, architecture notes, ADRs, runbooks, and references at the repository root. Reuse an existing documentation directory; otherwise default to `docs/`, or use `.docs/` when the project chooses a hidden directory. Group documents by subject and reader task without imposing a fixed hierarchy or creating empty folders. For a monorepo, use an appropriate shared or package-local documentation directory and connect it to the relevant index.

Keep required or conventional discovery files such as the root `README.md`, `LICENSE`, `CONTRIBUTING.md`, `CHANGELOG.md`, agent instruction files, and tool-mandated files where the host or tool expects them. Make the root README a concise entry point that links to the documentation index, not a duplicate of the full documentation. A documented project convention or an explicit user instruction can require other locations; do not break tool discovery to enforce a folder rule. Treat private notes and local agent context according to their audience and existing privacy policy; do not publish them merely to connect documentation.

#### Source-of-truth map for documentation sets

For an established project with several indexes, registries, module pages, plans, evidence files and decision records, add or maintain a concise **documentation structure map** linked from the main docs index and agent instructions. The map assigns one canonical home to each information type and says what adjacent pages should link to rather than repeat. Typical boundaries include: confirmed decisions, domain/module descriptions, status/roadmap, scenario coverage, evidence, operational verification and navigation. Keep the map about document responsibilities, not a second copy of project facts. Do not add it when the existing index already defines these boundaries clearly.

Before creating a new maintained page, map its intended reader job and information type to the existing index and canonical homes. Reuse an existing page if it already owns the claim; if a new page is needed, identify its distinct responsibility and inbound link. Before changing a material claim, search the affected documentation for its old wording, identifiers, values, and paraphrased equivalents. Before editing, classify each repeated passage by reader job and information type. Same keywords do not prove duplication: a module description, status, test instruction and evidence can describe the same feature for different purposes. Retain distinct operational or evidentiary detail; replace only repeated claims and rationales with a short contextual link. After editing, search both the canonical wording and the source pages for stale copies, then check links, anchors, entry-point reachability and status consistency. For module-based documentation, the module card owns its boundaries and local findings; shared registers own only their stated cross-module view, and the roadmap owns current sequence and dependencies.

#### Decision provenance and confirmation

Do not infer approval from a proposal, prototype, roadmap note, or a link that points back to the claim being documented. For each decision, capture its status, decision-maker or confirming role, date, and the primary confirmation record (for example, a meeting record or explicit user instruction captured in an approved project record). A decision register is the current lookup, not proof of its own provenance. If the source cannot be established, label the item as unverified/open and ask for confirmation before presenting it as settled. Keep preferences, observed practice, technical facts, proposals, and approved decisions distinct.

#### A bounded duplicate-removal pass

Before a substantive edit, record the candidate fact, its canonical home, the reader job of each apparent copy, and the inbound links or checks that depend on them. Keep evidence in the evidence record, interpretation in its domain or module page, executable steps in the relevant procedure/checklist, and current state in the owning status register. Replace redundant rationale or historical narration with a short link; do not remove task-specific outcomes, safety constraints, or traceability. After the edit, search for both the old wording and paraphrases of the same proposition across the affected documentation set. Treat an unresolved current contradiction as FAIL or BLOCKED, not completion; document legitimate historical or reader-specific exceptions and preserve their provenance. Review remaining overlaps as either a real duplicate or a distinct reader task, and record the reason when a copy must remain. Avoid turning an active roadmap into a running changelog; keep durable verification history in evidence and leave the roadmap with current state, dependencies, and next actions.

Maintain a documentation index or equivalent existing navigation that links to each maintained document, directly or through a relevant section index. Link related documents where a reader needs the relationship: guides to their reference and prerequisites, architecture to relevant decisions, operations to runbooks, and task records to their evidence. Use descriptive link text and avoid a meaningless all-to-all mesh. Every maintained document should be reachable from an appropriate entry point and provide a sensible route to its parent/index and relevant next steps. Keep one authoritative home per fact and link to it instead of copying it.

When reorganizing an existing project, first inventory inbound links, anchors, generated navigation, deployment paths, tool-specific locations, and external consumers. Move only within the authorized scope; preserve required discovery locations, update inbound and relative links and indexes, and use redirects or compatibility stubs where supported and needed. Check for broken links, orphan pages, stale references, and navigation cycles that prevent a reader finding the intended task. Do not silently break published URLs or discard user content.

### 3. Document systems at useful levels

For architecture, start with context and scope, then describe only the containers, components, dependencies, interfaces, data flows, constraints, and deployment concerns needed by the audience. The [C4 model](https://c4model.com/diagrams) says the system context and container views are sufficient for many teams; do not draw all four levels by default. Use [arc42](https://docs.arc42.org/home/) as a checklist of possible concerns, not a form to fill.

Record important, expensive, risky, or contentious choices as ADRs. Adapt the [MADR](https://adr.github.io/madr/) / [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) idea: capture context, decision, alternatives, consequences, and status so a future reader can revisit the reasoning. Keep the ADR focused on why and trade-offs; keep step-by-step operation elsewhere.

For code and APIs, explain the contract at the boundary: inputs, outputs, errors, authentication, compatibility, examples, limits, and failure behavior. Link generated reference to hand-written task guidance. For runbooks, include detection, preconditions, safe commands, expected output, rollback/escalation, and verification.

### 4. Write for maintenance

Prefer concrete language, active voice, stable headings, meaningful link text, and examples that reflect real commands and data. Mark version, audience, ownership, status, and last verification when staleness would be costly. Use a single source of truth; link rather than duplicate. Separate generated content from curated explanation and make generation reproducible.

Adapt the [Context Engineering Kit Docs workflow](https://github.com/NeoLabHQ/context-engineering-kit/tree/master/plugins/docs): audit existing material, prioritize gaps that block a real task, update the smallest useful set, then verify. During planning, identify affected documentation. Update the nearest authoritative docs as decisions are confirmed and each implementation slice changes behavior, contracts, commands, or operations. Include those updates in the same change and check them before calling the slice done; if blocked, record the exact missing update and why. Do not edit docs for changes that invalidate no claims. Search for old names, commands, screenshots, URLs, and claims. Remove or correct contradictions instead of adding another page. Avoid dates and version claims that cannot be maintained.

### 5. Make context recoverable

For a project that uses coding agents, use its existing tracked instruction entry points. Add a short routing section with **when to consult → exact skill name and link to `SKILL.md` → exact project document path or section**. Prefer checkout-relative links for tracked files and links to a reviewed revision for external skills when reproducibility matters. Link only relevant skills and documents; links are navigation, not installation or automatic loading. Preserve existing instructions and do not install anything as a side effect.

Use `AGENTS.md` for clients that discover it (such as Codex and OpenCode). For Claude Code, respect the installed version and existing configuration; if `CLAUDE.md` is used, it can import the shared root instructions with `@AGENTS.md` when supported. For other clients, use their documented instruction file. Do not copy the full rule set into multiple files or create adapters for unused tools.

When a project uses multiple instruction files, keep one shared routing table and add only the client-specific pointer. For example:

```markdown
## Project navigation for agents

| Need | Read this | Use this skill |
| --- | --- | --- |
| Repository layout | [Project map](docs/project.md#structure) | [`codebase-blueprint/SKILL.md`](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) |
| Feature status and next action | [Export task record](docs/features/export.md#status-and-next-action) | [`feature-blueprint/SKILL.md`](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) |
| Public API behavior | `docs/api/exports.md` | [`api-contract-blueprint/SKILL.md`](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) |
| Security rules | `docs/security/authorization.md` | [`security-blueprint/SKILL.md`](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) |
```

The project document paths above are illustrative. Replace them with real, resolvable links. In a real repository, `CLAUDE.md` may contain `@AGENTS.md` rather than a duplicated table. OpenCode already discovers `AGENTS.md`; use its documented `instructions` setting only for additional files not already discovered. Verify client-specific discovery before relying on it.

Persist confirmed decisions and rationale in the existing authoritative documents (e.g. architecture map, ADR, contract, runbook). At meaningful checkpoints and before a planned handoff or compaction, update the existing task record with scope, constraints, completed work, exact evidence paths or check results, unresolved questions, and the next step. Keep transient notes out of the instruction file. Do not store secrets, private chat transcripts, or speculative facts as decisions. For a small completed change, the updated docs and diff may suffice.

At session start or after compaction, re-read the applicable instructions, the current task record, and the linked sources relevant to the next step. Check them against the current diff and implementation before acting. Resolve missing or stale links; never assume a chat summary is the source of truth.

Use [Context Memory](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/context-memory-blueprint/SKILL.md) to identify what should be captured as it is learned. For data infrastructure, route operators from the project entry point to the [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) runbook (environment, purpose, access and restore), then to the schema or [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) key contract as applicable. Link project records, not just skill instructions. Keep restricted endpoints, topology and access details out of public docs; link an approved restricted record if the pointer itself is safe.

Keep context and token use proportional: select one primary skill, load a companion only when its decision or evidence is needed, and read the relevant record section instead of every linked skill or document. Links are navigation, not a request to recursively load the collection. Update one authoritative record and link it; do not copy the same facts into several docs.

When a recurring project operation gets a reusable command, follow [Project Automation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-automation-blueprint/SKILL.md) for its usage contract and link it from the existing operations guide or command index. Keep the maintained doc as the discoverable entry point; do not copy the full procedure into agent instructions.

### 6. Validate observable usefulness

Validation has two parts:

1. **Technical truth:** run commands and examples in a clean or representative environment; validate links, anchors, code formatting, schemas, diagrams, generated output, and version-specific behavior.
2. **Reader success:** have a fresh reader or agent follow the path from the entry point and complete the stated task; check that prerequisites, expected output, recovery, and next steps are present.

Use repository checks where available (Markdown lint, link checker, docs build, API contract tests, doctests, example tests). Treat a green linter as necessary hygiene, not proof that the docs solve the reader's problem. Record the test command, environment/version, and observed result for claims that matter. Label checks you could not run and why; never present a static review as a successful walkthrough. Test risky runbook steps only against a sandbox or disposable fixture; use a tabletop review when execution is not safe.

## Review questions

- Is the intended reader and job obvious within the first few lines?
- Can a reader find this from the project entry point and navigate onward?
- Does each instruction have prerequisites, an expected result, and recovery when relevant?
- Are examples copyable, safe, minimal, and tested?
- Is terminology, naming, version scope, and source of truth consistent?
- Does the document distinguish fact, recommendation, assumption, and decision?
- Does the amount of detail fit the risk and change frequency?
- Does the architecture explanation show relationships and rationale, not just boxes or folder lists?
- What will break when the code changes, and who will notice?

## Outputs

For a new document, provide the chosen mode, reader/job, location, links from existing entry points, and validation evidence. For a documentation review, report stale, missing, misleading, inaccessible, or undiscoverable content with location, reader impact, severity, and a concrete check. For an ADR, include status and consequences, and link affected implementation/docs. Keep templates optional: use the repository's convention when one exists and omit sections that have no useful content.

## Manual scenario checks

Adapt these to the change:

- **Resume without chat:** stop after a partially verified slice. From the agent instruction entry point and the task record alone, locate the exact skill, current contract, decision rationale, unrun check, and next action. Verify the docs for the completed slice are already current.
- **Fresh-reader path:** start at the README or docs index in a clean checkout and follow the stated task; note every missing prerequisite, ambiguity, dead link, and unexpected result.
- **Documentation layout and navigation:** in a disposable project with root-level guides and a required root README, consolidate eligible guides into `docs/`; keep required entry points in place. Follow links from README through the index to every maintained document and between related tasks, and check relative links, anchors, and old inbound references. Repeat with an established `.docs/` directory and confirm it is reused rather than creating a parallel tree.
- **Copy/paste example:** run each changed command with the documented versions and sample inputs; compare actual output and failure behavior with the text.
- **Change trace:** change a public option, route, name, or behavior; search for old references and verify the relevant guide, reference, changelog, and ADR are either updated or intentionally unchanged.
- **Architecture orientation:** ask a new contributor to explain system context, major containers, key dependencies, and one important decision using only the docs; fill only the gaps that block understanding.
- **Operational recovery:** simulate the documented failure or alert at a safe scope; verify detection, diagnosis, rollback/escalation, and post-checks are actionable.


For explicitly Obsidian-backed notes or views, hand off format-specific checks and optional companion setup to [Obsidian Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/obsidian-integration-blueprint/SKILL.md); keep Documentation as the owner of canonical sources and duplicate review.

## Completion evidence

- Provide canonical home, changed claims, stale-copy review, link checks and reader evidence.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.


## Optional deterministic helper

When making or reviewing substantial documentation changes, run the scoped link, anchor, reachability and duplicate-candidate checks before and after the edit if Python is available. Review candidate overlaps against the canonical source map; do not delete material on a similarity score alone. See [`check_docs.py` input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
