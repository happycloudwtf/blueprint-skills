---
name: database-operations-blueprint
description: Plans and operates SQL database services, including managed or self-hosted setup, protected access, admin clients, backups, restores, upgrades, and durable environment runbooks. Use when provisioning or finding a SQL instance, choosing phpMyAdmin or pgAdmin, or recovering database access and operational context. Use SQL Query for query work and Data Model for schema design.
license: MIT
---

# Database Operations Blueprint

Use [State Integrity](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/state-integrity-blueprint/SKILL.md) to define business invariants, concurrency cases, idempotency and independent reconciliation. This skill owns database-specific access, operational safety, backup/restore mechanics and target runbooks.

## 1. Identify the service and scope

Read existing project instructions, infrastructure definitions, configuration references, schema/migrations and runbooks. Identify engine/version, local/staging/production boundaries, data sensitivity, expected load, ownership, access policy, availability, acceptable data loss (RPO), and recovery time (RTO). Distinguish proposal, provisioning, and operational change. Do not make live changes or open network access on the strength of a planning request.

Read only the service and environment under discussion, plus the authoritative schema/runbook sections needed for that decision. Do not load every database or companion skill by default.

## 2. Choose and provision deliberately

Compare existing service, managed service, and self-hosting against cost, patching, support, network integration, capacity and restore needs. For self-hosting use the project's supported runtime and a pinned supported engine release, persistent storage, reproducible provisioning, private connectivity, resource and connection limits, and monitoring. For managed service, identify which controls the provider owns and verify backup, failover and export capabilities. Begin in non-production; apply authorized changes in an agreed window using [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) for rollout and recovery gates.

## 3. Design access, optionally with an admin client

- Separate human read-only diagnostics, application runtime, migration, backup, and break-glass access as appropriate. Prefer named identities, least privilege, TLS with certificate verification, scoped network access and an approved VPN, tunnel, private network, or identity-aware gateway. Document how to request and verify each role without recording credentials.
- Prefer a CLI or desktop client when sufficient. Choose phpMyAdmin for supported MySQL/MariaDB targets, pgAdmin for PostgreSQL, or a supported multi-engine client as appropriate. Treat web access as optional and private; use HTTPS, individual authentication, narrowly scoped DB roles, approved targets, updates and audit coverage. Do not enable arbitrary hosts or saved shared administrator credentials by default. Check allowed access and expected denial from the appropriate locations and roles. Business actions belong in an audited application admin interface, not direct table edits.
- Use [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for access policy and [Configuration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md) for configuration and secret references.

## 4. Prove recovery and operating readiness

Choose engine/provider-specific backups and point-in-time recovery where required. Record schedule, retention, encryption, location class, ownership, dependencies and alerts; include settings or roles not captured by the selected backup mechanism. A replica is not an independent backup, and a successful backup job is not a restore test. Restore to an isolated approved target without overwriting the source. Measure recovery time and recoverable point; check schema, roles, representative invariants and application connectivity, then record dated evidence and remaining gaps. Add checks for connection saturation, storage, backup age, replication lag where relevant, certificate expiry, and upgrade rollback constraints. Coordinate alerts with [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md).

## 5. Maintain the database record at decision time

In read-only or advice-only mode, do not write to project records or systems; report the suggested update and its evidence.

Update the existing authoritative runbook/inventory as soon as a service, endpoint, access route, or purpose is decided or verified. If none exists and writing is in scope, adapt [the database runbook template](assets/database-runbook.template.md) to the project's operating docs, for example `docs/operations/databases.md`. Keep one entry per environment/service and link the authoritative table inventory; capture why each relevant database/schema/table exists, which feature uses it, and where the migration and ownership rules live. Use [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) for table semantics, [SQL Query](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/sql-query-blueprint/SKILL.md) for queries and data changes, and [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) for derived keys or coupled recovery.

Store real endpoint/port, private URLs and topology only in an approved access-controlled destination when sensitive. Public/shared docs may include safe service aliases and a pointer to the restricted record and approved access process. Never write passwords, tokens, private keys, credential-bearing DSNs, dumps or personal data into docs, instructions or Git. Use approved secret management or short-lived identity; record only safe references. If no appropriate writable destination exists, report exactly what was not saved and ask where to put it.

Use [Documentation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) and [Context Memory](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/context-memory-blueprint/SKILL.md) as optional companions. Link the record from the existing agent entry point or docs index when authorized. Record source/date, decided versus verified versus pending, blocker, and next action. Read back the pointer and entry. On restart, compaction, or handoff, follow the pointer, check the environment and revalidate mutable access facts before acting. Do not treat a saved endpoint as authorization to connect.


## Completion evidence

- Identify environment, safe access, restore evidence and remaining operating gaps.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
