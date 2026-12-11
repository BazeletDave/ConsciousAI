import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from storage_portability import canonical, export_evidence

class ExportIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / "evidence.sqlite"
        self.out = Path(self.tmp.name) / "restricted.json"
        self.record = dict(url="https://www.youtube.com/watch?v=synthetic", title="Synthetic",
                           summary="Synthetic only", observed_at="2026-12-11T12:00:00Z",
                           rights_basis="public_metadata", source_type="youtube")
        self.digest = hashlib.sha256(canonical(self.record)).hexdigest()

    def store(self, **overrides):
        item = dict(self.record, digest=self.digest, publication_approved=False, training_eligible=False)
        item.update(overrides)
        with sqlite3.connect(self.db) as db:
            db.execute("CREATE TABLE evidence(digest TEXT,payload TEXT,status TEXT,inserted_at TEXT)")
            db.execute("INSERT INTO evidence VALUES (?,?,?,?)", (self.digest,json.dumps(item),"HUMAN_REVIEW_REQUIRED","2026-12-11"))

    def test_valid_export(self):
        self.store()
        result = export_evidence(self.db,self.out)
        self.assertEqual(result["sha256"],hashlib.sha256(self.out.read_bytes()).hexdigest())
        self.assertEqual(json.loads(self.out.read_text())["records"][0]["payload"]["rights_basis"],"public_metadata")

    def test_modified_content(self):
        self.store(summary="Changed")
        with self.assertRaises(ValueError):
            export_evidence(self.db,self.out)
        self.assertFalse(self.out.exists())

    def test_modified_rights(self):
        self.store(rights_basis="licensed")
        with self.assertRaises(ValueError):
            export_evidence(self.db,self.out)

    def test_promotion_rejected(self):
        self.store(publication_approved=True)
        with self.assertRaises(ValueError):
            export_evidence(self.db,self.out)
