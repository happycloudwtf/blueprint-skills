---
name: cost-optimization-blueprint
description: >-
  Measures, allocates, budgets, and reduces the cost of completed software tasks and ongoing
  operation. Use for infrastructure, API/model usage, cache/context strategy, agent delegation,
  retries, workload economics, or cost regressions. Define a comparable baseline and budget and
  evaluate cost against quality, security, reliability, and performance. Do not infer savings from
  token counts or list prices alone, or optimize without an agreed outcome and measurement window.
license: MIT
---

# Cost Optimization Blueprint

Optimize measured total cost for an agreed unit of business or engineering value. Separate one-time task cost from recurring operating cost, identify who owns each cost, and keep quality, security, reliability and performance as explicit guardrails.

## When to use and when not to use

- Use to establish a cost baseline/budget, explain cost per completed task or unit, investigate a spend regression, compare architecture/agent/model/cache alternatives, or prioritize verified optimizations.
- Use [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) for latency, throughput, capacity and resource performance. Add a cost measure only when financial impact is part of the decision.
- Use [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) for telemetry ownership, collection and alerts; this skill defines the cost question and unit economics.
- Use [Project Automation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-automation-blueprint/SKILL.md) when turning repeated cost reporting/controls into a reusable command or workflow; this skill defines the cost metric, not the command implementation.
- Do not use for a speculative “make it cheaper” request with no measurable outcome, owner or guardrails; propose a baseline and ask for the missing decision before changing behavior.

## Inputs and boundaries

Collect the accountable business/engineering owner; outcome and unit of value (completed task, successful request, active user, processed record, or workload window); scope and time window; billing/source records and allocation quality; current cost components; usage/workload distribution; quality/security/reliability/performance constraints; budget or decision threshold; and authorization for experiments or changes. Record currency, price date, discounts/credits, fixed versus marginal costs, and data gaps.

Include applicable infrastructure and storage/network, API/vendor, model/input-output tokens and pricing, cache operations/storage, context loading, agent invocations/delegation, retries/failures, observability, and human review where evidence is available. Avoid double-counting included or shared costs; present allocation assumptions explicitly. Never send private prompts, source, customer data or credentials to an external cost-analysis service without approval.

This skill owns measurement, comparison and cost trade-offs. It does not authorize production changes, promise savings, set a budget without its owner, or relax correctness/security/reliability/performance constraints to hit a target.

## Workflow

1. **Choose the decision and unit.** State the optimization question, owner, scope, completed-value unit and decision threshold. Separate task/run cost from steady-state cost and one-off setup/migration cost.
2. **Build the baseline.** Use actual invoices/usage exports, metering, provider records or reproducible task traces over a representative window. Capture workload mix and volume, successful completions, failures/retries, currency and pricing date, shared-cost allocation, variance and missing categories. Label estimates; do not present list-price arithmetic as observed spend.
3. **Calculate comparable measures.** Show total cost and cost per useful completed outcome, with denominators and scope. Separate fixed/committed from marginal cost; allocate shared costs transparently. For model/agent work include successful task completion rather than only tokens/calls, and capture review/rework if measurable. Avoid mixing incompatible billing periods or price bases.
4. **Set budget and guardrails.** Record approved budget/threshold and owner. Define non-regression criteria for correctness, quality/oracle pass rate, security/privacy, reliability, latency/throughput and accessibility where relevant. If no threshold exists, report baseline and options without inventing a budget.
5. **Rank hypotheses.** Identify the dominant measured cost drivers and likely mechanism. Estimate potential range, implementation/transition cost, operational risk, confidence and measurement needed. Consider doing nothing. Avoid optimizing negligible or poorly allocated components.
6. **Run a bounded comparison.** Prefer replayable traces, synthetic workloads or an authorized isolated canary. Change one factor at a time where feasible and compare the same completed workload, quality oracle, usage window and price basis. Do not make live, paid or production experiments without explicit authorization, budget and stop conditions.
7. **Evaluate trade-offs.** Reject or qualify a cheaper option when it degrades correctness, quality, security, privacy, reliability or performance beyond approved guardrails. Include variance and confidence. Do not claim savings if workload, prices, allocation or completion rate changed incompatibly.
8. **Decide and monitor.** Recommend adopt, continue measurement, or reject; specify owner, rollout/rollback and stop trigger. If adopted, add the smallest useful budget/unit metric to its existing owner record and monitor actual results over a representative period.

## Expected result

Provide scope/unit/owner, baseline source and period, cost breakdown and allocation assumptions, cost per completed outcome, budget/threshold, options with estimated and observed effect, quality and operational guardrails, decision, rollout/rollback or experiment boundary, evidence and remaining uncertainty.

## Limitations

Provider prices, discounts, shared-resource allocation, token counts, cache hit rates and workload completion are often incomplete or change over time. Estimates are not invoices and a small benchmark is not a forecast. Report source, timestamp, assumptions, uncertainty and excluded costs; no optimization is proven until comparable observed outcomes remain within guardrails.

## Sources and handoffs

- [FinOps Framework](https://www.finops.org/framework/) informs the measure/optimize/operate cycle, unit economics and accountable cost allocation; use the organization's adopted terminology and billing source.
- [AWS Well-Architected Cost Optimization](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html) informs workload measurement, resource sizing and trade-offs; its cloud-specific advice is not universal pricing guidance.
- [Performance](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/performance-blueprint/SKILL.md) owns representative workload and performance evidence; use it when a cost change alters latency/capacity.
- [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) owns signal design; [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) owns data and access safeguards. Keep their criteria as guardrails, not optional costs to remove.

## Completion evidence

- **PASS** when baseline and candidate use comparable scope, price basis and completed-value denominator, observed costs are evidenced, and approved quality/security/reliability/performance guardrails pass.
- **FAIL** when observed cost exceeds an approved budget, a claimed saving disappears under comparable accounting, or an agreed guardrail regresses.
- **BLOCKED** when billing/usage evidence, allocation owner, completed-work denominator, budget authority or experiment approval is missing; state the exact prerequisite.
- **N/A** for a cost component or production measurement not applicable to the scope, with reason. Unpriced estimates, token reductions or proposed optimizations alone are not PASS.

## Optional deterministic helper

With recorded token usage and reviewed dated rates, run the local cost estimate helper including failed attempts and cached input. Do not fetch prices, infer actual bills, or claim savings or equivalent quality from estimates. See [calculate_cost.py input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
