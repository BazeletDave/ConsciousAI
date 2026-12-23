# AI Paradox | Computational reproduction, prospective field replication and independent review

**Grand Research Institute | December 23, 2026 | Existing Algorithmic Mobility Paradox / Case Study 001**

**Research gate:** computational reproduction completed on the same frozen inputs; prospective new-data replication not yet completed; independent expert review not yet performed. No newly observed ride, adjudicated worker status, estimated treatment effect, AV safety comparison, new research initiative, or asserted endorsement. No production software affected.

## 1. Concrete milestone attained

The [initial empirical packet](../2026-12-23/README.md) provided eight source-bound field sessions, one Uber-only session, and an original Decimal implementation. The new [audit.py](audit.py) uses Python standard-library exact rational arithmetic (Fraction) and implements a second calculation path, independently of the original script, but written by the same GRI-assisted research workflow. It checks the existing results; it is not a blind calculation or independent academic assessment. The [recorded source verification](source-verification.json) records all eight GitHub source blob identifiers fetched at the original frozen revision, compared with the tree of the post-#311 main revision. All eight match both references. This proves unchanged file identity, not the truth of the original observations, receipt settlement, or the completeness of underlying screenshots.

| Reproduction check | Observed result |
| --- | --- |
| Distinct frozen evidence IDs | 8 |
| Frozen source blobs verified against original and post-#311 main | 8 / 8 |
| Arithmetic and consistency assertions | 210 / 210 passed |
| Regression tests executed | 7 / 7 passed, including injected receipt/source/offer errors and a missing-data guard |
| Prospective session rows | 0 |
| Matched three-channel full-cycle blocks in frozen cohort | 0 |
| New-data replications | 0 |
| Independent reviewer attestations | 0 |

Assertion count reflects overlapping checks, not 210 independent observations; tests check selected error conditions, not universal correctness. No claim is promoted because of the number of code tests. Machine-readable output: [results.json](results.json). Exact commands from this directory (Python 3.12.16 used):

```bash
python3 audit.py
python3 -m unittest -v test_audit.py
python3 audit.py --output results.json
```

File source identity checks were retrieved through GitHub and recorded, not performed live by the offline audit; a reviewer should independently re-fetch the documented revision/paths and compare hashes. The offline implementation compares the saved verification record with the frozen dataset and published calculations. The original source files, original inputs and results remain unmodified.

## 2. New denominator and financial sensitivity, not new observations

The December 23 Uber-only record contains 60 vehicle miles, 34.51 reported completed trip miles, 130 online minutes, and 4,211 reported completed trip seconds. The arithmetic residual is **25.49 miles / 42.48% of recorded miles**, and **3,589 online seconds / 46.01% of online time** not represented by recorded completed-trip duration. Those are different boundaries (the mileage includes an offline return portion); neither residual is inherently unpaid, empty, or available to an allocator. The complete committed time is unknown.

The known reported receipts excluding $1.74 toll reimbursement are $41.90. At an assumed inclusive vehicle cost of $0.40/mile, the modeled residual of $17.90 gives $8.26 per reported online hour. This is not an audited net income or legal wage finding. Additional offline committed minutes below are hypothetical, holding reported distance and other costs constant. No extra miles or costs are inserted into the field record and no actual offline travel time is asserted.

| Inclusive modeled vehicle cost / mile | 130 minutes observed online | 145 minutes hypothetical total | 160 minutes hypothetical total | 190 minutes hypothetical total |
| --- | ---: | ---: | ---: | ---: |
| $0.30 | $11.03/h | $9.89/h | $8.96/h | $7.55/h |
| $0.40 | $8.26/h | $7.41/h | $6.71/h | $5.65/h |
| $0.50 | $5.49/h | $4.92/h | $4.46/h | $3.76/h |
| $0.70 | -$0.05/h | -$0.04/h | -$0.04/h | -$0.03/h |

