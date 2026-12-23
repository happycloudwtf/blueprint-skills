# Manual scenarios

These checks are review prompts for a disposable fixture or authorized staging system. They are not claims that a project has passed.

1. **Booking invariant:** Add a booking flow with success, duplicate submission, invalid input, unauthorized access, and provider timeout. Confirm tests assert user-visible outcomes, idempotency, authorization, and bounded retry behavior; identify the smallest suitable test for each.
2. **Boundary compatibility:** Change an API or event schema. Check provider/consumer contract tests, old/new coexistence, unknown fields, and a representative end-to-end journey. Record any untested consumer and owner.
3. **Determinism and flake:** Run the focused suite repeatedly with parallel execution and a cold environment. Inspect failure artifacts, timing, random seeds, fixture cleanup, and any quarantined test's owner/expiry. A rerun is not a fix.
4. **Quality evidence:** Review accessibility, performance, resilience, and authorized security checks for a critical journey. Confirm reports identify the revision, environment, data safety, result, and remaining gaps rather than relying on line coverage alone.
