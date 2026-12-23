# Controlled debugging experiments

Use this reference for failures that are intermittent, distributed, stateful, or costly to reproduce.

## Experiment design

For each experiment, record:

- the hypothesis and alternative it distinguishes;
- the specific system boundary and revision/environment;
- the single input, configuration, or condition changed;
- expected observation if the hypothesis is true and if false;
- safety constraints, side effects, resource limits, and stop condition;
- actual output and artifacts, including null results.

Prefer deterministic input, fixed clocks or seeds, bounded timeouts, and isolated dependencies. Preserve the original failing case. Avoid uncontrolled concurrency, broad production probes, retries that hide the first failure, and multiple simultaneous changes that make the result ambiguous.

## Root cause versus mitigation

- **Mitigation** reduces impact (for example, disable a feature or route traffic away). It may not explain the cause.
- **Trigger** is the condition that exposed the defect.
- **Root cause** is the defect or missing invariant that made the system behave incorrectly.
- **Contributing condition** changes likelihood or impact but is insufficient alone.
- **Detection gap** allowed the failure to persist or remain hard to locate.

Record these separately. Verify mitigation effectiveness and recovery separately from the code correction.

## References

- [Google SRE: Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/) informed the triage → examine → diagnose → test process and checking hypotheses against observations.
- [Agent Skills specification](https://agentskills.io/specification) informed progressive disclosure.