At $0.70/mile the residual is negative; dividing the same loss by more assumed time makes the hourly loss numerically closer to zero, not the session economically better. None of these assumed vehicle costs are actual measured costs. Break-even modeled vehicle cost before unallocated overhead and compensation for time is about $0.6983/mile for this Uber session after known toll reimbursement; for the Dec 16 direct session it is $0.6818 using reported receipts with unknown reimbursement details. These are not matched, all-in profitability benchmarks.

The previously observed first-two vs last-two completed trip receipts reduction (-67.11%) becomes -3.51% on the reported trip-hour denominator excluding tips and known toll reimbursements, and +54.09% on gross trip-mile receipts. The opposing directions remain in view. The observation cannot establish a deliberate hourly earnings cap, dispatch algorithm objectives, safety harms, training-data misuse or the superiority of a competitor.

## 3. Prospectively locked pilot design (proposed before new observations)

The plan is versioned in Git before the next qualifying observation; this is not formal registry preregistration. It is an initial feasibility pilot, not an adequately powered confirmatory trial. Before enrolling any other drivers or seeking publication, obtain appropriate ethics/IRB determination from the applicable institution, informed participant consent and permission for records; do not claim approval in advance. A reviewer can propose revisions prospectively, preserving this version and explicitly labeling changes. Anything already seen is retrospective and cannot be reclassified as a prospective test.

### Sampling and stopping

1. Aim for **12 prospectively scheduled single-channel sessions, four each Uber, Lyft and Keys AI Connect/direct**, across ordinary and safely operable service opportunities. This is a feasibility/coverage target, not a statistical power claim or obligation to work. No fixed end-date or revenue target. Each session begins/ends with the complete business-committed activity, including positioning, waiting, pickup, occupied service, return where reasonably attributable, and shutdown. Unrelated personal activity is separated, never counted as service exposure.
2. Before beginning a session, record planned mode, time band, day type, broad region and service category, planned block ID, and a reasonable planned window. For Uber/Lyft, use two consecutive one-hour observation windows from online start when service safely continues; do not prolong a shift to complete a window. Direct bookings cannot be randomized, and may have different routes/lengths; track complete service cycles instead. Where genuinely feasible, alternate platform order prospectively within comparable blocks, avoiding selection based on observed pay. Record cancellations and all attempted planned blocks (including no work, no offers and early exit) with reasons; a canceled session with no denominators remains missing, not a zero-hour yield.
3. Form comparable strata using same researcher/vehicle when practicable, region category, day type, time band, service category/route-length band and weather category defined before the result is examined; matching rule and unmatched dispositions recorded. Compare Uber/Lyft and direct only within meaningful common support. Long-distance direct specialty service and urban on-demand rides are distinct segments when unmatched, not experimental equivalents. Include direct customer acquisition and unpaid coordination costs/time where available; do not assume customer bookings will exist. No additional drivers are included by default.
4. Stop, suspend or reschedule for fatigue, unsafe conditions, road closures, personal priorities or the operator's judgment. Safety comes before research. Do not use devices while driving or deliberately accept bad offers, manipulate accounts or create unsafe exposures. Use lawful post-session records or safe stationary observations only, and report what could not be collected. Follow official closures; no traversal of floodwater.
5. Freeze the pilot once 12 eligible planned attempts have been logged, accounting for aborts/missing data; additional attempts constitute a separately versioned extension or feasibility follow-up. Report all planned attempts and outcomes. Do not replace adverse observations or abandon matched criteria because results are inconvenient.

### Measurement and finance definitions

