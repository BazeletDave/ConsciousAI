"""Regression tests, including deliberately corrupted evidence and incomplete intake."""
import copy
import json
import unittest
from pathlib import Path
from audit import audit, fixed, F

HERE = Path(__file__).resolve().parent
def load(p):
    return json.loads(p.read_text())

class AuditTests(unittest.TestCase):
    def setUp(self):
        self.data=load(HERE.parent/"2026-12-23"/"inputs.json")
        self.published=load(HERE.parent/"2026-12-23"/"results.json")
        self.prov=load(HERE/"source-verification.json")
    def run_audit(self, intake=()):
        return audit(self.data,self.published,self.prov,intake)
    def test_frozen_baseline_and_new_sensitivity(self):
        result=self.run_audit()
        self.assertEqual(result["checks"],{"performed":210,"passed":210,"failures":[]})
        self.assertEqual(result["derived_diagnostics"]["recorded_distance_outside_reported_trip_pct"],"42.48")
        self.assertEqual(result["derived_diagnostics"]["online_time_outside_reported_trip_duration_pct"],"46.01")
        self.assertEqual(result["modeled_cost_and_time_sensitivity"][1]["uber_residual_per_hour_in_assumed_total_minutes"]["160"],"6.71")
        self.assertEqual(result["baseline_readiness"]["new_data_replications"],0)
    def test_injected_receipt_error_detected(self):
        self.data["sessions"][-1]["allocated_receipts_cents"]+=100
        labels=[r["check"] for r in self.run_audit()["checks"]["failures"]]
        self.assertIn("receipt sum",labels)
    def test_injected_source_digest_error_detected(self):
        self.prov["records"][0]["retrieved_sha"]="0"*40
        labels=[r["check"] for r in self.run_audit()["checks"]["failures"]]
        self.assertTrue(any("recorded frozen source SHA" in r for r in labels))
    def test_missing_minutes_cannot_be_zero_filled(self):
        self.published["sessions"][1]["allocated_receipts_per_reported_hour"]="0.00"
        self.assertTrue(self.run_audit()["checks"]["failures"])
    def test_wrongly_earned_offer_detected(self):
        self.data["uber_excluded_offer_cents"]=0
        labels=[r["check"] for r in self.run_audit()["checks"]["failures"]]
        self.assertIn("unaccepted offer excluded",labels)
    def test_intake_row_does_not_promote_claim(self):
        r=self.run_audit([{"session_alias":"synthetic-test-only"}])
        self.assertEqual(r["prospective_intake_row_count"],1)
        self.assertIn("manual scope",r["field_replication_status"])
        self.assertEqual(r["baseline_readiness"]["independent_reviewer_attestations"],0)
    def test_rounding(self):
        self.assertEqual(fixed(F(125,1000)),"0.13")
        self.assertEqual(fixed(F(-125,1000)),"-0.13")

if __name__=="__main__":
    unittest.main()
