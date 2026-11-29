# Cyber response velocity and systemic exposure

November 28, 2026 | Grand Research Institute | Bounded extension of existing research

## Evidence and limitations

CrowdStrike's 2026 Global Threat Report reports average eCrime breakout time of 29 minutes in 2025 and an 89% increase in observed attacks by AI-enabled adversaries. Vendor telemetry is not a population census or proof of AI causality. Privacy Rights Clearinghouse reports 1,969 distinct breach events in H1 2026, approximately 10% fewer than H1 2025. Its reported 343 million exposures include a 275 million unverified attacker claim concerning Canvas; approximately 18,400 are reported as supported by public filings, not a definitive total. Exposures are not necessarily unique individuals. These figures have been reconciled against the original publisher pages on November 28, 2026. PRC reports 2,184 events in H1 2025 and 343.1 million exposures in H1 2026, using an August 14 snapshot; its source coverage changed, and roughly one third of events lack a classified cause. CrowdStrike defines breakout as movement to another system after initial access; this is not detection or containment time. The secondary-source CISA count of 246 additions is excluded pending catalog reconciliation.

## Institutional proposition

Adversary acceleration may compress the time available for managerial authorization and containment. Shared providers can create correlated exposure. Fewer reported incidents do not establish lower systemic risk. These are analytical propositions, not demonstrated causal findings.

## Prospective evaluation

Measure detection, authorization, containment and verified recovery latency with explicit clock origins, sample sizes, median and 95th percentile, missing observations and false containment rates. Compare manual and bounded automated responses in matched synthetic scenarios, including erroneous alerts, missing telemetry, revocation and authorization failure. Record signed evidence completeness, dependency mapping, fallback recovery and accountable owners. Quantify downtime, response expense and contingent liabilities only when supported. The external 29-minute benchmark is contextual, not a universal target. Cryptographic integrity does not prove telemetry completeness or effective containment.

## Existing research integration

- [Integrated Research Journey](README.md)
- [Tiger Legacy](../Research-Governance/Tiger-Legacy/README.md)
- [Institutional AI governance and assurance](../institutional-ai-governance-assurance/README.md)
- [Algorithmic management and institutional leadership](../Algorithmic-Management-Institutional-Leadership/README.md)

## Source references for reconciliation

