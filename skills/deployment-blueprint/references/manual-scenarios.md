# Manual scenarios

These checks are review prompts for a disposable or explicitly authorized representative environment. They are not claims that a project has passed.

1. **Canary decision:** Deploy an immutable candidate to a small representative cohort. Verify actual version, route share, control comparison, user-facing error/latency signals, sample sufficiency, observation window, abort owner, and stop/shift behavior. Missing telemetry must hold the rollout.
2. **Mixed-version compatibility:** Run old and new instances concurrently while exercising reads/writes, queues, APIs, and jobs. Verify the prepare/activate order, schema/event compatibility, partial progress, and that the named recovery target can read state produced by the candidate.
3. **Recovery rehearsal:** Stop after partial exposure, reduce traffic or disable the feature as authorized, return to the known-good compatible target, drain work, and verify health, data invariants, and user journeys. Confirm a traffic reversal did not pretend to undo external side effects.
4. **Blue/green or worker release:** Shift traffic or a bounded work partition between environments/pools. Check in-flight work, duplicate processing, shared dependencies, capacity, stale instances, audit evidence, and the operator's exact next step after a failed health check.
