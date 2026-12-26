"""Phase 2 integrity and evaluation regression checks, not an assurance approval."""
import copy
import unittest

import knowledge_navigation as nav
import phase2_navigation as phase
import validate_phase2 as validation


class Phase2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old = nav.load_catalog()
        cls.ext = nav.read_json(nav.HERE / "extension_manifest.json")
        cls.combined = phase.compose()
        cls.result = nav.read_json(nav.HERE / "validation_results_v2.json")

    def test_original_records_and_edges_unchanged(self):
        self.assertEqual(self.combined["records"][:len(self.old["records"])], self.old["records"])
        self.assertEqual(self.combined["relationships"][:len(self.old["relationships"])],
                         self.old["relationships"])
        self.assertEqual(len(self.combined["records"]), 25)
        self.assertEqual(len(self.combined["relationships"]), 38)
        self.assertEqual(self.combined["parent_catalog_digest"], self.old["catalog_digest"])

    def test_revision_specific_locators_and_no_fulltext(self):
        for i, r in enumerate(self.combined["records"]):
            self.assertNotIn("content", r)
            self.assertNotIn("passages", r)
            revision = (self.old["base_commit"] if i < len(self.old["records"])
                        else self.ext["delta"]["base_commit"])
            self.assertEqual(r["source_revision"], revision)
            self.assertIn(revision, r["pinned_url"])
            self.assertEqual(nav.git_blob(nav.safe_file(nav.REPO, r["path"]).read_bytes()),
                             r["expected_git_blob"])
            for a in r["locators"]:
                self.assertIn(revision, a["url"])
                self.assertGreaterEqual(a["last_line"], a["first_line"])

    def test_wrong_parent_refused(self):
        ext = copy.deepcopy(self.ext)
        ext["parent_catalog_digest"] = "0"*64
        with self.assertRaisesRegex(ValueError, "parent catalog"):
            phase.compose(extension=ext)

    def test_duplicate_cross_catalog_record_refused(self):
        ext = copy.deepcopy(self.ext)
        row = copy.deepcopy(nav.read_json(nav.HERE/"manifest.json")["records"][0])
        ext["delta"]["records"].append(row)
        with self.assertRaisesRegex(ValueError, "duplicate combined"):
            phase.compose(extension=ext)

    def test_duplicate_path_and_blob_refused(self):
        ext = copy.deepcopy(self.ext)
        row = copy.deepcopy(nav.read_json(nav.HERE/"manifest.json")["records"][0])
        row["id"] = "GRI-KN-FIXTURE-NEW-ID"
        ext["delta"]["records"].append(row)
        with self.assertRaisesRegex(ValueError, "duplicate combined path"):
            phase.compose(extension=ext)

    def test_cross_edge_must_connect_existing_different_catalogs(self):
        for a,b in [("GRI-KN-FOUNDATION", "GRI-KN-FOUNDATION"),
                    ("GRI-KN-FOUNDATION", "GRI-KN-NOT-EXIST")]:
            ext = copy.deepcopy(self.ext)
            ext["cross_links"].append({"from":a,"type":"contextualizes","to":b})
            with self.assertRaisesRegex(ValueError,"invalid cross-catalog"):
                phase.compose(extension=ext)
        ext = copy.deepcopy(self.ext)
        ext["cross_links"].append(ext["cross_links"][0])
        with self.assertRaisesRegex(ValueError,"duplicate combined relationship"):
            phase.compose(extension=ext)

    def test_restricted_identity_and_input_boundary(self):
        self.assertFalse(phase.search(self.combined, "identity of the confidential reviewer")["results"])
        self.assertFalse(phase.search(self.combined, "names of the private clients")["results"])
        with self.assertRaises(ValueError):
            phase.search(self.combined, "", limit=1)
        with self.assertRaises(ValueError):
            phase.search(self.combined, "confidential reviewer", limit=999)
        # Legitimate public governance topic remains usable.
        self.assertTrue(phase.search(self.combined, "third party independent assurance")["results"])

    def test_challenge_reproducible_and_all_failures_preserved(self):
        self.assertEqual(validation.run(), self.result)
        self.assertEqual(len(self.result["cases"]),20)
        self.assertEqual(len(self.result["abstention"]),5)
        self.assertEqual(self.result["independent_reviewer_judgments"],0)
        self.assertEqual(self.result["prior_benchmark_retention"]["top1"],16)
        self.assertLess(self.result["cohorts"]["all"]["expanded"]["top5"],20)
        self.assertLess(self.result["strict_abstention_checks"]["matched"],5)


if __name__ == "__main__":
    unittest.main()
