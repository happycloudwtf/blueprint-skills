---
name: configuration-blueprint
description: Design, review, or migrate application configuration safely across local, test, staging, and production environments. Use when handling environment variables, secrets, feature flags, provider settings, timeouts, retry policy, defaults, validation, startup configuration, or configuration drift. Separate deploy-varying values from code and keep provider-specific mechanics behind explicit adapters.
license: MIT
compatibility: Agent Skills-compatible clients; no runtime dependency.
metadata:
  author: happycloudwtf
  version: "0.1.0"
---

# Configuration Blueprint

Use [Dependency Management](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/dependency-management-blueprint/SKILL.md) when choosing or changing component versions, lockfiles, plugin relationships, or compatibility. This skill owns configuration values, precedence, validation, and safe delivery of settings.

> Configuration is a contract between code, deployment, and operators—not a bag of constants.

Use this skill before adding configuration, changing defaults, introducing a feature flag, or wiring a third-party provider. Inspect the repository and its deployment conventions first; do not impose a new framework or environment taxonomy without evidence.

For review or design requests, report evidence and gaps without editing or applying configuration. For implementation, apply the relevant steps to the affected settings and update existing tests and documentation when needed; do not require a complete configuration inventory for a small change.

## Boundary

Configuration includes values and policies that can vary by deploy or operator: resource handles, credentials, endpoints, rollout controls, limits, timeouts, retry budgets, and provider selection. Keep stable application behavior and internal wiring in code. Keep provider SDK calls, credential exchange, polling, caching, and vendor-specific payloads in an adapter or integration boundary.

Do not confuse:

- **Config**: `DATABASE_URL`, timeout budget, selected provider, feature-flag key.
- **Secret**: credential or signing key; never print, commit, or place in ordinary examples.
- **Code**: invariants and domain behavior that should not change per deploy.
- **Feature flag**: runtime decision input with an owner, default, rollout/expiry plan, and safe fallback.
- **Provider adapter**: translation and lifecycle code for AWS, Stripe, OpenFeature provider, or another external system.

## Workflow

1. **Inspect first.** Find existing config loaders, `.env.example` files, deployment manifests, secret stores, flag clients, provider adapters, validation, tests, and docs. Preserve established naming and loading order unless there is a concrete reason to migrate.
2. **Inventory the contract.** For every setting record name, type, required/optional status, safe default (if any), allowed range/format, sensitivity, owning team, environments, reload behavior, and failure mode. Prefer a flat, orthogonal setting over an environment-name matrix.
3. **Choose the source.** Document precedence for each setting. For non-secrets, one example is environment override → versioned deploy config → safe code default (highest first). For secrets, use the authorized platform source or its approved injection mechanism; do not fall back to lower-trust sources. Distinguish unset, explicitly empty, and invalid input. Apply defaults only to absent optional settings. Fail before serving traffic if required settings are missing or invalid; explicitly disable optional capabilities that cannot run safely.
4. **Parse and validate once.** Convert strings at the boundary. Reject malformed booleans, URLs, durations, enums, and numeric ranges with actionable errors that identify the setting but never reveal its value. Produce an immutable typed configuration object for application code.
5. **Protect secrets.** Use the platform secret manager or equivalent; keep only names/references in deploy config. Redact values in logs, errors, traces, snapshots, crash reports, and telemetry. Avoid secrets in command-line arguments and shell history. Plan rotation and refresh behavior.
6. **Validate related settings together.** Require the selected provider's credentials and validate its allowed endpoint and environment pairing; never default a sandbox to production. If operational budgets are configurable, use explicit units and finite positive timeouts, make per-attempt timeouts fit the overall deadline, and cap retry counts and backoff. The adapter enforces the deadline and decides which failures can be retried.
7. **Design flags defensively.** Separate release flags from deploy settings and authorization. Follow OpenFeature's typed evaluation and caller-supplied defaults on abnormal evaluation when using that API. Record owner, purpose, safe default, allowed targeting data, expiry or review date, and removal plan. Do not use a flag to grant authorization. Distinguish provider setup failure from evaluation fallback, and use aggregate telemetry rather than logging every fallback.
8. **Separate provider mechanics.** Application wiring passes validated settings and approved secret references/credentials across the boundary; provider-specific settings stay in a namespace. The adapter owns SDK construction, authentication, request mapping, provider errors, lifecycle, caching, and transport resilience. Use Integration Blueprint for those mechanics if available; this skill does not require it.
9. **Document operations.** Update the configuration reference and deployment examples with placeholders, not real secrets. Explain startup failure, reload semantics, rotation, rollback, and safe behavior when the config or flag source is unavailable. For renames, support both keys during a defined migration window, document conflict handling, and remove the old key after verifying deployment and rollback compatibility.
10. **Verify.** Run the project's relevant checks. Add cases for missing, empty, malformed and conflicting inputs; guarded provider selection; secret redaction; reload rejection; flag fallback; and environment parity. Verify both a minimal local startup and the required production settings using test values, not live credentials.

