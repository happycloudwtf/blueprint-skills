# Synthetic Data Blueprint

A stack-neutral skill for realistic, linked, reproducible synthetic datasets for demos, prototypes, tests, and isolated environments. It derives constraints from schemas and business rules, plans explicit scenario coverage, validates relationships, and excludes real personal data and secrets.

## Install

```bash
npx skills add happycloudwtf/blueprint-skills --skill synthetic-data-blueprint
```

## Related skills

Use Data Model for ownership and invariants, API Contract for payloads, Testing & Quality for fixture strategy, Security for privacy boundaries, and Database Operations for authorized sandbox lifecycle. This skill remains usable without any of them.

## Research and adaptations

- [Faker documentation](https://faker.readthedocs.io/en/stable/): informed seeded generation, reproducibility limits across library versions, and uniqueness caveats.
- [factory_boy documentation](https://factoryboy.readthedocs.io/en/stable/): informed reproducible randomness in linked factory fixtures.
- [Agent Skills specification](https://agentskills.io/specification): informed package format and progressive disclosure.

## License

MIT. See [LICENSE](LICENSE).
