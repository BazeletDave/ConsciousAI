"""Offline field routing adapter; no publication, network or chat access.
Run with python field_intake.py < authorized_redacted_records.json
Run embedded synthetic checks with python field_intake.py --self-test.
"""
import json
import hashlib
import sqlite3
import sys
from research_intake import validate

ROUTES = {
    "uber": ("algorithmic_management", "uber_lyft"),
    "lyft": ("algorithmic_management", "uber_lyft"),
    "keys_ai_connect": ("mobility", "keys_ai_connect"),
    "autonomous_mobility": ("mobility", "autonomous_mobility"),
    "infrastructure": ("mobility", "infrastructure_resilience"),
    "digital_platform": ("algorithmic_management", "digital_visibility"),
    "cybersecurity": ("cybersecurity", "institutional_assurance"),
    "agentic_ai": ("ai_governance", "agentic_governance"),
}
DIMENSIONS = {"access", "autonomy", "contestability", "redundancy", "recoverability"}

def route(records):
    if not isinstance(records, list):
        raise ValueError("expected list")
    seen = set()
    output = []
    for item in records:
        if not isinstance(item, dict) or set(item) != {"record", "streams", "hari", "redacted", "authorized"}:
            raise ValueError("invalid envelope")
        if item["redacted"] is not True or item["authorized"] is not True:
            raise ValueError("authorized redacted input required")
        record = validate(item["record"])
        if record["review_status"] != "draft" or record["publication_authorized"] is not False:
            raise ValueError("draft candidates only")
        if record["id"] in seen:
            raise ValueError("duplicate evidence ID")
        seen.add(record["id"])
        streams = item["streams"]
        if not isinstance(streams, list) or not streams or any(not isinstance(s, str) or s not in ROUTES for s in streams):
            raise ValueError("invalid streams")
        if record["domain"] not in {ROUTES[s][0] for s in streams}:
            raise ValueError("primary domain mismatch")
        hari = item["hari"]
        if not isinstance(hari, dict) or not set(hari) <= DIMENSIONS:
            raise ValueError("invalid HARI dimensions")
        if any(not isinstance(v, str) or v not in {"observed", "unknown", "not_applicable"} for v in hari.values()):
            raise ValueError("invalid HARI status")
        output.append({"evidence_id": record["id"], "routes": sorted({ROUTES[s][1] for s in streams}),
                       "hari": {d: hari.get(d, "unknown") for d in sorted(DIMENSIONS)},
                       "status": "research_candidate", "publication_authorized": False})
    return sorted(output, key=lambda x: x["evidence_id"])

def reconcile(records, database):
    """Persist only candidate references and digests in an authorized local store."""
    routed = route(records)
    by_id = {item["record"]["id"]: item for item in records}
    with sqlite3.connect(database) as db:
        db.execute("CREATE TABLE IF NOT EXISTS candidates (id TEXT PRIMARY KEY, digest TEXT NOT NULL, routing TEXT NOT NULL)")
        db.execute("BEGIN IMMEDIATE")
        for entry in routed:
            key = entry["evidence_id"]
            payload = dict(by_id[key])
            payload["streams"] = sorted(set(payload["streams"]))
            payload["hari"] = entry["hari"]
            digest = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()
            prior = db.execute("SELECT digest FROM candidates WHERE id=?", (key,)).fetchone()
            if prior and prior[0] != digest:
                raise ValueError("conflicting evidence ID: " + key)
            if not prior:
                db.execute("INSERT INTO candidates VALUES (?, ?, ?)", (key, digest, json.dumps(entry, sort_keys=True)))
        return db.execute("SELECT COUNT(*) FROM candidates").fetchone()[0]

def self_test():
    r = dict(id="GRI-TEST-001", title="Synthetic", date="2026-12-08",
             domain="mobility", claim_type="observation", summary="Synthetic only",
             source_type="original_gri", provenance="Synthetic", limitations="Not evidence",
             review_status="draft", publication_authorized=False)
    e = dict(record=r, streams=["keys_ai_connect", "uber"], hari={"access":"observed"},
             redacted=True, authorized=True)
    assert route([e])[0]["routes"] == ["keys_ai_connect", "uber_lyft"]
    assert route([e])[0]["hari"]["autonomy"] == "unknown"
    for bad in ([e,e], [dict(e, authorized=False)], [dict(e, hari={"access":1})],
                [dict(e, record=dict(r, publication_authorized=True))]):
        try:
            route(bad)
        except ValueError:
            continue
        raise AssertionError("invalid input accepted")
    from tempfile import TemporaryDirectory
    from pathlib import Path
    with TemporaryDirectory() as tmp:
        db = Path(tmp) / "candidate.sqlite"
        assert reconcile([e], db) == 1
        assert reconcile([e], db) == 1
        try:
            reconcile([dict(e, record=dict(r, summary="Changed"))], db)
        except ValueError:
            pass
        else:
            raise AssertionError("conflict accepted")
        assert reconcile([e], db) == 1
    print("Synthetic checks passed")

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif len(sys.argv) == 3 and sys.argv[1] == "--store":
        print(json.dumps({"candidate_count": reconcile(json.load(sys.stdin), sys.argv[2])}))
    elif not sys.argv[1:]:
        print(json.dumps(route(json.load(sys.stdin)), sort_keys=True, indent=2))
    else:
        raise SystemExit("unsupported arguments")
