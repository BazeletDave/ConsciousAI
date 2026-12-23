#!/usr/bin/env python3
"""Offline descriptive reconciliation. Does not collect data or infer causality."""
import argparse
import copy
import hashlib
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

D = Decimal

def require(ok, message):
    if not ok:
        raise ValueError(message)

def fmt(x, places="0.01"):
    return str(D(x).quantize(D(places), rounding=ROUND_HALF_UP))

def dollars(cents):
    return D(cents) / 100

def int_nonnegative(x):
    return type(x) is int and x >= 0

def calculate(data):
    sessions = data["sessions"]
    require(len(sessions) == 8, "frozen cohort must contain exactly eight sessions")
    require(len({s["evidence_id"] for s in sessions}) == len(sessions), "duplicate evidence ID")
    require(len({s["source_blob_sha"] for s in sessions}) == len(sessions), "duplicate source blob")
    by_id = {s["evidence_id"]: s for s in sessions}
    rows = []
    previous = None
    for s in sessions:
        for k in ("allocated_receipts_cents", "reported_fuel_outlay_cents", "opening_odometer_suffix", "closing_odometer_suffix", "recorded_miles"):
            require(int_nonnegative(s[k]), f"invalid {k}")
        miles = s["recorded_miles"]
        require(miles > 0 and miles == s["closing_odometer_suffix"] - s["opening_odometer_suffix"], "distance mismatch")
        if previous is not None:
            require(s["opening_odometer_suffix"] >= previous["closing_odometer_suffix"], "overlapping mileage")
            gap = s["opening_odometer_suffix"] - previous["closing_odometer_suffix"]
        else:
            gap = None
        previous = s
        minutes = s["minutes"]
        require(minutes is None or (type(minutes) is int and minutes > 0), "invalid time")
        require((minutes is None) == (s["time_status"] == "unknown"), "time status mismatch")
        receipts = dollars(s["allocated_receipts_cents"])
        fuel = dollars(s["reported_fuel_outlay_cents"])
        # These are reported/allocated receipts, not recognized accrued earnings.
        row = {
            "evidence_id": s["evidence_id"], "channel": s["channel"],
            "receipt_scope": s["receipt_scope"], "distance_status": s["distance_status"],
            "time_status": s["time_status"], "time_basis": s["time_basis"],
            "recorded_miles": miles, "reported_minutes": minutes,
            "odometer_gap_from_previous": gap,
            "allocated_receipts_usd": fmt(receipts),
            "reported_fuel_outlay_usd": fmt(fuel),
            "allocated_receipts_less_fuel_outlay_usd": fmt(receipts-fuel),
            "allocated_receipts_per_recorded_mile": fmt(receipts/miles, "0.0001"),
            "allocated_receipts_per_reported_hour": fmt(receipts*60/minutes) if minutes else None,
            "inclusive_cost_scenarios_using_allocated_receipts": {
                str(c): fmt(receipts - dollars(c)*miles) for c in data["inclusive_cost_cents_per_mile"]
            },
        }
        rows.append(row)
    mixed = data["mixed_afternoon_receipts_cents"]
    require(mixed == {"direct": 20000, "lyft": 5192, "uber": 2203}, "mixed allocation changed")
    require(sum(mixed.values()) == by_id["GRI-KAC-2026-12-21-02"]["allocated_receipts_cents"], "mixed allocation mismatch")
    require(by_id["GRI-KAC-2026-12-21-01"]["allocated_receipts_cents"] == 9032, "overnight receipt duplication/correction required")
    trial = by_id["GRI-ALM-2026-12-23-01"]
    rides = data["uber_completed_activity"]
    require([r["sequence"] for r in rides] == [1,2,3,4], "completed transaction identity/order mismatch")
    for r in rides:
        for k in ("receipts_cents", "tips_cents", "toll_reimbursement_cents", "perk_cents"):
            require(int_nonnegative(r[k]), f"invalid ride {k}")
        require(D(r["trip_miles"]) > 0 and type(r["trip_seconds"]) is int and r["trip_seconds"] > 0, "invalid trip exposure")
        require(r["receipts_cents"] >= r["tips_cents"]+r["toll_reimbursement_cents"]+r["perk_cents"], "negative base")
    require(sum(r["receipts_cents"] for r in rides) == trial["allocated_receipts_cents"], "Uber completed subtotal mismatch")
    require(data["uber_excluded_offer_cents"] == 702, "excluded offer boundary changed")
    def group(rs):
        gross = dollars(sum(r["receipts_cents"] for r in rs))
        tips = dollars(sum(r["tips_cents"] for r in rs))
        tolls = dollars(sum(r["toll_reimbursement_cents"] for r in rs))
        perks = dollars(sum(r["perk_cents"] for r in rs))
        miles = sum(D(r["trip_miles"]) for r in rs)
        sec = sum(r["trip_seconds"] for r in rs)
        adjusted = gross-tips-tolls
        return {"gross":gross,"tips":tips,"tolls":tolls,"perks":perks,"miles":miles,"seconds":sec,
                "gross_per_trip_hour":gross*3600/sec,"gross_per_trip_mile":gross/miles,
                "ex_tips_tolls_per_trip_hour":adjusted*3600/sec,"base_residual":adjusted-perks}
    a,b,all_rides=group(rides[:2]),group(rides[2:]),group(rides)
    def public(g):
        return {k:(v if k=="seconds" else fmt(v)) for k,v in g.items()}
    pct = {k:fmt((b[k]/a[k]-1)*100) for k in ("gross","gross_per_trip_hour","gross_per_trip_mile","ex_tips_tolls_per_trip_hour")}
    require(trial["recorded_miles"] >= all_rides["miles"] and trial["minutes"]*60 >= all_rides["seconds"], "trip exposure exceeds recorded interval")
    operating = all_rides["gross"]-all_rides["tolls"]
    adjusted_scenarios = {}
    for c in data["inclusive_cost_cents_per_mile"]:
        residual=operating-dollars(c)*trial["recorded_miles"]
        adjusted_scenarios[str(c)]={"residual_usd":fmt(residual),"residual_per_online_hour":fmt(residual*60/trial["minutes"])}
    direct=by_id["GRI-KAC-2026-12-16-01"]
    direct_gross=dollars(direct["allocated_receipts_cents"])
    direct_scenarios={}
    for c in data["inclusive_cost_cents_per_mile"]:
        v=direct_gross-dollars(c)*direct["recorded_miles"]
        direct_scenarios[str(c)]={"residual_usd":fmt(v),"residual_per_elapsed_hour":fmt(v*60/direct["minutes"])}
    return {"source_commit":data["source_commit"],"session_count":len(rows),
            "sessions":rows,
            "cohort_total_withheld":"differing time, receipt, channel and mileage boundaries; not a cumulative financial ledger",
            "uber_completed_group_comparison":{"first_two":public(a),"last_two":public(b),"all_four":public(all_rides),"last_vs_first_percent":pct,
                "recorded_miles_outside_reported_trip_miles":fmt(D(trial["recorded_miles"])-all_rides["miles"]),
                "online_seconds_outside_reported_trip_seconds":trial["minutes"]*60-all_rides["seconds"],
                "operating_receipts_excluding_known_tolls":fmt(operating),
                "inclusive_cost_scenarios_excluding_known_tolls":adjusted_scenarios},
            "dec16_direct_inclusive_cost_scenarios":direct_scenarios,
            "classification":"descriptive computation, not mechanism attribution, verified costs or independent assurance"}

