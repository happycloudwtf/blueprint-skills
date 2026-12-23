# Synthetic dataset design

## Scenario matrix

| Scenario | Purpose | Records/entities | Boundary or invariant | Expected validation |
| --- | --- | --- | --- | --- |
| Typical | Demonstration or common path |  | Normal lifecycle | Pass |
| Minimum | Empty/one-item boundary |  | Requiredness/cardinality | Pass or documented rejection |
| Maximum | Limit/large text/collection |  | Explicit bound | Pass at limit; reject beyond |
| Optional/absent | Omitted or null values |  | Presence semantics | Match contract |
| Lifecycle | Each meaningful state |  | Allowed transition | Valid states only |
| Relationship | Parent/child and shared references |  | FK/cardinality/ownership | Referential integrity |
| Isolation | Separate actors/tenants |  | Authorization boundary | Cross-boundary access denied |
| Invalid | Deliberate bad input |  | One intended broken invariant | Fail for that reason |
| Failure recovery | Retry/partial failure/replay |  | Idempotency and recovery | Expected bounded effect |

## Generation rules

- Separate deterministic canonical scenarios from randomized variation.
- Seed each run; log the seed and generator/library versions without logging sensitive data.
- Use stable IDs derived from scenario names or explicit fixtures when relationships and snapshots depend on identity.
- Generate related records through the owning aggregate or factory so required links are built consistently.
- Keep invalid payloads as isolated test inputs, not mixed into a database seed that must satisfy constraints.
- Avoid accidental uniqueness collisions; assert generated uniqueness rather than assuming a random provider guarantees it.
- Use fake domains, reserved test phone ranges, synthetic addresses, and clearly fictional organization names appropriate to local conventions.
- Keep bulk/volume generation separate from hand-curated boundary scenarios so performance data does not obscure correctness cases.

## References

- [Faker documentation: Seeding the Generator](https://faker.readthedocs.io/en/stable/#seeding-the-generator) informed seeded repeatability and the need to pin versions when exact values matter.
- [factory_boy: reproducible random values](https://factoryboy.readthedocs.io/en/stable/recipes.html#reproducible-random-values) informed coordinated seeds for factory-generated related records.
- [Agent Skills specification](https://agentskills.io/specification) informed progressive disclosure.
