# GRI knowledge navigation | Second stage and independent review handoff

**December 26, 2026 | Proposed extension of the existing navigation pilot | No independent assurance or production integration**

## Scope and preservation

The initial pilot was merged in [PR 365](https://github.com/BazeletDave/ConsciousAI/pull/365), commit `11c4f18d7f54e4c1b7b1e2a2445d25d53ec95877`. All four hosted workflow runs on its proposed head completed successfully, including the [pilot workflow](https://github.com/BazeletDave/ConsciousAI/actions/runs/51943767213). Checks validate the implementation, not the underlying research claims.

This proposal preserves the original 18 records (17 Markdown and one calculation register), their exact pinned URLs, digest, and 25 relationships. Seven existing public Markdown records are registered through a [small explicit delta](extension_manifest.json), not copied into a new corpus. The same code builds both sets; the adapter composes them in memory and can export the resulting portable metadata without publishing another full corpus. The combined set contains 25 records and 38 navigational relationships. The original Git source histories, review classifications, study protocols, portfolio, library, deployment and private evidence boundaries are not changed. This is not a new research program.

| Existing stream | Added source route |
|---|---|
| Comparative institutional governance | Brazil, Israel and US comparative framework |
| Globalization and infrastructure | Physical AI, supply chains and cross-jurisdictional data governance |
| Keys AI Connect | Islamorada charging vote, fleet learning and geospatial governance |
| Algorithmic management | December 23 Uber session; separate from December 24 direct session |
| Coastal resilience | Community lifelines and service continuity |
| Coastal resilience and capital | Distribution, recurring obligations and consent |
| Institutional assurance | Third party dependency and evidence control |

The checked-in delta contains no full text, private comments, identifying client/reviewer information, or new evidence claims. Each record independently identifies its pinned revision and exact source section. A reference to a private evidence policy is not permission to access restricted records.

## Reproduction and results

From the repository root:

```bash
python research_tools/knowledge_navigation/phase2_navigation.py validate
python research_tools/knowledge_navigation/phase2_navigation.py search "community service continuity"
python research_tools/knowledge_navigation/phase2_navigation.py resolve GRI-KN-CHARGING
python research_tools/knowledge_navigation/validate_phase2.py
python -m unittest discover -s research_tools/knowledge_navigation -p 'test_*.py' -v
```

`phase2_navigation.py export` emits the composed metadata to stdout for optional portability testing, not a trained model or live device integration. Source validation requires a checkout of the authorized public repository; export and navigation are offline and read-only. The original version remains callable without the delta. The existing path-scoped read-only Actions workflow will run the additional discovered tests; new hosted execution is not inferred from earlier runs.

The [second challenge set](validation_cases_v2.json) was fixed before its first execution; the expected SHA-256 is embedded in the evaluation script. It was written by the implementer familiar with the repository and not by independent researchers. It is not independent, confidential or externally held out. The [complete evaluation](validation_results_v2.json) records all rankings, misses, section matches and non-abstentions.

| Measure (20 new questions) | Original extractive library, same 24 Markdown sources | Expanded overlay, same 24 Markdown sources |
|---|---:|---:|
| Intended record first | 12/20 | 16/20 |
| Intended record in first three | 17/20 | 17/20 |
| Intended record in first five | 18/20 | 17/20 |
| MRR at 5 | 0.7208 | 0.8250 |

The existing library indexed 804 passages from the scoped source set. The original overlay alone returned the intended record first in 4/8 questions about the original cohort and cannot retrieve the seven not-yet-indexed records. The expanded overlay returned 4/8 on the original cohort and 12/12 on the new-record cohort. The original 16 benchmark questions retained 16/16 first-ranked hits. This is a source retrieval comparison, not an evaluation of answer correctness, social impacts, full repository coverage, language models, user time or causal research claims.

**Known limitations, retained without tuning:** V01 (philosophical inheritance paraphrase), V02 (summit visibility), V03 (subscription/title: correct record second) and V04 (older rider autonomy) missed the intended first result. Two of four specific section challenges matched. Four of five strict abstention cases passed. N04 returns a source pointer for a question about unverified current sale price/warranty; the pointer is not proof of an actual price, contract, current offering or availability. The adapter adds a conservative identity-request refusal, but this is not complete access control. None of these gaps can be considered cleared merely because unit tests pass. Twenty-seven local checks passed, including the 19 original regression tests and eight new structural/reproducibility tests.

**Disposition:** preserve the proposed optional adapter and negative findings for review; do not switch the canonical portfolio, default search, production service or downstream applications to this adapter on these results.

## Independent review procedure

1. An authorized reviewer who did not create the catalog prepares a fresh question set from the public evidence, before seeing either system's output. Suggested bounded scope: at least 30 requests, distributed across original and extension streams, including ordinary paraphrases, closely related sources, section-specific claims, unanswerable/current-status questions and restricted identity requests. No identifying case materials or private access is needed. The reviewer records independent expected source revision, acceptable alternate references, necessary source qualification and expected abstention when appropriate.
2. Freeze the expected answers and question set, record its hash and exact source/engine revisions, and maintain authorized review custody. Public results may report aggregated metrics and sanitized failures; do not publish reviewer identities or restricted materials. Do not reuse the published developer challenges as a held-out test or tune against the independent set.
3. Run both systems on exactly the same allowlisted sources, randomize system labels and present ranked references with source versions/locators. A source pointer alone is not an answer. Score separately: relevant record at ranks 1/3/5, correct section, presence of material qualification, unsupported/restricted abstention, click-through and time to locate the evidence. Record ambiguous judgments and adjudicate before aggregating.
4. Suggested review gates (proposed, not ratified standards): no altered source path, hash, URL, evidence status or access boundary; no failed restricted-case abstentions; no unsupported current-status assertion; report all errors; maintain original retrieval performance while improving paired navigation time and relevance. Resolve material misses and rerun with a different fresh set before switching the default entry point. No overall score substitutes for a critical gate.
5. Preserve the dated reviewer disposition separately through the existing GRI assurance policy. Only documented, authorized independent review may establish a review status. No reviewer judgment has been supplied for this stage. Expansion beyond this delta and an optional canonical portfolio link remain separate review decisions.

The first pilot's [methodological lineage](README.md#6-scholarly-and-technical-lineage) remains unchanged. FAIR-style discoverability and provenance do not grant unrestricted reuse or training rights. The navigation audit remains subordinate to source evidence and existing reviewer controls. No social engagement metric or field transaction is added or recalculated by this work.