- [CrowdStrike Global Threat Report](https://www.crowdstrike.com/en-us/global-threat-report/)
- [Privacy Rights Clearinghouse, September 4, 2026](https://privacyrights.org/resources-tools/reports/2026-midyear-data-breach-report)
- [CrowdStrike announcement, February 24, 2026](https://www.crowdstrike.com/en-us/press-releases/2026-crowdstrike-global-threat-report/)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) (methodological reference)

Documentation only. No new research project, production change, modification of frozen assurance evidence, independent certification or operational test results. Independent GRI analysis does not imply university or external institutional endorsement.

## Measurement specification

For each synthetic scenario record t0 (initial compromise), td (detection), ta (authorization), tc (verified containment), tr (verified recovery), in UTC with monotonic elapsed timing where available. Detection = td minus t0; authorization = ta minus td; containment execution = tc minus ta; total response = tc minus t0; recovery = tr minus tc. Record asynchronous actions separately and do not sum overlapping intervals. Compare total response with scenario-specific adversary breakout time only where both are observed; positive margin = breakout time minus total response. Missing or censored observations remain explicitly flagged. Evaluate false containment, service interruption, rollback, and independent evidence completeness alongside speed. Use paired scenarios and identical baseline conditions; report distributions and uncertainty, not just averages. No experiment has yet been performed. No production thresholds are authorized.

## NIST CSF 2.0 crosswalk and prospective validation

Reference verified November 28: https://www.nist.gov/cyberframework. Map Govern to accountable owners and delegation limits; Identify to assets and correlated dependencies; Protect to isolation and access control; Detect to detection latency; Respond to authorization and verified containment; Recover to restoration and continuity. Conceptual mapping only, not conformity or certification.

| Synthetic scenario | Expected assurance property |
| --- | --- |
| Confirmed compromise | Bounded containment, recorded authorization and independent verification |
| False positive | Proportionate intervention, rollback and recorded disruption |
| Missing telemetry | Unknown state explicitly reported, no unsupported assurance |
| Expired delegation | Intervention rejected or escalated to authorized owner |
| Shared provider outage | Fallback tested, recovery independently verified |
| Altered audit evidence | Integrity failure reported, assurance withheld |

Compare manual and automated procedures using paired inputs. Report response margin, false containment, recovery and evidence completeness separately; do not collapse these into an unvalidated composite score. Financial evaluation should compare incremental control cost with scenario-dependent avoided losses, including interruption caused by defensive action. No empirical savings or performance established.

Source access limitation: CISA catalog returned HTTP 403 on November 28; stop collection on that endpoint in accordance with GRI policy. The 246 figure remains excluded. No production changes or regression execution.

## Comparative validation and falsification protocol

Pre-register paired synthetic scenarios with identical initial conditions and independent ground truth. Compare manual authorization, bounded automation and automation with human escalation. Randomize execution order where feasible; preserve scenario identifiers, configuration versions and timing provenance. Primary outcomes: verified containment latency and unauthorized intervention frequency. Secondary outcomes: recovery latency, false containment, interruption cost and evidence completeness. Report paired differences and uncertainty; do not infer population effects from synthetic scenarios.

Hard assurance gates: no intervention outside valid delegation; no verified containment claim without independent evidence; no successful recovery claim without restoration checks; missing telemetry must remain unknown. A speed improvement cannot compensate for a failed gate. A counterexample to the proposed advantage is automation that reduces latency but increases unauthorized interventions or total expected loss. Compare incremental control cost, avoided interruption and defensive disruption under explicitly stated assumptions. No thresholds are approved for production.

Independent review should reproduce results from versioned scenario inputs, verify authorization and evidence separately, and document disagreements. This is a prospective protocol, not executed validation. Preserve frozen Tiger Legacy artifacts unchanged.

## Executed pilot: deterministic synthetic model

November 28, 2026. Local Python execution: six scenarios x three architectures = 18 rows. Assigned detection 3 min, execution 2 min, authorization manual 12, bounded 1, hybrid 4. Confirmed compromise yields 17, 6, 9 min respectively. Expired automated delegation: bounded withholds; hybrid escalates to assumed valid human authority (17 min); manual assumes valid independent authority (17 min). False alert, missing telemetry, provider outage and altered evidence all withhold containment claims in all three modes. Three assertions passed (18 rows, no verified claims in four adverse scenarios, bounded expiry rejection); Python compilation passed. These outcomes follow assigned rules, not measured behavior; unauthorized intervention is hardcoded false and cannot validate authorization effectiveness. Recovery, independent evidence, actual clocks, financial outcomes and adversary behavior are not simulated. External 29-minute benchmark yields illustrative margins 12, 23, 20 min, not matched observed breakout times. No production regression or independent reproduction performed. Prior prospective statements refer to full validation, which remains pending.

## Executed factorial sensitivity pilot v2

Local Python execution: 216 rows, 72 per architecture. Full factorial grid: detection 1/3/10 minutes; execution 2/8; assumed breakout 5/15/29; valid automated delegation true/false; evidence available true/false. Authorization delays human 12, bounded 1, hybrid 4; hybrid expiry escalates to assumed valid human authority with 12-minute delay. Human authority always assumed valid. Verified flag requires authorization and evidence availability, not independent proof. Results (verified proxy / positive margin / total): human 36/10/72; bounded 18/12/72; hybrid 36/14/72. Positive margin among all grid rows is 13.9%, 16.7%, 19.4% respectively; not empirical probabilities. Conditional rates differ because bounded automation abstains more often. Three assertions passed after correcting initial row-count expectation from 324 to 216; compilation passed. Grid weights arbitrary, no actual adversary or recovery simulation, no financial observations, no production regression or independent reproduction. Source code and output generated locally; this commit records summary only. No claim of architecture superiority.

## Executed financial and authorization sensitivity pilot v3

Local Python execution: 192 rows, 64 per architecture. Factorial grid detection 1/10 min, breakout 5/29 min, human authority valid/invalid, automated authority valid/invalid, evidence available/unavailable, false alert true/false. Action requires modeled valid authority and available evidence; hybrid falls back to human authority when automated authority is invalid. Authorization delays 12/1/4 minutes for human/bounded/hybrid, execution 2 minutes. Success requires true threat and containment strictly before breakout. Assigned recovery 15 min for success, 120 for failed true threat, 30 for false intervention, zero for false alert without intervention. Cost USD = 100 baseline + 100 per recovery minute + 5000 for failed true threat + 200 per action. Human/bounded/hybrid timely containment counts 4/6/6; false interventions 8/8/12; mean costs 8056.25/7571.875/7784.375. Four assertions and Python compilation passed. Invalid authority is modeled as known and blocked, not actual erroneous authorization or bypass; evidence availability is not independent verification. Equal grid weights and costs are discretionary synthetic assumptions, not observed probabilities or losses. Results do not establish architecture superiority. No production changes, independent reproduction or production regression. Summary only committed; executable and JSON generated locally.

## Consolidation and internal reproduction milestone

All three supplied Python models were rerun locally; parsed JSON outputs matched the original datasets exactly (18, 216 and 192 rows, 426 total). Output paths in pilots v2 and v3 were made relative for portability; computational rules were unchanged. A local reproducibility archive contains scripts, datasets, instructions, verification report and SHA256 manifest. Archive is not uploaded to this repository by this commit. Internal reproduction is not independent reproduction, empirical validation or production regression. Preserve existing frozen assurance evidence. Next priority: independent reviewer reproduction and source reconciliation rather than additional conceptual expansion.