- Primary descriptive financial endpoint: net modeled operating contribution per **complete business-committed elapsed hour**. Gross receipts minus known toll reimbursements, documented unreimbursed tolls and other documented non-vehicle business expenses, less an inclusive mileage cost. Use $0.40/mile only as a common preregistered modeling assumption, with $0.30, $0.50 and $0.70 sensitivity; separately estimate actual costs with a documented non-overlapping period allocation if evidence supports it. If unpaid positioning, cost components or receipt boundaries are unknown, flag rather than invent them. Tips remain in inclusive operating receipts; report a separate exclusion analysis. Do not add fuel, depreciation or maintenance twice where included in the mileage cost; do not deduct platform fees again if payout already reflects them. Tax treatment, reimbursements included in fare and accrual timing must be recorded distinctly.
- Primary operational endpoint: distance share not attributable to occupied travel, only when total work and occupied mileage have the same recorded endpoints. Break out pickup, waiting/positioning mileage, other work travel and unknown mileage, rather than treating all unmatched miles as empty. Calculate actual gasoline consumption/emissions only from measured consumption and appropriate conversion factors; fuel purchases and range-to-empty are not consumed gallons. Alternatively report explicitly hypothetical estimates. Never infer a crash from exposure.
- Primary agency endpoint: voluntary acceptance/decline/exit decisions and documented restrictions, transparency of terms, and effects on access, disaggregated rather than creating an unvalidated composite index. No private passenger identifiers, citizenship/immigration data, home geocodes, or covert surveillance. In public files use broad categories, data references and pseudonymous IDs; redact times/locations more coarsely if identifying.
- Earnings compression: compare two predetermined 60-minute online windows within eligible platform sessions. Use safely observed offer counts, quoted compensated amounts/time/miles with scope known, and the accepted/completed subset separately. Quote amount per quoted applicable hour/mile and average value per observed offer only when components and coverage align; do not conflate summed offers or advertised trip times with realized time/pay, or infer earnings for rejected offers. The temporal relationship with prior earned amounts is exploratory given endogeneity, demand, selection and regression toward mean. If a complete offer log cannot be safely obtained, report missingness, do not reconstruct the offer stream.
- Coastal resilience: attach date/time-linked public NOAA/NWS/road-closure evidence when available, categorized by condition, and measure safe service access, delays and recovery without unsafe observations. Record eligible requests only when reliable data exist, plus all-demand fulfillment separately; no extrapolation from platform offers to community demand. No safety/AV efficacy claim from the mobility income pilot.
- Reporting: [prospective-sessions.csv](prospective-sessions.csv) and [prospective-offer-windows.csv](prospective-offer-windows.csv) are header-only intake templates; every blank remains unknown, not zero. Never publish raw client details. Where authorized and safe, separately preserve deidentified source documentation for reviewers. Use a versioned receipt/source ledger; do not edit historical rows without a correction log. The audit does not validate prospective rows or promote claims; a subsequent reviewed analysis is required.

### Falsification, interpretation and common support

| Hypothesis from existing GRI work | Preregistered primary descriptive contrast in pilot | Evidence that challenges it / reasons for withholding |
| --- | --- | --- |
| H1: transaction-only rates obscure full-cycle economics | Within each complete session, report trip-only rates and full committed rate with compatible receipts; compare ratio and cost sensitivity | If rates are similar with complete exposure, or full-cycle outcomes are more favorable across comparable sessions, report it; incomplete time/mileage means not adjudicated |
| H2: stronger first-window earnings correspond to worse later offers | Within two safely observed comparable windows report offer terms and realized receipts using their respective components, and whether changes track earlier receipts; compare with plausible demand/time/trip-mix explanations | Mixed directions, no deterioration, decline disappearing after component/exposure adjustment, or incomplete offer coverage challenge/withhold the pattern; no intentional or causal claim regardless of pilot result |
| H3: direct entrepreneurship may improve full-cycle economics | Report modeled contribution per complete elapsed hour and per mile by mode within common strata, paired effect sizes (direct minus platform) where comparable; separate cost, demand and receipt limitations | Lower direct economics on either denominator, weak common support, or sensitivity to costs undermines a general superiority claim |
| H4: hazards constrain mobility service availability independently of compute | Observed service eligibility/availability, safe alternative completion and recovery by documented conditions, with weather and closure evidence | No documented disruption, route alternatives or invalid attribution challenge particular claims; no inference about safety of untested AV systems |
| H5: corporate performance and human outcomes can diverge | Match relevant company disclosures/period and representative worker measures only in a later independently reviewed comparative phase | Improvement in worker agency and net outcomes alongside corporate gains weakens a divergence thesis for that context; pilot cannot establish population-level relationship |
| H6: safety and societal benefits of autonomy vary by actual operating domain and population served | Later external study with independent exposure, severity, validated domain, matching and access denominator; worker transition and social resource accounting separate | Worse comparable outcomes, exclusion, risk selection or gains lost after infrastructure cost; not testable with the current operator pilot |

