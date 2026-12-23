# Manual scenarios

These scenarios are behavior checks for the skill's workflow. Use synthetic fixtures, local services, or an explicitly authorized disposable/staging target. Record target, authorization, limits, and stop events.

1. **Baseline and tail:** Run a deterministic endpoint or command with a documented fixture in cold and warm modes. Record p50/p95/p99, errors, throughput, version, and environment. Confirm failed requests are not hidden in the latency summary.
2. **Safe canary:** With explicit authorization, send a small ramp to a disposable target. Set an error, latency, saturation, duration, and cost stop condition. Verify the run stops when a threshold is crossed and leaves no unbounded workers or queued work.
3. **Open vs. closed load:** Compare a fixed-arrival workload with a closed-loop workload against a fake delayed service. Confirm the report explains how response time changes offered load and does not call the two results interchangeable.
4. **Hypothesis validation:** Introduce a controlled delay or allocation in a local fixture, profile it, then remove it. Confirm the report identifies the measured attribution, compares equivalent runs, and records variance rather than declaring victory from one sample.
5. **Web evidence:** Run a lab check on a local page with synthetic content and separately inspect available field metrics. Confirm LCP, INP/TBT proxy, and CLS claims identify their measurement source and that lab evidence is not presented as real-user evidence.
6. **Stop and privacy:** Make a fixture exceed its abort threshold and include a synthetic secret in a payload. Confirm execution stops, captured artifacts are bounded, and reports/profiles do not expose the secret.
