# GRI portable institutional knowledge | Preservation and navigation pilot

**Grand Research Institute | Founder directed institutional infrastructure | December 26, 2026**

**Status:** Additive, offline research navigation prototype for independent review. Not a new research program, certified audit, independent research review, published new empirical finding, external integration, model training, or production change.

Start here: [source locked catalog](catalog.json) · [curated metadata manifest](manifest.json) · [reproducible benchmark](benchmark_results.json) · [repository inventory baseline](inventory_baseline.json).

## 1. Mandate

Preserve the existing repository, research, historical versions, URLs, intentional source mirrors, confidential review classifications and intellectual property boundaries. Improve the ability of authorized readers to discover the relevant record, exact revision, section and qualification. Generalized founder reported review feedback motivates this pilot; no confidential reviewer identities, affiliations, findings or attestations are published or independently established by it.

The [Master Research Portfolio](../../GRI-Research-Journey/Grand-Research-Institute-Research-Portfolio/README.md) remains the canonical human navigation index. The existing [ConsciousAI research systems](../../GRI-Research-Journey/Research-Governance/ConsciousAI-Research-Systems/README.md) already integrate a unified extractive library and [transparency graph](../../GRI-Research-Journey/Research-Governance/ConsciousAI-Research-Systems/Transparency-Graph.md). This pilot is an opt-in metadata and source routing overlay paired with that library, not a replacement corpus, parallel collector, new service or change to dashboard APIs. The existing approval registry, research files, readmes, collector schedules and production deployments remain untouched. A link from the canonical portfolio and adapters to the existing library may be proposed separately after this pilot is reviewed.

The fixed Git base commit is `e6958890103e98a1910eb1fd1d26af88d16b0937`. [Tree inspection](inventory_baseline.json): 904 tracked blob paths, 98 directory entries, 893 distinct Git blob objects, 11 groups with identical object identity. Integrated Research Journey: 135 blob paths including 110 Markdown paths; its index is 283,651 bytes. These are path/byte measurements, not research study counts, semantic duplicate detection, evidence of waste, or an audit of every file. Some repeated blobs are deliberate reproduction mirrors. No deletion, relocation, rewriting or historical URL change is proposed.

## 2. One knowledge architecture, different entry points

| Layer | Pilot role |
|---|---|
| Original Git research | Authoritative content at a pinned revision; no source files copied into the overlay, no archive consolidation |
| Canonical research portfolio | Established human entry point remains unchanged |
| Curated metadata overlay | Persistent record identifier, family, date, role, source blob, SHA-256, pinned URL/line range, evidence limits, contextual links |
| Existing extractive library | Passage-level retrieval; baseline remains unmodified |
| Future application adapter | Optional read-only metadata interchange; no rights escalation, external service deployment or training authorization |

The 18 explicitly allowlisted records include 17 Markdown sources and one JSON companion. There are 25 typed relationships and locators verified against the actual source bytes. Each path is cataloged once; a prior snapshot is linked, not added to current cumulative counts. The calculation companion is tagged as such, not counted as another observation. Distinct revisions and observations must remain distinct even if their topics overlap. A relationship is navigational or analytical, never a finding of causation or approval. Human-readable evidence limits and review status accompany each result.

### Example navigation routes

| Reader question | Record ID |
|---|---|
| What is the philosophical foundation? | GRI-KN-FOUNDATION |
| What is the visibility study's protocol? | GRI-KN-DIGITAL-METHOD |
| Which early Cybercab counter snapshot is authoritative for that time? | GRI-KN-CYB-BASE |
| Which record identifies G20 historical metric reconciliation limits? | GRI-KN-G20-BENCH |
| Where are the December 26 consumer mobility, subscription, asset recovery and delivery observations? | GRI-KN-CYB-DEC26 |
| Where are the associated calculations and nulls? | GRI-KN-CYB-DEC26-DATA |
| What is the original reported Miami passenger observation? | GRI-KN-MIAMI-20261224 |
| Where are the contractual ownership and remedy boundaries? | GRI-KN-OWNERSHIP |
| How does independent safety/rights assurance relate to shared value? | GRI-KN-SHARED-VALUE |

The same catalog supports legacy and future human interfaces through ordinary JSON. It does not store raw social comments, private analytics, reviewer evidence, client identities, proprietary source material, complete source text, credentials or recordings. Publicly accessible source references do not establish permission for unrestricted reuse or training. Any future phone, wearable, AI assistant, robot or other adapter must preserve source, version, effective authorization, confidentiality, rights, remedy and operation limits; no device integration is claimed.

## 3. Reproduce locally, offline

Run from the repository root with Python 3.11 or later, no third-party packages:

```bash
python research_tools/knowledge_navigation/knowledge_navigation.py validate
python research_tools/knowledge_navigation/knowledge_navigation.py search "Cybercab repossession tow truck Ford patent"
python research_tools/knowledge_navigation/knowledge_navigation.py resolve GRI-KN-CYB-DEC26
python research_tools/knowledge_navigation/knowledge_navigation.py search "Cybercab Facebook views" --family cybercab_engagement
python research_tools/knowledge_navigation/benchmark_navigation.py
python -m unittest discover -s research_tools/knowledge_navigation -p 'test_*.py' -v
```

The CLI routes to sources and exact locators; it does not answer the question or infer that a claim is true. It supports portable metadata-only operation from the JSON catalog without requiring an inference model or network access. `validate` requires local source bytes and checks the curated manifest, expected Git blob identity, SHA-256, locators, relationship endpoints and deterministic digest. `build` writes only the derived catalog in this directory. A stale or altered source blocks reproduction of this snapshot; do not silently retag it. Review the exact changed source and create a new versioned manifest/catalog retaining the historical source reference. The digest checks consistency, not signature-based independent custody or tamper proof authentication.

