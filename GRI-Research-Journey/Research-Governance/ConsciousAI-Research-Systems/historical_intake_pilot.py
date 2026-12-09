"""Historical public-record pilot; ephemeral key and database, not live authentication."""
import hashlib, hmac, tempfile, sqlite3, json
from pathlib import Path
from authenticated_intake import submit, canonical
from secrets import token_bytes

def record(day, blob, summary, limitations, streams):
    return dict(record=dict(id=f"GRI-FIELD-202612{day}",title=f"December {day} field closeout",
        date=f"2026-12-{day}",domain="algorithmic_management",claim_type="observation",
        summary=summary,source_type="original_gri",provenance="Founder reported public closeout Git blob "+blob,
        limitations=limitations,review_status="draft",publication_authorized=False),
        streams=streams,hari={"access":"observed","autonomy":"observed"},redacted=True,authorized=True)

records=[
 record("04","001e341f74a4a5f387b8f4822c789ed678702a50","429 miles; gross receipts 284.90 USD; fuel purchases 25 USD; directional friction reported.","Historical screenshots summarized in source, not reexamined; no independent audit or causal inference.",["uber","lyft","keys_ai_connect","infrastructure"]),
 record("07","6e025d7fe6aaa1943f8d18ef80d2a206b2ade19e","Conditional 658 miles; gross receipts 572.05 USD; fuel purchases 36.35 USD; selective platform repositioning.","Opening baseline conditional; timestamp discrepancy; no independent audit or causal inference.",["uber","keys_ai_connect"])]
def main():
    key=token_bytes(32)
    envelope=dict(records=records,signature=hmac.new(key,b"GRI-field-intake-v1\x00"+canonical(records),hashlib.sha256).hexdigest())
    with tempfile.TemporaryDirectory() as tmp:
        db=Path(tmp)/"pilot.sqlite"
        assert submit(envelope,key,db)==2
        assert submit(envelope,key,db)==2
        with sqlite3.connect(db) as conn:
            rows=conn.execute("SELECT routing FROM candidates ORDER BY id").fetchall()
            assert conn.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
        routes=[json.loads(r[0]) for r in rows]
        assert all(not r["publication_authorized"] for r in routes)
        assert all(r["hari"]["contestability"]=="unknown" for r in routes)
        print("Historical pilot: two candidates, replay count unchanged, publication disabled")
if __name__=="__main__":
    main()
