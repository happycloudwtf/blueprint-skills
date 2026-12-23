from pathlib import Path
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal

SCRIPT=Path(__file__).resolve().parents[1]/"skills/cost-optimization-blueprint/scripts/calculate_cost.py"

def sample():
    return {"currency":"USD","price_date":"2026-01-01",
            "rates":{"fixture-model":{"input_per_million":"1","cached_input_per_million":"0.1","output_per_million":"4"}},
            "budgets":{"baseline":"0.02"},
            "attempts":[{"scenario":"baseline","task_id":"T1","attempt_id":"1","status":"failure","calls":[{"model":"fixture-model","input_tokens":1000,"output_tokens":500}]},
                        {"scenario":"baseline","task_id":"T1","attempt_id":"2","status":"success","calls":[{"model":"fixture-model","input_tokens":1000,"cached_input_tokens":400,"output_tokens":200}],"other_cost":"0.01"}]}

class CostScriptTests(unittest.TestCase):
    def run_input(self,data=None, raw=None):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"usage.json";p.write_text(raw if raw is not None else json.dumps(data),encoding="utf-8")
            before=p.read_bytes()
            r=subprocess.run([sys.executable,"-B",str(SCRIPT),"--input",str(p)],capture_output=True,text=True)
            self.assertEqual(p.read_bytes(),before)
            return r.returncode,json.loads(r.stdout)
    def test_completed_cost_includes_failures_and_cache(self):
        rc,result=self.run_input(sample())
        self.assertEqual(rc,0)
        s=result["scenarios"][0]
        self.assertEqual(s["completed_tasks"],1)
        self.assertEqual(s["attempts"],2)
        self.assertEqual(Decimal(s["total_estimate"]),Decimal("0.01444"))
        self.assertEqual(Decimal(s["cost_per_completed_task"]),Decimal("0.01444"))
        self.assertFalse(s["budget_exceeded"])
    def test_budget_fail(self):
        data=sample();data["budgets"]["baseline"]="0.01"
        rc,result=self.run_input(data)
        self.assertEqual(rc,1);self.assertEqual(result["status"],"FAIL")
    def test_missing_rate_blocked(self):
        data=sample();del data["rates"]["fixture-model"]["cached_input_per_million"]
        self.assertEqual(self.run_input(data)[0],2)
    def test_bad_cache_count_blocked(self):
        data=sample();data["attempts"][1]["calls"][0]["cached_input_tokens"]=2000
        self.assertEqual(self.run_input(data)[0],2)
    def test_no_success_returns_null(self):
        data=sample();data["attempts"][1]["status"]="incomplete"
        rc,result=self.run_input(data)
        self.assertEqual(rc,0)
        self.assertIsNone(result["scenarios"][0]["cost_per_completed_task"])
    def test_duplicate_attempt_blocked(self):
        data=sample();data["attempts"].append(copy.deepcopy(data["attempts"][1]))
        self.assertEqual(self.run_input(data)[0],2)
    def test_duplicate_json_key_blocked(self):
        self.assertEqual(self.run_input(raw='{"currency":"USD","currency":"EUR"}')[0],2)
    def test_compare_different_completion_sets(self):
        data=sample();comparison=copy.deepcopy(data["attempts"][1]);comparison["scenario"]="candidate";comparison["status"]="failure"
        data["attempts"].append(comparison)
        rc,result=self.run_input(data)
        self.assertEqual(rc,0);self.assertFalse(result["same_task_and_completion_sets"])
        self.assertEqual(result["quality_comparability"],"NOT VERIFIED")
if __name__=="__main__":
    unittest.main()
