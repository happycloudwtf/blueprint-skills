# Local task cost calculator

Python 3.11+ standard library only. Read-only, no API calls, no provider prices or private prompt data fetched. Supply reviewed rates and recorded usage; output is an arithmetic **estimate**, not billing or proof of quality. Do not equate the tool's PASS with the skill's completion evidence.

    python -B scripts/calculate_cost.py --input "cost-input.json"

Example input (fictional rates):

    {
      "currency": "USD",
      "price_date": "2026-01-01",
      "rates": {
        "example-model": {
          "input_per_million": "1.00",
          "cached_input_per_million": "0.10",
          "output_per_million": "4.00"
        }
      },
      "budgets": {"baseline": "0.20"},
      "attempts": [
        {
          "scenario": "baseline",
          "task_id": "T1",
          "attempt_id": "1",
          "status": "failure",
          "calls": [{"model":"example-model","input_tokens":1000,"cached_input_tokens":0,"output_tokens":500}]
        },
        {
          "scenario": "baseline",
          "task_id": "T1",
          "attempt_id": "2",
          "status": "success",
          "calls": [{"model":"example-model","input_tokens":1000,"cached_input_tokens":400,"output_tokens":200}],
          "other_cost": "0.01"
        }
      ]
    }

An attempt represents an entire task attempt (not a single tool call), with all included calls. Input tokens include cached tokens; output must include all billed output (including any billed reasoning). Costs include failed and incomplete attempts. Distinct completed tasks count once per scenario; zero completions produces null cost per completed task. Add explicit allocated non-token costs to other_cost. Use consistent task IDs and measure quality separately; equal task and completion sets do not prove comparability of quality.

Exit 0 PASS (calculation complete, supplied budgets not exceeded; no budget means no budget verdict), 1 FAIL (supplied budget exceeded), 2 BLOCKED (missing/invalid input or rate). Reports never imply actual invoice totals, current prices or proven savings. Do not include real prompts, customer data or secrets in input.
