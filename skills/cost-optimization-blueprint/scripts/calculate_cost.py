#!/usr/bin/env python3
"""Compute local, user-priced workload estimates; never fetches prices or calls APIs."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path


def money(value, label):
    if isinstance(value, bool) or not isinstance(value, (str, int, Decimal)):
        raise ValueError(f"{label}: expected nonnegative decimal")
    if len(str(value)) > 64:
        raise ValueError(f"{label}: decimal is too long")
    try:
        v = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"{label}: invalid decimal") from exc
    if not v.is_finite() or v < 0 or v > Decimal("1e15") or abs(v.as_tuple().exponent) > 30:
        raise ValueError(f"{label}: decimal out of range")
    return v


def tokens(value, label):
    if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 10**15:
        raise ValueError(f"{label}: expected nonnegative integer token count")
    return value


def require(mapping, key, kind, label):
    if not isinstance(mapping, dict) or key not in mapping or not isinstance(mapping[key], kind):
        raise ValueError(f"{label}: missing or invalid {key}")
    return mapping[key]


def text_cost(value):
    return format(value, "f") if value is not None else None


def calculate(data):
    currency = require(data, "currency", str, "input")
    if not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("currency: expected a three-letter uppercase code")
    rates = require(data, "rates", dict, "input")
    runs = require(data, "attempts", list, "input")
    date = require(data, "price_date", str, "input")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError("price_date: expected YYYY-MM-DD")
    from datetime import date as Date
    Date.fromisoformat(date)
    if not runs:
        raise ValueError("attempts: supply at least one task attempt")
    groups = {}
    seen = set()
    with localcontext() as ctx:
        ctx.prec = 50
        for i, run in enumerate(runs):
            label = f"attempt #{i+1}"
            group = require(run, "scenario", str, label)
            task = require(run, "task_id", str, label)
            attempt = require(run, "attempt_id", str, label)
            state = require(run, "status", str, label)
            if not all(x.strip() for x in (group, task, attempt)) or state not in ("success", "failure", "incomplete"):
                raise ValueError(f"{label}: invalid identity or outcome")
            key = (group, task, attempt)
            if key in seen:
                raise ValueError(f"{label}: duplicate attempt identity")
            seen.add(key)
            calls = require(run, "calls", list, label)
            if not calls and "other_cost" not in run:
                raise ValueError(f"{label}: no cost components supplied")
            g = groups.setdefault(group, {"attempts": 0, "task_ids": set(),
                                           "completed": set(), "input": Decimal(0),
                                           "cached": Decimal(0), "output": Decimal(0),
                                           "other": Decimal(0)})
            g["attempts"] += 1
            g["task_ids"].add(task)
            if state == "success":
                g["completed"].add(task)
            g["other"] += money(run.get("other_cost", 0), label + " other_cost")
            for j, call in enumerate(calls):
                loc = f"{label} call #{j+1}"
                model = require(call, "model", str, loc)
                if model not in rates or not isinstance(rates[model], dict):
                    raise ValueError(f"{loc}: rate not supplied for model")
                price = rates[model]
                inp = tokens(call.get("input_tokens"), loc + " input_tokens")
                cache = tokens(call.get("cached_input_tokens", 0),loc+" cached_input_tokens")
                out = tokens(call.get("output_tokens"),loc+" output_tokens")
                if cache > inp:
                    raise ValueError(f"{loc}: cached input exceeds total input")
                input_rate = money(price.get("input_per_million"), loc+" input_rate")
                out_rate = money(price.get("output_per_million"), loc+" output_rate")
                cache_rate = money(price.get("cached_input_per_million"), loc+" cached_rate") if cache else Decimal(0)
                g["input"] += Decimal(inp-cache)*input_rate/Decimal(1000000)
                g["cached"] += Decimal(cache)*cache_rate/Decimal(1000000)
                g["output"] += Decimal(out)*out_rate/Decimal(1000000)
        budgets = data.get("budgets", {})
        if not isinstance(budgets, dict) or set(budgets)-set(groups):
            raise ValueError("budgets: unknown scenario or invalid mapping")
        results = []
        exceeded = False
        for name,g in sorted(groups.items()):
            total = sum((g[k] for k in ("input","cached","output","other")), Decimal(0))
            count = len(g["completed"])
            budget = money(budgets[name], "budget") if name in budgets else None
            over = budget is not None and total > budget
            exceeded |= over
            results.append({"scenario":name,"attempts":g["attempts"],
                            "distinct_tasks":len(g["task_ids"]),"completed_tasks":count,
                            "input_cost":text_cost(g["input"]), "cached_input_cost":text_cost(g["cached"]),
                            "output_cost":text_cost(g["output"]), "other_cost":text_cost(g["other"]),
                            "total_estimate":text_cost(total),
                            "cost_per_completed_task":text_cost(total/Decimal(count) if count else None),
                            "budget":text_cost(budget),"budget_exceeded":over if budget is not None else None})
        comparable_tasks = len(groups)>1 and all(v["task_ids"]==next(iter(groups.values()))["task_ids"] and
                                                  v["completed"]==next(iter(groups.values()))["completed"] for v in groups.values())
    return {"status":"FAIL" if exceeded else "PASS","currency":currency,"price_date":date,
            "basis":"user-supplied rates; arithmetic estimate, not invoice",
            "scenarios":results, "same_task_and_completion_sets":comparable_tasks,
            "quality_comparability":"NOT VERIFIED",
            "limitations":["Token counts must include all billable output tokens, including billed reasoning if applicable.",
                           "Other costs are only those explicitly supplied; price changes, credits and rounding are not inferred.",
                           "No optimization, savings, quality guardrail or real spend is proven by this calculation."]}


def unique_object(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError('duplicate JSON key')
        out[key] = value
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",required=True,type=Path,help="Local JSON file with rates and task-attempt records")
    args=parser.parse_args()
    try:
        if args.input.stat().st_size>5_000_000:
            raise ValueError("input too large; split by comparable workload window")
        data=json.loads(args.input.read_text(encoding="utf-8-sig"),parse_float=Decimal,object_pairs_hook=unique_object)
        result=calculate(data)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 1 if result["status"]=="FAIL" else 0
    except (OSError,ValueError,TypeError,KeyError,InvalidOperation) as exc:
        print(json.dumps({"status":"BLOCKED","reason":str(exc)}))
        return 2


if __name__=="__main__":
    sys.exit(main())