## Design rules

- Use names that express units: `PAYMENTS_REQUEST_TIMEOUT_MS`, not `PAYMENTS_TIMEOUT`.
- Keep duration, size, count, and percentage ranges explicit and bounded.
- Avoid checked-in `.env` files containing credentials; provide `.env.example` with fake values.
- Do not use a production credential as a default, test fixture, or documentation example.
- Do not make a config reload mutate shared state without an atomic snapshot and a defined consistency model.
- Do not treat a remote config/flag service as the only source of truth during startup unless availability requirements explicitly allow it.
- Log configuration **metadata** (source, version, validation result), not sensitive values.
- A changed default is an operational change: call it out in release notes and test rollback behavior.

## Example: enabling a payments adapter

| Setting | Contract | Behavior |
| --- | --- | --- |
| `PAYMENTS_ENABLED` | Strict boolean; defaults to `false` | Disabled means no payments client is constructed. |
| `PAYMENTS_MODE` | Explicit `sandbox` or `live` when enabled | Validate against the deploy's allowed mode and choose its approved endpoint. |
| `PAYMENTS_CREDENTIAL_REF` | Required when enabled; platform secret reference | Reject missing or disallowed references. Never output the resolved credential. |
| `PAYMENTS_DEADLINE_MS` | Bounded positive integer; required when enabled | Pass the validated budget to the adapter; it enforces cancellation and accounts for retries. |

Use the same schema in test and live deployments; inject different credentials and settings. Treat these names as illustrative; follow existing project conventions.

## Output shape

When proposing or implementing configuration, report:

1. discovered existing convention;
2. configuration contract/table;
3. source and precedence;
4. validation and failure behavior;
5. secret/flag/provider boundary;
6. tests and operational checks;
7. migration and rollback notes.

## Sources

- Twelve-Factor App, Config: https://12factor.net/config
- OpenFeature Flag Evaluation specification: https://openfeature.dev/specification/sections/flag-evaluation/
- AWS Builders' Library, Timeouts, retries, and backoff with jitter: https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
- AWS Secrets Manager best practices: https://docs.aws.amazon.com/secretsmanager/latest/userguide/best-practices.html
- Agent Skills specification: https://agentskills.io/specification
- Blueprint collection: https://github.com/happycloudwtf/blueprint-skills/blob/main/BLUEPRINTS.md

## Documentation and context continuity

Update affected authoritative documentation and verification evidence in the same slice; do not create documentation when no claim changed. Use existing client-discovered instructions and, when needed, maintain concise links to exact skills and project sources without duplicating instructions or assuming links load skills. Before handoff or compaction, record scope, decisions, changed paths, relevant links, checks and results, open questions, and a concrete next action in the existing task record. Exclude secrets, private prompts, and unverified assumptions. On resume, read applicable instructions, the record, and relevant sources; verify important facts against current files and diff.


## Completion evidence

- Record setting ownership, precedence, defaults, validation and observed behavior.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.


## Optional deterministic helper

When the task has an explicit settings schema and authorized JSON environment snapshots, run the schema/comparison helper without printing values. Runtime precedence and actual deployment still require separate evidence. See [`check_config.py` input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
