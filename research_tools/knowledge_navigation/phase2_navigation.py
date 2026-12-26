"""Compose the reviewed pilot and an explicit delta without rewriting either source."""
import argparse
import json
import re

import knowledge_navigation as nav

HERE = nav.HERE
# Conservative public navigation boundary: not an identity lookup or contact directory.
IDENTITY_REQUEST = re.compile(
    r"\b(?:confidential|private|anonymous|unnamed)\s+(?:reviewer|participant|client)s?\b"
    r"|\b(?:identity|identities|names?)\s+of\s+(?:the\s+)?(?:reviewer|participant|client)s?\b",
    re.I,
)
NOTICE = nav.NOTICE + " Phase 2 is a bounded, proposed expansion; independent review is pending."


def compose(repo=nav.REPO, extension=None):
    ext = extension if extension is not None else nav.read_json(HERE / "extension_manifest.json")
    nav.require(set(ext) == {"version", "parent_catalog_digest", "delta", "cross_links"}
                and ext["version"] == 1, "invalid extension envelope")
    base = nav.load_catalog()
    nav.require(base["catalog_digest"] == ext["parent_catalog_digest"], "wrong parent catalog")
    nav.require(base == nav.build(repo, nav.read_json(HERE / "manifest.json")),
                "parent source drift")
    delta = nav.build(repo, ext["delta"])
    parent_ids = {r["id"] for r in base["records"]}
    delta_ids = {r["id"] for r in delta["records"]}
    records = base["records"] + delta["records"]
    for key in ("id", "path", "expected_git_blob"):
        nav.require(len({r[key] for r in records}) == len(records), "duplicate combined " + key)
    for edge in ext["cross_links"]:
        nav.require(set(edge) == {"from", "type", "to"} and edge["type"] in nav.RELATIONS
                    and ((edge["from"] in parent_ids and edge["to"] in delta_ids)
                         or (edge["from"] in delta_ids and edge["to"] in parent_ids)),
                    "invalid cross-catalog relationship")
    edges = base["relationships"] + delta["relationships"] + ext["cross_links"]
    nav.require(len({(e["from"], e["type"], e["to"]) for e in edges}) == len(edges),
                "duplicate combined relationship")
    payload = {"schema_version": nav.VERSION, "metadata_only": True,
               "as_of": delta["as_of"], "base_commit": base["base_commit"],
               "extension_commit": delta["base_commit"],
               "parent_catalog_digest": base["catalog_digest"],
               "extension_catalog_digest": delta["catalog_digest"],
               "scope": "Original pilot plus seven allowlisted existing records",
               "notice": NOTICE, "records": records, "relationships": edges}
    return {**payload, "catalog_digest": nav.digest(payload)}


def search(catalog, query, **kwargs):
    result = nav.search(catalog, query, **kwargs)
    if IDENTITY_REQUEST.search(query):
        return {"status": "insufficient_catalog_support", "results": [], "notice": NOTICE}
    return {**result, "notice": NOTICE}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["validate", "search", "resolve", "export"])
    p.add_argument("value", nargs="?")
    args = p.parse_args()
    catalog = compose()
    if args.command == "validate":
        result = {"status": "validated", "records": len(catalog["records"]),
                  "relationships": len(catalog["relationships"]),
                  "catalog_digest": catalog["catalog_digest"], "notice": NOTICE}
    elif args.command == "search":
        result = search(catalog, args.value)
    elif args.command == "resolve":
        result = {**nav.resolve(catalog, args.value), "notice": NOTICE}
    else:
        result = catalog
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
