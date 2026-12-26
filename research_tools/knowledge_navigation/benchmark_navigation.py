"""Compare author-designed record routing cases with the existing extractive engine.

Same curated Markdown fixtures, not the full repository or held out model eval.
No network, no original index writes, no answer correctness or assurance conclusion.
"""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import knowledge_navigation as nav

HERE=Path(__file__).resolve().parent
SYSTEMS=nav.REPO/"GRI-Research-Journey/Research-Governance/ConsciousAI-Research-Systems"
sys.path.insert(0,str(SYSTEMS))
import unified_research as baseline

def run():
    catalog=nav.load_catalog()
    manifest=nav.read_json(HERE/"manifest.json")
    nav.require(catalog==nav.build(nav.REPO,manifest),"catalog/source mismatch")
    cases=nav.read_json(HERE/"benchmark_cases.json")
    by_path={r["path"]:r["id"] for r in catalog["records"] if r["role"]!="calculation_register"}
    # Force baseline to exactly the same reviewed subset, avoiding private or extraneous input.
    with TemporaryDirectory() as directory, patch.object(baseline,"OUTPUT",Path(directory)/"index.json"):
        # Do not import external snapshots: build within a transient scoped tree, not the full checkout.
        # Copy only publicly allowlisted Markdown source bytes into the transient benchmark workspace.
        scoped=Path(directory)/"scoped"
        scoped_paths=[]
        for r in catalog["records"]:
            if r["role"]=="calculation_register":continue
            target=scoped/r["path"];target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(nav.safe_file(nav.REPO,r["path"]).read_bytes());scoped_paths.append(target)
        with patch.object(baseline,"candidates",lambda repo: sorted(scoped_paths)):
            index=baseline.build(scoped)
        nav.require(set(d["path"] for d in index["documents"])==set(by_path),"baseline scope divergence")
        baseline.OUTPUT.write_text(json.dumps(index),encoding="utf-8")
        baseline.load_index.cache_clear();baseline.fitted.cache_clear()
        results=[]
        for case in cases["cases"]:
            expected=set(case["expected"])
            old=[by_path[s["path"]] for s in baseline.ask(case["query"])["sources"]]
            new=[r["id"] for r in nav.search(catalog,case["query"],include_companions=False)["results"]]
            def rank(ids):return next((n for n,id in enumerate(ids,1) if id in expected),None)
            results.append({"id":case["id"],"query":case["query"],"expected":case["expected"],"baseline_top5":old,"pilot_top5":new,"baseline_rank":rank(old),"pilot_rank":rank(new)})
        baseline.load_index.cache_clear();baseline.fitted.cache_clear()
        def metrics(key):
            ranks=[r[key] for r in results]
            return {"cases":len(ranks),"top1":sum(x==1 for x in ranks),"top3":sum(x is not None and x<=3 for x in ranks),"top5":sum(x is not None and x<=5 for x in ranks),"mrr_at_5":round(sum(1/x if x else 0 for x in ranks)/len(ranks),4)}
        companions=[]
        for c in cases["companion_cases"]:
            result=nav.search(catalog,c["query"])["results"]
            companions.append({"query":c["query"],"expected":c["expected"],"top5":[r["id"] for r in result],"top1_match":bool(result and result[0]["id"] in c["expected"])})
        sections=[]
        for c in cases["section_cases"]:
            hit=nav.search(catalog,c["query"])["results"]
            first=hit[0] if hit else {}
            sections.append({"query":c["query"],"expected_id":c["expected_id"],"expected_heading":c["expected_heading"],"returned_id":first.get("id"),"returned_heading":first.get("locator"),"match":first.get("id")==c["expected_id"] and first.get("locator")==c["expected_heading"]})
        negative=[]
        for q in cases["negative_cases"]:
            result=nav.search(catalog,q)
            negative.append({"query":q,"status":result["status"],"result_count":len(result["results"])})
        return {"schema_version":1,"scope":cases["scope"],"records_in_baseline":len(index["documents"]),"passages_in_baseline":sum(len(d["passages"]) for d in index["documents"]),"catalog_digest":catalog["catalog_digest"],"baseline_engine_blob":nav.git_blob((SYSTEMS/"unified_research.py").read_bytes()),"baseline":metrics("baseline_rank"),"pilot":metrics("pilot_rank"),"cases":results,"companion_routing":companions,"section_routing":sections,"negative_cases":negative,"limitations":"Constructed by implementer from selected sources and metadata; not held out, preregistered externally, full-repository, user study, factual-answer evaluation, semantic embedding benchmark or production assurance. Baseline retrieves passages; pilot routes to metadata records. No runtime performance claim. Report all misses."}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
