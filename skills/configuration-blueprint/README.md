# Configuration Blueprint

Universal, agent-agnostic AI skill for designing safe, explicit, deploy-aware application configuration.

> **Configuration is a contract, not a bag of constants.**

## What it does

- separates deploy-varying configuration and secrets from code;
- creates typed, validated, immutable configuration at a clear boundary;
- makes precedence, defaults, failure behavior, reload, and rotation explicit;
- applies bounded timeout, retry, backoff, jitter, and idempotency guidance;
- keeps feature flags vendor-neutral and safe under provider failure;
- separates application configuration from provider-specific adapters;
- verifies config behavior without exposing secret values.

## Installation

From the project where you want to use the skill, install it with the `skills` CLI (requires Node.js):

```bash
npx skills add happycloudwtf/blueprint-skills --skill configuration-blueprint
```

Or copy [SKILL.md](SKILL.md) into a location supported by your agent, for example:

```text
.claude/skills/configuration-blueprint/SKILL.md
.agents/skills/configuration-blueprint/SKILL.md
.github/skills/configuration-blueprint/SKILL.md
```

## Activation

Use explicitly:

```text
Use Configuration Blueprint to review these environment variables and provider settings before implementing them.
```

It should also activate for config loaders, secrets, feature flags, timeouts, retries, deploy settings, provider selection, config drift, and production-safe defaults.

## Scope

Use this skill for **what can vary between deploys and how it is loaded, validated, and rolled back**. Use Integration Blueprint for **what the provider adapter does on the wire and how it recovers from failures**. Both skills work independently.

## Manual scenario checks

Use these checks on a project applying the skill; no live credentials are needed.

1. **Missing required secret:** verify startup fails with the setting name and remediation, but not the secret value.
2. **Malformed input:** set an invalid duration/URL/boolean and verify typed validation rejects it before the app serves traffic.
3. **Precedence:** provide values through two supported sources and verify the documented winner is used without silently ignoring explicit input.
4. **Flag provider outage:** use a fake unavailable provider and verify typed safe defaults without granting access or flooding logs.
5. **Invalid reload:** deliver a malformed revision and verify no partial update, with a redacted diagnostic and documented fallback or disablement.
6. **Secret hygiene:** use a synthetic secret and check that its value never appears in logs, snapshots, exceptions, or example files.

## Sources

- [Twelve-Factor App: Config](https://12factor.net/config)
- [OpenFeature Flag Evaluation](https://openfeature.dev/specification/sections/flag-evaluation/)
- [AWS Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [AWS Secrets Manager best practices](https://docs.aws.amazon.com/secretsmanager/latest/userguide/best-practices.html)
- [Agent Skills specification](https://agentskills.io/specification)
- [Blueprint collection](https://github.com/happycloudwtf/blueprint-skills/blob/main/BLUEPRINTS.md)

## License

MIT. See [LICENSE](LICENSE).
