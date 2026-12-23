"""Second implementation of the frozen GRI calculations, not independent peer review."""
import argparse
import csv
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent

def fixed(value, places=2):
    value = F(value)
    sign = "-" if value < 0 else ""
    scaled = abs(value) * 10 ** places
    quotient, remainder = divmod(scaled.numerator, scaled.denominator)
    quotient += 2 * remainder >= scaled.denominator
    digits = str(quotient).zfill(places + 1)
    return sign + (digits[:-places] + "." + digits[-places:] if places else digits)

def money(cents):
    return F(cents, 100)

def audit(data, published, provenance, intake):
    checked = 0
    failures = []
    def check(label, actual, expected):
        nonlocal checked
        checked += 1
        if actual != expected:
            failures.append({"check": label, "actual": actual, "expected": expected})
    sessions = data["sessions"]
    check("eight distinct evidence IDs", len({r["evidence_id"] for r in sessions}), 8)
    check("eight distinct source blobs", len({r["source_blob_sha"] for r in sessions}), 8)
    check("session count", len(sessions), published["session_count"])
    check("source revision", data["source_commit"], published["source_commit"])
    check("provenance revision", provenance["source_revision"], data["source_commit"])
    pmap = {p["evidence_id"]:p for p in published["sessions"]}
    blobs = {p["evidence_id"]:p for p in provenance["records"]}
    check("provenance row count", len(provenance["records"]), len(sessions))
    check("published row count", len(published["sessions"]), len(sessions))
    prior_close = None
    for s in sessions:
        k = s["evidence_id"]
        ref = pmap[k]
        source = blobs[k]
        check(k+" recorded frozen source SHA",source["retrieved_sha"],s["source_blob_sha"])
        check(k+" current source SHA at observed revision",source["current_sha"],s["source_blob_sha"])
        check(k+" recorded current SHA flag",source["current_match"],True)
        check(k+" recorded frozen SHA flag",source["frozen_match"],True)
        gross = money(s["allocated_receipts_cents"])
        fuel = money(s["reported_fuel_outlay_cents"])
        miles = s["closing_odometer_suffix"] - s["opening_odometer_suffix"]
        check(k+" odometer",miles,s["recorded_miles"])
        check(k+" published miles",miles,ref["recorded_miles"])
        check(k+" time",s["minutes"],ref["reported_minutes"])
        gap = None if prior_close is None else s["opening_odometer_suffix"] - prior_close
        check(k+" gap",gap,ref["odometer_gap_from_previous"])
        check(k+" no overlap",gap is None or gap >= 0,True)
        prior_close = s["closing_odometer_suffix"]
        check(k+" gross",fixed(gross),ref["allocated_receipts_usd"])
        check(k+" fuel outlay",fixed(fuel),ref["reported_fuel_outlay_usd"])
        check(k+" cash less fuel",fixed(gross-fuel),ref["allocated_receipts_less_fuel_outlay_usd"])
        check(k+" gross per mile",fixed(gross/miles,4),ref["allocated_receipts_per_recorded_mile"])
        hr = None if s["minutes"] is None else fixed(gross*60/s["minutes"])
        check(k+" gross per reported hour",hr,ref["allocated_receipts_per_reported_hour"])
        for cost in data["inclusive_cost_cents_per_mile"]:
            check(k+" modeled residual "+str(cost),fixed(gross-money(cost)*miles),ref["inclusive_cost_scenarios_using_allocated_receipts"][str(cost)])
    rows = {s["evidence_id"]:s for s in sessions}
    trial = rows["GRI-ALM-2026-12-23-01"]
    direct = rows["GRI-KAC-2026-12-16-01"]
    rides = data["uber_completed_activity"]
    check("four completed ride sequence",[r["sequence"] for r in rides],[1,2,3,4])
    check("unaccepted offer excluded",data["uber_excluded_offer_cents"],702)
    check("receipt sum", sum(r["receipts_cents"] for r in rides), trial["allocated_receipts_cents"])
    check("single $200 mixed allocation", data["mixed_afternoon_receipts_cents"],{"direct":20000,"lyft":5192,"uber":2203})
    check("afternoon total allocation",sum(data["mixed_afternoon_receipts_cents"].values()),rows["GRI-KAC-2026-12-21-02"]["allocated_receipts_cents"])
    check("overnight subtotal only",rows["GRI-KAC-2026-12-21-01"]["allocated_receipts_cents"],9032)
    def aggregate(rs):
        g = {k: money(sum(r[k+"_cents"] for r in rs)) for k in ("tips","perk")}
        g["perks"] = g.pop("perk")
        g["tolls"] = money(sum(r["toll_reimbursement_cents"] for r in rs))
        g["gross"] = money(sum(r["receipts_cents"] for r in rs))
        g["miles"] = sum((F(r["trip_miles"]) for r in rs),F(0))
        g["seconds"] = sum(r["trip_seconds"] for r in rs)
        g["gross_per_trip_hour"] = g["gross"]*3600/g["seconds"]
        g["gross_per_trip_mile"] = g["gross"]/g["miles"]
        g["ex_tips_tolls_per_trip_hour"] = (g["gross"]-g["tips"]-g["tolls"])*3600/g["seconds"]
        g["base_residual"] = g["gross"]-g["tips"]-g["tolls"]-g["perks"]
        return g
    published_group = published["uber_completed_group_comparison"]
    first,last,all_rides = (aggregate(rs) for rs in (rides[:2],rides[2:],rides))
    for name, group in (("first_two",first),("last_two",last),("all_four",all_rides)):
        for key,val in group.items():
            check(name+" "+key,val if key=="seconds" else fixed(val),published_group[name][key])
    for key in ("gross","gross_per_trip_hour","gross_per_trip_mile","ex_tips_tolls_per_trip_hour"):
        check("last vs first "+key,fixed((last[key]/first[key]-1)*100),published_group["last_vs_first_percent"][key])
    residual_miles = trial["recorded_miles"]-all_rides["miles"]
    residual_seconds = trial["minutes"]*60-all_rides["seconds"]
    check("residual miles",fixed(residual_miles),published_group["recorded_miles_outside_reported_trip_miles"])
    check("residual online seconds",residual_seconds,published_group["online_seconds_outside_reported_trip_seconds"])
    operating = all_rides["gross"]-all_rides["tolls"]
    check("operating receipts ex known tolls",fixed(operating),published_group["operating_receipts_excluding_known_tolls"])
    scenarios=[]
    for cost in data["inclusive_cost_cents_per_mile"]:
        net = operating-money(cost)*trial["recorded_miles"]
        direct_net = money(direct["allocated_receipts_cents"])-money(cost)*direct["recorded_miles"]
        r = published_group["inclusive_cost_scenarios_excluding_known_tolls"][str(cost)]
        d = published["dec16_direct_inclusive_cost_scenarios"][str(cost)]
        check("Uber cost "+str(cost),fixed(net),r["residual_usd"])
        check("Uber hourly "+str(cost),fixed(net*60/trial["minutes"]),r["residual_per_online_hour"])
        check("Direct cost "+str(cost),fixed(direct_net),d["residual_usd"])
        check("Direct hourly "+str(cost),fixed(direct_net*60/direct["minutes"]),d["residual_per_elapsed_hour"])
        scenarios.append({"inclusive_cost_cents_per_mile":cost,"uber_residual_usd":fixed(net),
                          "uber_residual_per_hour_in_assumed_total_minutes":{
                              str(trial["minutes"]+extra):fixed(net*60/(trial["minutes"]+extra))
                              for extra in (0,15,30,60)},
                          "direct_residual_per_reported_elapsed_hour":fixed(direct_net*60/direct["minutes"])})
    # Earlier inputs contain no comparable elapsed-time Lyft-only and Uber-only full-cycle blocks.
    # Never let a template row or missing value promote a claim automatically.
    prospective_rows = list(intake)
    return {
        "classification":"second implementation on same data: computational reproducibility only; not new-data replication, independent review or causal validation",
        "source_revision":data["source_commit"],
        "source_identity_receipt_revision":provenance["current_revision"],
        "checks":{"performed":checked,"passed":checked-len(failures),"failures":failures},
        "frozen_legacy_sessions":len(sessions),
        "prospective_intake_row_count":len(prospective_rows),
        "field_replication_status":"not started in this packet" if not prospective_rows else "rows present; manual scope and quality review required; no automatic claim promotion",
        "baseline_readiness":{"fully_matched_three_channel_blocks":0,"lyft_only_full_cycles":0,
          "uber_only_reported_online_cycles":1,"new_data_replications":0,"independent_reviewer_attestations":0,
          "basis":"prior frozen cohort only; no matched complete three-channel blocks, common time denominator, complete offer series, verified costs or independent safety data"},
        "derived_diagnostics":{"recorded_distance_outside_reported_trip_pct":fixed(residual_miles*100/trial["recorded_miles"]),
          "online_time_outside_reported_trip_duration_pct":fixed(F(residual_seconds*100,trial["minutes"]*60)),
          "uber_zero_modeled_residual_cost_per_mile_ex_known_tolls_usd":fixed(operating/trial["recorded_miles"],4),
          "direct_zero_modeled_residual_cost_per_mile_using_reported_receipts_usd":fixed(money(direct["allocated_receipts_cents"])/direct["recorded_miles"],4),
          "denominator_note":"residual miles/time unallocated, not confirmed unpaid or empty. Direct toll/receipt boundary unknown. Cost break-even excludes labor/opportunity cost and unallocated overhead. Added minutes are synthetic sensitivity inputs, not observations; all mileage and modeled costs held constant."},
        "modeled_cost_and_time_sensitivity":scenarios
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--baseline",type=Path,default=HERE.parent/"2026-12-23")
    ap.add_argument("--output",type=Path)
    args=ap.parse_args()
    load=lambda path:json.loads(path.read_text())
    with (HERE/"prospective-sessions.csv").open(newline="") as f:
        result=audit(load(args.baseline/"inputs.json"),load(args.baseline/"results.json"),
                     load(HERE/"source-verification.json"),csv.DictReader(f))
    out=json.dumps(result,indent=2)+"\n"
    if args.output:
        args.output.write_text(out)
    else:
        print(out,end="")
    return 1 if result["checks"]["failures"] else 0

if __name__=="__main__":
    raise SystemExit(main())
