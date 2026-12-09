"""Synthetic CLI integration tests; no live data or production access."""
import copy
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("field_intake.py")

def sample(n):
    return dict(record=dict(id=f"GRI-TEST-{n:03}", title="Synthetic", date="2026-12-08",
        domain="mobility", claim_type="observation", summary="Synthetic only",
        source_type="original_gri", provenance=f"Synthetic {n}", limitations="Not evidence",
        review_status="draft", publication_authorized=False),
        streams=["keys_ai_connect","uber"], hari={"access":"observed"},
        redacted=True, authorized=True)

class IntakeCLI(unittest.TestCase):
    def test_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "candidate.sqlite"
            def run(records, success=True):
                p = subprocess.run([sys.executable, str(SCRIPT), "--store", str(db)],
                    input=json.dumps(records), text=True, capture_output=True, timeout=15)
                self.assertEqual(p.returncode == 0, success, p.stderr)
                return json.loads(p.stdout) if success else None
            a, b, c = sample(2), sample(1), sample(3)
            self.assertEqual(run([a])["candidate_count"], 1)
            self.assertEqual(run([a])["candidate_count"], 1)
            changed = copy.deepcopy(a)
            changed["record"]["summary"] = "Conflicting"
            run([b, changed], False)
            self.assertEqual(run([a])["candidate_count"], 1)
            denied = copy.deepcopy(c)
            denied["authorized"] = False
            run([denied], False)
            self.assertEqual(run([b])["candidate_count"], 2)
            with sqlite3.connect(db) as conn:
                rows = conn.execute("SELECT id,digest,routing FROM candidates ORDER BY id").fetchall()
                self.assertEqual(conn.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            self.assertEqual(len(rows), 2)
            for key, digest, routing in rows:
                self.assertEqual(len(digest), 64)
                item = json.loads(routing)
                self.assertEqual(item["evidence_id"], key)
                self.assertEqual(item["routes"], ["keys_ai_connect","uber_lyft"])
                self.assertEqual(item["hari"]["autonomy"], "unknown")
                self.assertFalse(item["publication_authorized"])
                self.assertEqual(item["status"], "research_candidate")

if __name__ == "__main__":
    unittest.main()