def verify_sources(data, root):
    for s in data["sessions"]:
        raw=(root / s["source_path"]).read_bytes()
        actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\x00"+raw).hexdigest()
        require(actual == s["source_blob_sha"], f"source blob mismatch: {s['source_path']}")

def self_test(data):
    ans = calculate(data)
    assert ans["session_count"] == 8
    assert ans["sessions"][1]["allocated_receipts_per_reported_hour"] is None
    assert ans["sessions"][5]["allocated_receipts_per_reported_hour"] is None
    assert ans["sessions"][6]["allocated_receipts_per_reported_hour"] is None
    assert ans["sessions"][2]["odometer_gap_from_previous"] == 56
    assert ans["sessions"][3]["odometer_gap_from_previous"] == 18
    assert ans["sessions"][4]["odometer_gap_from_previous"] == 3
    g = ans["uber_completed_group_comparison"]
    assert g["all_four"]["gross"] == "43.64" and g["all_four"]["base_residual"] == "36.48"
    assert g["last_vs_first_percent"]["gross"] == "-67.11"
    assert g["last_vs_first_percent"]["gross_per_trip_hour"] == "-18.91"
    assert g["last_vs_first_percent"]["gross_per_trip_mile"] == "54.09"
    assert g["last_vs_first_percent"]["ex_tips_tolls_per_trip_hour"] == "-3.51"
    assert g["inclusive_cost_scenarios_excluding_known_tolls"]["40"]["residual_per_online_hour"] == "8.26"
    assert ans["dec16_direct_inclusive_cost_scenarios"]["40"]["residual_per_elapsed_hour"] == "13.05"
    for change in ("duplicate", "distance", "time", "duplicated_payment", "offer_as_receipt", "trip_duplicate"):
        x=copy.deepcopy(data)
        if change=="duplicate": x["sessions"][1]["evidence_id"]=x["sessions"][0]["evidence_id"]
        if change=="distance": x["sessions"][1]["recorded_miles"]+=1
        if change=="time": x["sessions"][1]["minutes"]=511
        if change=="duplicated_payment": x["sessions"][4]["allocated_receipts_cents"]+=20000
        if change=="offer_as_receipt": x["sessions"][7]["allocated_receipts_cents"]+=702
        if change=="trip_duplicate": x["uber_completed_activity"][3]["sequence"]=3
        try: calculate(x)
        except ValueError: continue
        raise AssertionError(f"did not reject {change}")
    return 6

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=Path(__file__).with_name("inputs.json"))
    p.add_argument("--output",type=Path)
    p.add_argument("--check-source-root",type=Path,help="repository tree containing the frozen source blobs")
    p.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    data=json.loads(args.input.read_text(encoding="utf-8"))
    if args.check_source_root: verify_sources(data,args.check_source_root)
    if args.self_test:
        count=self_test(data)
        import sys
        print(f"Self-test passed: expected outputs and {count} invalid fixture mutations; not independent assurance.",file=sys.stderr)
    result=json.dumps(calculate(data),indent=2,ensure_ascii=False)+"\n"
    if args.output: args.output.write_text(result,encoding="utf-8")
    else: print(result,end="")
if __name__=="__main__":
    main()
