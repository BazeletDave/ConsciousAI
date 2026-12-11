import hashlib
import json
import unittest
from governed_source_intake import REQUIRED, classify, evidence_digest

class EvidenceIdentityTests(unittest.TestCase):
    def setUp(self):
        self.record = dict(source_type="academic", url="https://example.edu/test",
                           title="Synthetic", observed_at="2026-12-11T12:00:00Z",
                           rights_basis="public_metadata", summary="Synthetic only",
                           contains_person_data=False, contains_personal_data=False)

    def test_legacy_identity(self):
        stable = {k: self.record[k] for k in sorted(REQUIRED)}
        expected = hashlib.sha256(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
        self.assertEqual(evidence_digest(self.record), expected)
        self.assertEqual(classify(self.record)["sha256"], expected)

    def test_order_independence(self):
        self.assertEqual(evidence_digest(self.record), evidence_digest(dict(reversed(list(self.record.items())))))

    def test_changed_content(self):
        self.assertNotEqual(evidence_digest(self.record), evidence_digest(dict(self.record, summary="Changed")))

    def test_missing_field(self):
        del self.record["title"]
        self.assertFalse(classify(self.record)["accepted"])

if __name__ == "__main__":
    unittest.main()
