"""Authenticated offline submission boundary. No network or production deployment."""
import hashlib
import hmac
import json
import os
import sys
from field_intake import reconcile

def canonical(payload):
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def submit(envelope, key, database):
    if not isinstance(key, bytes) or len(key) < 32:
        raise ValueError("configured signing key required")
    if not isinstance(envelope, dict) or set(envelope) != {"records", "signature"}:
        raise ValueError("invalid signed envelope")
    signature = envelope["signature"]
    expected = hmac.new(key, b"GRI-field-intake-v1\x00" + canonical(envelope["records"]), hashlib.sha256).hexdigest()
    if not isinstance(signature, str) or not hmac.compare_digest(expected, signature):
        raise ValueError("authentication failed")
    return reconcile(envelope["records"], database)

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: authenticated_intake.py DATABASE")
    try:
        key = bytes.fromhex(os.environ["GRI_INTAKE_KEY_HEX"])
        count = submit(json.load(sys.stdin), key, sys.argv[1])
    except (ValueError, KeyError, TypeError):
        raise SystemExit("submission rejected")
    print(json.dumps({"candidate_count": count}))

if __name__ == "__main__":
    main()
