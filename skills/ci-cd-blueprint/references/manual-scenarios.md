# Manual scenarios

These checks are review prompts for a disposable repository or authorized non-production pipeline. They are not claims that a project has passed.

1. **Change-to-artifact trace:** Submit a benign change and confirm the checked revision, required checks, canonical artifact digest, provenance, retention, and promotion request all refer to the same source identity.
2. **Untrusted-change isolation:** Use a harmless proposed-change fixture containing shell metacharacters in an event field. Confirm it is passed as data, runs without release secrets or write permissions, and cannot consume a privileged cache or artifact. Do not use exploit payloads.
3. **Failure semantics:** Exercise a focused test failure, canceled job, conditional matrix leg, cold cache, and unavailable dependency. Confirm required status is visible, failure is not masked by retries, cleanup occurs, and the aggregate result cannot be falsely green or permanently pending.
4. **Promotion authorization:** Exercise an approved and a rejected promotion to a disposable target. Verify target-scoped identity, approval binding to artifact digest, concurrency behavior, audit record, and handoff to the runtime deployment owner.
