---
name: synthetic-data-blueprint
description: Creates realistic, reproducible synthetic data from database schemas, API contracts, and business rules for demos, prototypes, tests, and isolated environments. Use when representative linked records, edge cases, invalid states, or seeded datasets are needed. Do not use real personal data, production secrets, live production writes, or assume schema validity alone guarantees business realism.
license: MIT
---

# Synthetic Data Blueprint

Create useful synthetic records that satisfy the intended schema and business behavior while remaining clearly non-real. Preserve referential integrity, repeatability, scenario diversity, and safe environment boundaries. Never copy real personal data or secrets into generated examples.

## Scope and related skills

This skill owns synthetic-data design, generators, fixtures, scenario coverage, reproducibility, and safe loading guidance. It does not decide canonical data ownership or authorize production operations.

- Use [Data Model Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) when entity ownership, invariants, lifecycle, or migration rules are missing or disputed.
- Use [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) when fixtures must match caller-visible request, response, or event contracts.
- Use [Testing & Quality Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) when selecting a test data strategy, fixture lifecycle, or behavior coverage.
- Use [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) when dataset handling, tenant isolation, sensitive attributes, or access boundaries need review.
- Use [Database Operations Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) when a user-authorized isolated database needs provisioning, reset, backup, or restore procedures.

Each companion is optional. Keep generation and loading within the explicitly authorized environment.

## Workflow

### 1. Define purpose and environment

1. Identify the consumer: demo, prototype, UI mock, unit/integration test, benchmark, or isolated staging fixture.
2. Confirm target environment, scale, lifecycle, cleanup, privacy, and whether data should persist.
3. Refuse production writes and never use real records as generation seeds. If source examples contain personal data, secrets, or identifiers, stop and request approved synthetic rules or a properly governed sanitized source.
4. State what realism means for this use: shape, relationships, frequencies, distribution, locale, time, state transitions, or error patterns.

### 2. Derive constraints from authoritative contracts

Inspect schemas, API/event contracts, validation, business rules, permissions, migrations, and existing fixtures. Record required/optional fields, uniqueness, foreign keys, tenant boundaries, legal state transitions, date and unit semantics, enums, and external references. Treat actual validation and invariants as requirements; do not infer domain meaning from field names alone.

If schema, API, and implementation disagree, record the conflict and request an owner decision or use the explicitly selected source of truth. Do not generate data that hides the mismatch.

### 3. Design deterministic scenario coverage

Create a scenario matrix before generating volume. Include representative ordinary cases, boundaries, optional and absent fields, lifecycle states, linked records, authorization/tenant separation, and relevant invalid or failure cases. Keep invalid fixtures separate from data intended to pass normal validators. Cover rare or risky cases deliberately rather than relying on random chance.

Choose a seed and stable fixture identifiers. Document generator and library versions where exact replay matters; random-library datasets can change across versions. Prefer explicit named scenarios and factories/builders over a large opaque random dump. Use stable relationship construction so parent/child and many-to-many links remain valid.

Read [dataset design guidance](references/dataset-design.md) when the schema has complex relations, state machines, or non-trivial distribution needs.

### 4. Generate with integrity and privacy safeguards

Use the project's existing fixture/factory tools. Generate synthetic names and contact values that cannot accidentally route to real people or services. Use reserved/example domains where supported. Do not emit valid credentials, tokens, payment values, government identifiers, or production-like secrets. Make tenant and ownership boundaries explicit.

Build in dependency order, validate foreign keys and unique constraints, then validate domain invariants and API payloads. Provide a cleanup/reset path appropriate to the sandbox. Do not hide insertion failures or partially succeed without reporting which records were committed and how to recover.

### 5. Validate and report

Check:

- repeated generation with the same seed and pinned tool versions gives the documented replay behavior;
- identifiers and relationships satisfy schema constraints;
- scenarios cover the agreed state, boundary, and invalid cases;
- valid fixtures pass normal validators and invalid fixtures fail for the intended reason;
- no real personal data, secrets, or unintended external contact endpoints appear;
- target and cleanup instructions are restricted to the approved isolated environment.

Report the generator path, seed/version, scenario coverage, validation results, environment limits, and reset/cleanup procedure. Distinguish generated-but-unloaded files from data inserted into a database.

## Error handling

- If authoritative schemas or invariants are missing, list the exact unresolved rules and do not invent them as confirmed behavior.
- If deterministic output depends on unstable library data, pin versions or assert semantic properties instead of exact full-record snapshots.
- If relationships create cycles, construct stable IDs first and insert in dependency order or use an explicitly supported deferred-constraint transaction in a disposable database.
- If a load is interrupted, report partial state and use only the documented sandbox reset/recovery path; never blindly rerun non-idempotent seed operations.
- If any generated value could reach a real person, account, endpoint, or payment flow, replace it with a reserved safe value before distribution.


## Completion evidence

- Provide schema-aligned generator, deterministic seed, validity checks and no real personal data.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.


## Optional deterministic helper

When producing explicitly structured synthetic fixtures, run the constraint and relationship verifier against the supplied schema and records before using them. It proves declared constraints only; review scenario coverage and data privacy separately. See [`validate_fixtures.py` input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
