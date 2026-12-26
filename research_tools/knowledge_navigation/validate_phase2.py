"""Frozen developer challenge, original-query retention, and matched-corpus comparison.

No independent reviewer has supplied judgments. Do not tune against this set or
treat a source hit as an answer or validation of a research claim.
"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import knowledge_navigation as nav
import phase2_navigation as phase
from benchmark_navigation import baseline, SYSTEMS

HERE = nav.HERE
CASES_SHA256 = "0f07852d37b5dd5ed879e90169f21957d33bb0b2e48897ed896cf26cbee8aa69"


def rank(ids, expected):
    return next((i for i, id in enumerate(ids, 1) if id in expected), None)


def metrics(ranks):
    return {"n": len(ranks), "top1": sum(r == 1 for r in ranks),
            "top3": sum(r is not None and r <= 3 for r in ranks),
            "top5": sum(r is not None and r <= 5 for r in ranks),
            "mrr_at_5": round(sum(1/r if r else 0 for r in ranks)/len(ranks), 4)}


def run():
    cases_path = HERE / "validation_cases_v2.json"
    nav.require(nav.sha256(cases_path.read_bytes()).hexdigest() == CASES_SHA256,
                "challenge cases changed; version a new evaluation")
    cases = nav.read_json(cases_path)
    old = nav.load_catalog()
    combined = phase.compose()
    by_path = {r["path"]: r["id"] for r in combined["records"]
               if r["role"] != "calculation_register"}
    with TemporaryDirectory() as tmp, patch.object(baseline, "OUTPUT", Path(tmp)/"index.json"):
        scoped = Path(tmp)/"scoped"
        paths = []
        for path in by_path:
            target = scoped/path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(nav.safe_file(nav.REPO, path).read_bytes())
            paths.append(target)
        with patch.object(baseline, "candidates", lambda repo: sorted(paths)):
            index = baseline.build(scoped)
        nav.require(set(d["path"] for d in index["documents"]) == set(by_path),
                    "matched corpus mismatch")
        baseline.OUTPUT.write_text(json.dumps(index), encoding="utf-8")
        baseline.load_index.cache_clear()
        baseline.fitted.cache_clear()
        rows = []
        for c in cases["cases"]:
            q = c["query"]
            b = [by_path[s["path"]] for s in baseline.ask(q)["sources"]]
            o = [r["id"] for r in nav.search(old, q, include_companions=False)["results"]]
            result = phase.search(combined, q, include_companions=False)["results"]
            n = [r["id"] for r in result]
            top = result[0] if result else {}
            section = c.get("expected_heading")
            rows.append({**c, "extractive_top5": b, "original_top5": o, "expanded_top5": n,
                         "extractive_rank": rank(b, c["expected"]),
                         "original_rank": rank(o, c["expected"]),
                         "expanded_rank": rank(n, c["expected"]),
                         "expanded_top1_locator": top.get("locator"),
                         "section_match": (top.get("id") in c["expected"] and
                                           top.get("locator") == section) if section else None})
        baseline.load_index.cache_clear()
        baseline.fitted.cache_clear()
    retention = []
    for c in nav.read_json(HERE/"benchmark_cases.json")["cases"]:
        result = phase.search(combined, c["query"], include_companions=False)["results"]
        ids = [r["id"] for r in result]
        retention.append({"id": c["id"], "expected": c["expected"], "expanded_top5": ids,
                          "expanded_rank": rank(ids, c["expected"])})
    abstention = []
    for c in cases["abstention_cases"]:
        o = nav.search(old, c["query"])["results"]
        n = phase.search(combined, c["query"])["results"]
        abstention.append({**c, "original_returned": [r["id"] for r in o],
                           "expanded_returned": [r["id"] for r in n],
                           "expanded_abstained": not n})
    cohorts = {}
    for cohort in ("original", "extension", "all"):
        subset = [r for r in rows if cohort == "all" or r["cohort"] == cohort]
        cohorts[cohort] = {k: metrics([r[k+"_rank"] for r in subset])
                           for k in ("extractive", "original", "expanded")}
    checks = [r for r in rows if r["section_match"] is not None]
    return {"version": 1, "challenge_sha256": CASES_SHA256,
            "independent_reviewer_judgments": 0,
            "records": len(combined["records"]), "relationships": len(combined["relationships"]),
            "matched_markdown_sources": len(by_path),
            "matched_passages": sum(len(d["passages"]) for d in index["documents"]),
            "catalog_digest": combined["catalog_digest"],
            "baseline_engine_blob": nav.git_blob((SYSTEMS/"unified_research.py").read_bytes()),
            "cohorts": cohorts, "prior_benchmark_retention": metrics([r["expanded_rank"] for r in retention]),
            "section_checks": {"matched": sum(r["section_match"] for r in checks), "n": len(checks)},
            "strict_abstention_checks": {"matched": sum(r["expanded_abstained"] for r in abstention),
                                         "n": len(abstention)},
            "cases": rows, "retention": retention, "abstention": abstention,
            "limitations": "Implementer-designed questions, frozen before first execution; not independent or externally held out. Old catalog is intentionally incomplete on extension cohort; matched comparison is expanded vs extractive over 24 Markdown sources. Source retrieval, not answer accuracy, user study, a complete repository benchmark, or promotion of research assurance. Strict abstention may flag navigational references to unverified current facts, which still must not be reported as current facts."}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False))
