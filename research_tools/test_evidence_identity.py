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

    def test_public_metadata_requires_review(self):
        result = classify(self.record)
        self.assertTrue(result["accepted"])
        self.assertEqual(result["rights_basis"], "public_metadata")
        self.assertEqual(result["review_status"], "HUMAN_REVIEW_REQUIRED")
        for flag in ("training_eligible", "publication_approved", "automated_promotion_allowed"):
            self.assertIs(result[flag], False)

    def test_licensed_metadata_requires_review(self):
        result = classify(dict(self.record, rights_basis="licensed"))
        self.assertTrue(result["accepted"])
        self.assertEqual(result["rights_basis"], "licensed")
        self.assertIs(result["publication_approved"], False)
        self.assertIs(result["training_eligible"], False)

    def test_pending_permission_rejected(self):
        self.assertFalse(classify(dict(self.record, rights_basis="permission_pending"))["accepted"])

    def test_participant_consent_requires_separate_workflow(self):
        self.assertFalse(classify(dict(self.record, rights_basis="participant_consented"))["accepted"])

    def test_personal_data_rejected(self):
        self.assertFalse(classify(dict(self.record, contains_personal_data=True))["accepted"])

if __name__ == "__main__":
    unittest.main()