Pilot analysis: show per-session rows, counts, matched-stratum effect sizes and ranges; if fewer than three genuinely comparable pairs for a contrast, report descriptive observations only, with no claim of replication of that contrast. If adequate pairs exist, present median paired difference and individual pair directions, with uncertainty and sensitivity; three pairs are not statistical validation and not a substitute for multi-driver replication. Do not use trip-level p-values ignoring within-driver clustering. No numerical success threshold or significance claim is post-selected. Null, adverse and mixed findings stay in the ledger. Before a confirmatory study, use pilot dispersion/coverage to design a powered multi-driver sample with a qualified statistician, predefine materially meaningful differences and missingness/stop rules, and consider an independent external preregistration. The study cannot identify intent from observational correlations.

## 4. Independent review package and acceptance gates

See [review-checklist.md](review-checklist.md), with functional reviewer roles and a blank attestation form. No reviewer is appointed, contacted or claimed to approve this record. The founder can select reviewers independent of the analyzed systems and research authors; reviewers declare conflicts, source access and limitations. They should report directly and be free to disagree. If work is shared academically, route through proper authorized channels and redact identifiable material beforehand.

- **Gate A: computational reproducibility** — same frozen data and alternate implementation reconcile; attained with stated limitations.
- **Gate B: prospective field replicability** — new, matched data and preregistered comparisons, preserve exclusions/missingness and contrary evidence; pending and cannot be attained through reanalysis of Gate A.
- **Gate C: independent academic assessment** — reviewer-led reproducibility, method critique, rights/finance/safety expertise, explicit recorded outcomes, conflicts and correction response; pending.
- **Gate D: external generalization/causal attribution** — representative or appropriately designed independent population, safe exposure/event data, valid counterfactual and inferential plan, independent assessment and ethically authorized handling; not attained. GRI does not claim causal validation or a fully assured result.

National Academies distinguishes computational reproducibility (same data and computational conditions) from replicability (separate studies with new data). The proposed protocol adapts observational reporting principles, not a clinical study, and draws on NIST measurement/independent review guidance. It neither implies regulatory compliance nor a formal registry submission.

## Source and methodological register

- National Academies of Sciences, Engineering, and Medicine (2019), [Improving Reproducibility and Replicability in Research](https://nap.nationalacademies.org/resource/25303/Combined%20Reproducibility%20Brief%20vs2.pdf), definitions and transparency.
- [STROBE Statement combined observational reporting checklist](https://www.strobe-statement.org/fileadmin/Strobe/uploads/checklists/STROBE_checklist_v4_combined.pdf), assessment of bias, missing data and selection; adapted, not claimed STROBE-certified.
- Center for Open Science [preregistration information](https://www.cos.io/initiatives/prereg-more-information), separate pre-observation plans from exploratory findings; no external preregistration made.
- NIST (2023), [AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), especially Measure function and independent review. Not NIST certification.
- Existing GRI [human agency validation](../../../../Integrated-Research-Journey/2026-12-23-ai-paradox-human-agency-and-shared-value-validation.md), [societal cost research](../../../../Integrated-Research-Journey/2026-12-23-ai-paradox-societal-costs-rights-and-enterprise-transition.md), [globalization/physical infrastructure synthesis](../../../../Integrated-Research-Journey/2026-12-23-ai-paradox-globalization-physical-ai-and-resilient-infrastructure.md) and [initial empirical packet](../2026-12-23/README.md). This is a bounded extension, not a substitute for those source records.

**Research conclusion at this gate:** the calculations are reproducible from the existing data. Strong causal and societal assertions must await new evidence and independent challenge.
