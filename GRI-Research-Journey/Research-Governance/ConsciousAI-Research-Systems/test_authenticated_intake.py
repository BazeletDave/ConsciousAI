import unittest, tempfile, hmac, hashlib, copy
from pathlib import Path
from authenticated_intake import submit, canonical
from test_field_intake_cli import sample

class Authentication(unittest.TestCase):
    def test_boundary(self):
        key = bytes(range(32))  # synthetic fixture only
        records = [sample(1)]
        envelope = dict(records=records, signature=hmac.new(key,b"GRI-field-intake-v1\x00"+canonical(records),hashlib.sha256).hexdigest())
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp)/"test.sqlite"
            altered = copy.deepcopy(envelope)
            altered["records"][0]["record"]["summary"] = "tampered"
            for bad, secret in [(altered,key),(dict(envelope,signature="0"*64),key),(envelope,b""),(envelope,b"x"*32)]:
                with self.assertRaises(ValueError):
                    submit(bad,secret,db)
            self.assertFalse(db.exists())
            self.assertEqual(submit(envelope,key,db),1)
            self.assertEqual(submit(envelope,key,db),1)
if __name__ == "__main__":
    unittest.main()
