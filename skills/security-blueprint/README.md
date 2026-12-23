# Security Blueprint

Universal Agent Skill for defensive application security design, review, and verification.

Use it for authentication, authorization, tenant isolation, sensitive data, secrets, uploads, webhooks, dependencies, trust boundaries, and security-sensitive changes. It is defensive and safe-by-default: no exploit development, live probing, credential access, or bypass guidance.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill security-blueprint
```

Or copy `SKILL.md` to the skills directory used by your agent, such as `.claude/skills/security-blueprint/`, `.agents/skills/security-blueprint/`, or `.github/skills/security-blueprint/`.

## Works with the collection

- `codebase-blueprint`: repository boundaries
- `product-structure-blueprint`: entity and capability structure
- `api-contract-blueprint`: public interface semantics
- `data-model-blueprint`: data invariants and persistence
- `configuration-blueprint`: configuration and secret references

Collection catalog: [BLUEPRINTS.md](https://github.com/happycloudwtf/blueprint-skills/blob/main/BLUEPRINTS.md).

## Sources and adaptations

The workflow is informed by [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en) and the [OWASP Secure Application Development Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Application_Development_Cheat_Sheet.html), especially their guidance on trust boundaries, centralized controls, data minimization, and safe concurrency. It adapts those controls into an agent workflow: inspect evidence, state actor/action/resource policy, make the smallest scoped change, and verify both allowed and denied behavior.

## License

MIT
