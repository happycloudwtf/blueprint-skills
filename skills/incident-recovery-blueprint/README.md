# Incident Recovery Blueprint

A technology-neutral recovery method for restoring trustworthy services and data after outages, corruption, infrastructure loss, or security-related disruption.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill incident-recovery-blueprint
```

Or copy this directory to a supported skills location. Keep `SKILL.md`, `README.md`, and `LICENSE` together. Live recovery remains governed by the system owner's incident policy and explicit authorization.

## Use it

- “A web region is unavailable. Build an authorized recovery plan from the last known-good snapshot, identify RPO/RTO owners, restore in isolation, and define data and user-flow gates before traffic returns.”
- “A game server lost world/player data after a storage failure. Preserve evidence, qualify backups and plugin/config versions, restore on a private shard, and verify inventory and player access before reopening.”
- “A distributed service restored its database but queues and caches are stale. Map dependency order and reconciliation without replaying jobs or touching production.”

Use [Deployment](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/deployment-blueprint/SKILL.md) for normal release rollback, [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) for database procedures, and [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) for containment/forensics.

## Research and adaptations

- [NIST SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) informed contingency planning and recovery objectives.
- [AWS Well-Architected Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) informed recovery testing; provider-specific details were excluded.
- [Agent Skills specification](https://agentskills.io/specification) informed packaging.

## License

MIT. See [LICENSE](LICENSE).
