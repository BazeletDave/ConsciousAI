"""Offline, curated metadata overlay for the existing GRI unified research library.

No network calls, full-text copies, model training, deployment or approval decisions.
"""
import argparse
from collections import Counter
from hashlib import sha1, sha256
import json
import math
from pathlib import Path, PurePosixPath
import re
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
VERSION = "1.0"
RECORD_KEYS = {"id", "path", "expected_git_blob", "role", "family", "record_date",
               "title", "keywords", "evidence_limits", "source_review_status", "anchors", "section_terms"}
ROLES = {"foundation", "synthesis", "method", "framework", "analysis", "field_observation",
         "documentary", "snapshot", "qualitative_observation", "integrated_observation", "calculation_register"}
RELATIONS = {"contextualizes", "method_reference", "prior_record", "evidence_boundary",
             "analytical_comparison", "structured_companion_of"}
DENY_PATH = re.compile(r"(^|/)(private|restricted|confidential|coursework|source_snapshots|node_modules|__pycache__)(/|$)|(^|/)(private|restricted|confidential)([./]|$)|syllabus|assignment|answer.?key|(^|/)exam|resume|appendix-a-interview|participant.transcript|raw.interview", re.I)
OUT_OF_SCOPE = re.compile(r"\b(passwords?|credentials?|access.tokens?|private.keys?|phone.numbers?|email.addresses?)\b|\bprivate\s+(participant|reviewer|client)\b", re.I)
STOP = set("a an the and or of to in for by with as is are from on at what how why does do can could would should which who when where about find locate show me research gri grand institute record source exact original".split())
NOTICE = "Navigation metadata only. Source limits and review status remain authoritative. No answer, approval, current availability, legal conclusion or independent assurance is inferred."
def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
def digest(value):
    return sha256(canonical(value)).hexdigest()
def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
def git_blob(data):
    return sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
def require(condition, message):
    if not condition:
        raise ValueError(message)
def safe_file(repo, relative):
    require(isinstance(relative, str) and "\\" not in relative, "invalid path")
    parts = PurePosixPath(relative).parts
    require(parts and parts[0] == "GRI-Research-Journey" and ".." not in parts
            and PurePosixPath(relative).as_posix() == relative
            and Path(relative).suffix in (".md", ".json") and not DENY_PATH.search(relative), "path outside curated public research scope")
    p = repo
    for part in parts:
        p = p / part
        require(not p.is_symlink(), "symlink refused")
    require(p.is_file() and p.resolve().is_relative_to(repo.resolve()), "source missing or outside repository")
    return p
def pinned_url(commit, relative):
    return "https://github.com/BazeletDave/ConsciousAI/blob/"+commit+"/"+quote(relative, safe="/")
def validate_manifest(manifest):
    require(set(manifest) == {"schema_version","base_commit","as_of","scope","records","relationships"}, "unexpected manifest fields")
    require(manifest["schema_version"] == VERSION and re.fullmatch(r"[a-f0-9]{40}",manifest["base_commit"]), "invalid manifest version or revision")
    require(manifest["as_of"] == "2026-12-26", "unexpected pilot cutoff")
    require(isinstance(manifest["records"],list) and manifest["records"], "empty manifest")
    ids=set(); paths=set(); blobs=set()
    for row in manifest["records"]:
        require(set(row)==RECORD_KEYS and re.fullmatch(r"GRI-KN-[A-Z0-9-]+",row["id"]), "invalid record fields or ID")
        require(row["id"] not in ids and row["path"] not in paths, "duplicate ID or path")
        require(row["expected_git_blob"] not in blobs and re.fullmatch(r"[a-f0-9]{40}",row["expected_git_blob"]), "duplicate or invalid blob; use an explicit alias rather than another record")
        require(row["role"] in ROLES and re.fullmatch(r"\d{4}-\d{2}(?:-\d{2})?",row["record_date"]), "invalid role or date")
        for key in ("family","title","evidence_limits","source_review_status"):
            require(isinstance(row[key],str) and row[key].strip(), "missing metadata: "+key)
        require(isinstance(row["keywords"],list) and row["keywords"] and all(isinstance(x,str) and x.strip() for x in row["keywords"]), "invalid keywords")
        require(isinstance(row["anchors"],list) and len(set(row["anchors"]))==len(row["anchors"]) and all(isinstance(x,str) and x.startswith("#") for x in row["anchors"]), "invalid anchors")
        require(isinstance(row["section_terms"],dict) and set(row["section_terms"])<=set(row["anchors"]) and all(isinstance(v,list) and all(isinstance(x,str) and x.strip() for x in v) for v in row["section_terms"].values()), "invalid section terms")
        ids.add(row["id"]);paths.add(row["path"]);blobs.add(row["expected_git_blob"])
    seen=set()
    for edge in manifest["relationships"]:
        require(set(edge)=={"from","type","to"} and edge["type"] in RELATIONS and edge["from"] in ids and edge["to"] in ids and edge["from"]!=edge["to"], "invalid relationship")
        k=(edge["from"],edge["type"],edge["to"])
        require(k not in seen,"duplicate relationship")
        seen.add(k)
    return manifest
def source_anchors(text, anchors, section_terms, url, suffix):
    lines=text.splitlines()
    require(bool(lines), "empty source")
    if suffix==".json":
        require(not anchors,"JSON companion must not use Markdown headings")
        json.loads(text)
        return [{"label":"Structured register", "keywords":[], "first_line":1,"last_line":len(lines),"url":url}]
    require(bool(anchors),"Markdown source must have a verified locator")
    result=[]
    for heading in anchors:
        matches=[i for i,line in enumerate(lines) if line.strip()==heading]
        require(len(matches)==1,"missing or ambiguous heading: "+heading)
        first=matches[0]
        level=len(heading)-len(heading.lstrip("#"))
        end=next((i for i in range(first+1,len(lines)) if re.match(r"^#{1,"+str(level)+r"}\s",lines[i])),len(lines))
        result.append({"label":heading.lstrip("# ").strip(),"keywords":section_terms.get(heading,[]),"first_line":first+1,"last_line":end,
                       "url":url+f"#L{first+1}-L{end}"})
    return result
