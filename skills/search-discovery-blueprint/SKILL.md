---
name: search-discovery-blueprint
description: Navigate repository code and documentation to locate sources of truth and assess change impact. Use when asking where behavior is defined, which docs or contracts are authoritative, what generates an artifact, who owns a change, or what depends on a symbol, route, setting, schema, or public interface. This is authorized repository investigation, not product search or web SEO; use architecture guidance for decisions about new structural boundaries.
license: MIT
---

# Search Discovery Blueprint

Find evidence before proposing edits. The first matching file is a lead, not a source of truth. Work read-only unless the user asked for edits. Search only authorized repositories and do not send private identifiers or code to external search services.

For broad reconstruction of an existing or legacy system—module/dependency maps, end-to-end scenarios, historical behavior, and code/documentation discrepancies—use [Legacy Analysis Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/legacy-analysis-blueprint/SKILL.md) to assemble an AS-IS report. This skill remains the focused method for locating and tracing source evidence.

## 1. Bound the question

Use targeted search for a bounded lookup. Use an existing Graphify graph only if it helps navigate broad relationships, and verify graph findings against current sources. Build or refresh a graph only when it adds value and the user has authorized that work; do not create artifacts for a read-only lookup.

Restate the question in concrete terms: what behavior, contract, name, dependency, owner, or change is being investigated? Record the repository roots, revision or working-tree state, platform/configuration, and what would count as sufficient evidence. Read applicable project instructions, README entry points, project maps, manifests, and doc indexes to identify likely boundaries.

## 2. Search with several independent anchors

Start with the exact identifier, user-facing label, error text, route, event name, or setting. Search paths and contents separately, then broaden to aliases, former names, and related identifiers. Use symbol definitions and references where supported; verify that an index covers the checked revision and languages. A definition search alone cannot find callers. Record queries, scope, and exclusions so a teammate can replay key results.

Exclude vendor and build output initially for signal, not as proof they are irrelevant. For zero or ambiguous hits, check ignore rules, omitted packages, generated inputs or outputs, and names assembled at runtime. Inspect registries, configuration, and templates where references may not appear verbatim. If an index or dependency graph is unavailable, combine targeted text search with manifests and entry-point tracing; label gaps explicitly.

## 3. Identify the authority for each question

Trace the real entry point through registration, configuration, and implementation. Classify hits as declared contract, effective behavior, source input, generated output, tests, guidance, or historical context. Cite the file and section or symbol, plus line numbers when useful. A published schema may define what callers are promised while a deployed configuration controls what actually happens. A generated artifact may be what users receive, but trace it upstream to the generator and its inputs before choosing an edit location.

Cross-check important claims at another boundary: a call site, build rule, representative test, or linked normative document. If evidence disagrees, record both claims and their scope, identify the likely owner from maintained ownership records, and propose a resolution. Do not silently bless the newest document or assume a test establishes a public contract.

## 4. Trace proposed change impact

Starting from the controlling source, trace both upstream inputs and downstream consumers. Follow direct call sites, imports, registered handlers, generated artifacts, integrations, and build/package reverse dependencies; include transitive edges until the relevant change surface is covered. For each meaningful impact, show why the consumer depends on the changed behavior, not just that it mentions the same name. Bound dependency results to the inspected configuration and repositories.

Check non-code consumers too: example commands, fixtures and snapshots, migrations, deployment settings, public documentation, operational runbooks, and compatibility promises. Search old names or shapes after an authorized edit. Separate confirmed affected surfaces from likely effects and unknowns such as runtime dispatch, external consumers, or configurations you cannot inspect. Prefer a small change at the authoritative source over patching its copies.

## 5. Verify and hand off

Run the narrowest safe representative check when available. Do not present static inspection as runtime verification or no matches as proof that no dependency exists. Report the answer first, then evidence paths, dependency chains, conflicts, search bounds, checks and results, unverified impacts, and the next action. Use repository-relative citations and omit sensitive values.

Use [manual scenarios](references/manual-scenarios.md) for source-of-truth, change impact, generated output, and incomplete-search walkthroughs.


## Completion evidence

- Provide search scope, real entry point, exact references and impact/gaps.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