For reviewers using a full Git clone, compare precise commit IDs from Git history:

```bash
python research_tools/knowledge_navigation/audit_repository.py <base-commit-sha> <pilot-head-commit-sha>
```

This compares all old paths, file modes and object IDs without modifying the working tree, reports additions, changes and removals, and fails if an existing path differs. The additive-only gate is for **this pilot**, not a prohibition on future authorized evidence corrections. The separate pull-request CI proposal checks this curated catalog and unit tests only, with read-only repository permissions; it does not alter the existing library or deploy anything. Hosted workflow execution must be confirmed separately.

## 4. Initial validation

Author-designed record routing queries were defined before the first benchmark execution; the same 17 source Markdown files were used for both systems (576 baseline extractive passages; companion JSON evaluated separately). Baseline is the original checked-in unified library code, with only the corpus and temporary output path restricted. The comparison tests source navigation, not generated answers.

| Measure | Existing extractive baseline | Curated metadata overlay |
|---|---:|---:|
| Correct intended record at rank 1 | 8/16 | 16/16 |
| Correct intended record in first 3 | 13/16 | 16/16 |
| Correct intended record in first 5 | 15/16 | 16/16 |
| Mean reciprocal rank at 5 | 0.6771 | 1.0000 |

All misses and ranked sets are retained in the [benchmark result](benchmark_results.json). Separate developer-designed section checks for older adult access, recurring subscription, recovery and delivery route to their intended headings (4/4); one structured companion check returns its intended reference; two out-of-scope/unknown queries return no source. Nineteen local unit tests passed, including reproducible build/benchmark, duplicate ID/blob rejection, source drift, locator validity, unsafe paths/symlinks, missing/unsupported relationships, altered catalog, preservation comparison and scoped abstention.

These results are deliberately bounded: queries and keywords were authored by the same implementer, are not independent held-out evaluations, and the overlay intentionally uses curated metadata while the original library retrieves passages. This is not a full-repository performance comparison, semantic embedding comparison, validated knowledge graph, evidence that social effects occurred, production reliability, accuracy of legal claims or independent assurance. A broader test needs questions from independent readers, preregistered expected sources and relevant qualifications, matched corpus, withheld query set, human navigation time and correctness review. Preserve misses and ambiguous questions.

## 5. Intake rules and next review gate

Before proposing any new evidence addition, identify the existing study and authoritative source, distinguish genuinely new evidence from interpretation and prior cumulative snapshots, and assign or reuse a record ID intentionally. Record the source revision, content hash, observation or publication date precision, evidence role, limitations, relationships, permissions and review scope. Never reuse an ID for an unrelated research asset. Historical versions remain traceable. A revised source or later snapshot receives explicit version or prior-record linkage; do not silently replace old citations. If index metadata changes, separately audit source bytes and update the benchmark; do not promote assurance without authorized documented evidence.

Acceptance requirements for this pilot: zero removals or modifications of existing files; source-locked records and valid links; no private evidence or reviewer identities; explicit refusal outside scope; reproducible tests; independent review of source classification, retrieval relevance, access boundaries and post-review integration. Evaluate future source intake for overlapping claims, not by blindly deleting similar text.

The next phase, only after review, should extend the **same** metadata model to other existing streams with staged coverage; engage independent readers to supply queries and verify correct source and qualification; connect the existing portfolio and unified library to the reviewed overlay through an explicit optional adapter. The existing corpus and original studies remain authoritative. No broader indexing of private records, automated publication, deployment, ingestion, API access or training is authorized by this pilot.

## 6. Scholarly and technical lineage

* Wilkinson et al. (2016), [The FAIR Guiding Principles for scientific data management and stewardship](https://doi.org/10.1038/sdata.2016.18), *Scientific Data*, informs portable and discoverable metadata without unrestricted disclosure. The pilot does not claim FAIR certification.
* Liu et al. (2024), [Lost in the Middle: How Language Models Use Long Contexts](https://doi.org/10.1162/tacl_a_00638), *Transactions of the Association for Computational Linguistics*, motivates testing retrieval rather than assuming longer contexts always yield better answers. This pilot is not a replication of their language model experiment.
* W3C (2013), [PROV-O Recommendation](https://www.w3.org/TR/2013/REC-prov-o-20130430/), guides explicit provenance and typed relationships. The current simple JSON representation is not a claim of RDF/PROV conformance or full ontology interoperability.
* Brady, McLoughlin, Doan and Crockett (2021), [How social learning amplifies moral outrage expression in online social networks](https://doi.org/10.1126/sciadv.abe5641), *Science Advances*, Yale-affiliated work, contextualizes the visibility study through reinforcement and social learning; it does not validate GRI's selected comments or establish the mechanism behind their distribution. [Yale's 2025 research communication on engagement and misinformation corrections](https://news.yale.edu/2025/09/25/flagging-misinformation-social-media-reduces-engagement-study-finds) supports treating timing, information correction and engagement as distinct. No university or reviewer endorsement implied.
* [One Stage Before](../../GRI-Research-Journey/2026-Global-Research-Synthesis/ONE_STAGE_BEFORE.md), [GRI institutional knowledge milestone](../../GRI-Research-Journey/Integrated-Research-Journey/2026-11-25-ai-paradox-agentic-institutional-knowledge-milestone.md), [application-neutral assurance architecture](../../GRI-Research-Journey/Research-Governance/Tiger-Legacy/APPLICATION-NEUTRAL-ARCHITECTURE.md) and the [confidential verification policy](../../GRI-Research-Journey/Research-Governance/ConsciousAI-Research-Systems/CONFIDENTIAL-REVIEW-RECONCILIATION.md) remain the relevant internal foundations. No original text, experiment, intellectual property or authorization boundary is replaced.