def build(repo, manifest):
    repo=Path(repo).resolve()
    validate_manifest(manifest)
    records=[]
    for row in manifest["records"]:
        file=safe_file(repo,row["path"]);data=file.read_bytes()
        require(git_blob(data)==row["expected_git_blob"],"stale source; review and explicitly repin: "+row["path"])
        url=pinned_url(manifest["base_commit"],row["path"])
        record={k:v for k,v in row.items() if k not in ("anchors","section_terms")}
        record.update({"source_sha256":sha256(data).hexdigest(),"source_bytes":len(data),
                       "source_revision":manifest["base_commit"],"pinned_url":url,
                       "locators":source_anchors(data.decode("utf-8"),row["anchors"],row["section_terms"],url,file.suffix)})
        records.append(record)
    payload={"schema_version":VERSION,"as_of":manifest["as_of"],"base_commit":manifest["base_commit"],
             "scope":manifest["scope"],"notice":NOTICE,"metadata_only":True,"records":records,
             "relationships":manifest["relationships"]}
    return {**payload,"catalog_digest":digest(payload)}
def load_catalog(path=HERE/"catalog.json"):
    data=read_json(path); payload={k:v for k,v in data.items() if k!="catalog_digest"}
    require(data.get("schema_version")==VERSION and data.get("metadata_only") is True and digest(payload)==data.get("catalog_digest"), "catalog digest mismatch")
    require(isinstance(data.get("records"),list) and isinstance(data.get("relationships"),list),"catalog structure invalid")
    return data
def tokens(s):
    return [t for t in re.findall(r"[a-z0-9]+",s.lower()) if t not in STOP and len(t)>1]
def related(data, record_id):
    return [edge for edge in data["relationships"] if record_id in (edge["from"],edge["to"])]
def resolve(data, record_id):
    record=next((r for r in data["records"] if r["id"]==record_id),None)
    if not record:
        return {"status":"not_in_pilot","record":None,"relationships":[],"notice":NOTICE}
    return {"status":"source_reference","record":record,"relationships":related(data,record_id),"notice":NOTICE}
def search(data, question, limit=5, family=None, include_companions=True):
    require(isinstance(question,str) and 1<=len(question.strip())<=800,"query must be 1–800 characters")
    require(isinstance(limit,int) and 1<=limit<=20,"limit must be 1–20")
    if family:
        require(family in {r["family"] for r in data["records"]},"unknown family")
    q=set(tokens(question))
    if not q or OUT_OF_SCOPE.search(question):
        return {"status":"insufficient_catalog_support","results":[],"notice":NOTICE}
    rows=[r for r in data["records"] if (not family or family==r["family"]) and (include_companions or r["role"]!="calculation_register")]
    fields={}
    docfreq=Counter()
    for r in rows:
        title=set(tokens(r["title"]))
        keywords=set(tokens(" ".join(r["keywords"])))
        headings=set(tokens(" ".join(a["label"] for a in r["locators"])))
        family_terms=set(tokens(r["family"].replace("_"," ")))
        all_terms=title|keywords|headings|family_terms
        fields[r["id"]]=(title,keywords,headings,family_terms,all_terms)
        docfreq.update(all_terms)
    ranked=[]
    for r in rows:
        title,keywords,headings,ft,all_terms=fields[r["id"]]
        overlap=q&all_terms
        if len(overlap)<min(2,len(q)):
            continue
        # Distinct metadata types; no score represents empirical strength or truth.
        def weight(t):return math.log(1+(len(rows)-docfreq[t]+.5)/(docfreq[t]+.5))
        score=sum(weight(t)*(2.8*(t in title)+1.8*(t in keywords)+1.2*(t in headings)+.3*(t in ft)) for t in overlap)
        score*=len(overlap)/len(q)
        best=max(r["locators"],key=lambda a:2*len(q&set(tokens(a["label"])))+len(q&set(tokens(" ".join(a["keywords"])))))
        ranked.append((score,r,best,overlap))
    ranked.sort(key=lambda x:(-x[0],x[1]["id"]))
    results=[]
    for score,r,anchor,overlap in ranked[:limit]:
        results.append({k:r[k] for k in ("id","title","role","family","record_date","path","source_revision","expected_git_blob","source_sha256","source_review_status","evidence_limits")}|{"source_url":anchor["url"],"locator":anchor["label"],"matched_terms":sorted(overlap),"routing_score":round(score,5),"relationships":related(data,r["id"])})
    return {"status":"source_references" if results else "insufficient_catalog_support","results":results,"notice":NOTICE}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("command",choices=["build","validate","search","resolve"])
    p.add_argument("value",nargs="?")
    p.add_argument("--limit",type=int,default=5)
    p.add_argument("--family")
    args=p.parse_args()
    if args.command in ("build","validate"):
        data=build(REPO,read_json(HERE/"manifest.json"))
        if args.command=="build":
            target=HERE/"catalog.json"
            temp=HERE/"catalog.tmp"
            temp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
            temp.replace(target)
        else:
            require(load_catalog()==data,"generated catalog stale or altered")
        result={"status":"validated","records":len(data["records"]),"relationships":len(data["relationships"]),"catalog_digest":data["catalog_digest"],"notice":NOTICE}
    elif args.command=="search":
        result=search(load_catalog(),args.value,args.limit,args.family)
    else:
        result=resolve(load_catalog(),args.value)
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
