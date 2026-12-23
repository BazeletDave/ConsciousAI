# AI Paradox | Initial empirical reconciliation and independent review packet

**Grand Research Institute | David Grand | December 23, 2026 | Existing Algorithmic Mobility Paradox / Case Study 001**  
**Status:** Completed descriptive calculation and source-blob consistency check; independent academic review and causal validation pending. No new field observations, production system, research program, reviewer appointment, legal wage determination, or assurance promotion.

## Executive finding

The first actual retrospective reconciliation under the [human agency and shared value validation specification](../../../../Integrated-Research-Journey/2026-12-23-ai-paradox-human-agency-and-shared-value-validation.md) addresses two propositions: (1) whether the full recorded duty cycle changes the financial interpretation of transactions and (2) whether the December 23 decline in receipts across completed rides survives basic denominator and component controls.

Both favorable and unfavorable observations are retained. The reported direct service on December 16 has higher gross receipts per elapsed hour than the December 23 Uber session has per online hour, but lower gross receipts per recorded mile. The first-to-last pair of completed Uber rides shows a 67.11% reduction in total receipts, while the gross reported trip-hour decrease is 18.91%, and the trip-hour decrease excluding tips and known toll reimbursements is 3.51%. Gross receipts per reported trip mile increase 54.09%. These denominators change the interpretation materially. This is **not** confirmation of a $20/hour earnings ceiling or intentional compensation compression, not proof that the operator's experience is mistaken, and not proof of either channel's superiority. Work design, pickup and repositioning costs require a separate full-cycle comparison.

## 1. Selection and frozen inputs

All eight distinct operational field-observation files dated December 16–23 in this directory's existing longitudinal series are represented; December 18 has no qualifying field-observation file in this selected interval. Selection is a retrospective convenience window around the December 23 trial, not a representative sample, independent eight-driver panel, matched experiment, or preregistered analysis. All observations derive from one researcher's records. Source checkpoint, original image, transactional settlement, and accrual evidence vary. The packet references the exact source blob SHA and repository revision `60d77da1f903fb995b1396efee3826bf4b4d6258` in [inputs.json](inputs.json). It contains no passenger names, addresses, image files or new private information. These are derivative calculations, not duplicate receipt records.

| Evidence ID suffix | Source file | Channel / receipt boundary | Recorded distance/time status |
|---|---|---|---|
| 12-16-01 | [December 16](../../2026-12-16-keys-ai-connect-field-observation.md) | Direct, reported receipts | Whole checkpoint interval, reported time |
| 12-17-01 | [December 17](../../2026-12-17-keys-ai-connect-field-observation.md) | Direct, reported receipts | Opening odometer is prior-close proxy; departure time not established |
| 12-19-01 | [December 19](../../2026-12-19-keys-ai-connect-field-observation.md) | Direct, aggregate earnings attribution uncertain | Partial recorded checkpoint interval; initial cash may predate it |
| 12-20-01 | [December 20](../../2026-12-20-keys-ai-connect-field-observation.md) | Unclassified receipt composition | Recorded miles; approximate start and duration; fuel prepayment settlement unknown |
| 12-21-01 | [December 21 overnight](../../2026-12-21-keys-ai-connect-field-observation.md) | Mixed activity, only platform receipts allocated | Reported whole session; direct receipt excluded to prevent duplicate allocation |
| 12-21-02 | [December 21 afternoon](../../2026-12-21-afternoon-field-observation.md) | Mixed, direct receipt allocated once; payment/earning timing unestablished | Recorded mileage; end time unknown |
| 12-22-01 | [December 22](../../2026-12-22-keys-ai-connect-field-observation.md) | Direct, reported receipts | Recorded miles; end time not confirmed |
| 12-23-01 | [December 23 Uber](../../2026-12-23-uber-exclusive-field-observation.md) | Uber only, completed platform receipt summary, including known tips/reimbursement | Platform online time; recorded mileage includes reported return portion |

December 21 correction preserved: one $200 direct payment allocated to session 02 only (per researcher correction), with Lyft $51.92 and Uber $22.03, total $273.95. The prior overnight platform subtotal is $90.32, with direct revenue not allocated there. Do not mislabel the two operating sessions as a single trial or use the overnight subtotal as total economic earnings. Source allocation does not establish accrual timing. The December 23 $7.02 offer is excluded and never treated as earned. Intervening 56, 18 and 3 odometer miles between relevant checkpoints remain unallocated; prior-close proxy for December 17 does not establish actual session continuity. No cumulative dollar total, total duty hours, weighted channel mean or fleet-wide inference is computed.

## 2. Reproduced financial observations

Results reproduced by the offline [reconciliation script](reconcile.py) using Decimal arithmetic and frozen [inputs](inputs.json); machine-readable [results](results.json). Dollar figures are reported or allocated receipts, not verified deposited funds or wage accrual.

| Session | Receipts USD | Miles | Minutes as reported | Gross / recorded mile | Gross / reported hour |
|---|---:|---:|---:|---:|---:|
| Dec 16 direct | 150.00 | 220 | 285 | 0.6818 | 31.58 |
| Dec 17 direct | 280.00 | 241 proxy | Unknown | 1.1618 proxy | — |
| Dec 19 direct | 200.00 | 180 partial | 236 partial | 1.1111 proxy | 50.85 proxy |
| Dec 20 unclassified | 350.00 | 358 | 460 approx. | 0.9777 | 45.65 approx. |
| Dec 21 overnight allocated platform receipts only | 90.32 | 254 | 319 | 0.3556 partial receipts | 16.99 partial receipts |
| Dec 21 afternoon mixed | 273.95 | 250 | Unknown | 1.0958 allocation ratio | — |
| Dec 22 direct | 170.00 | 267 | Unknown | 0.6367 | — |
| Dec 23 Uber | 43.64 | 60 | 130 online | 0.7273 | 20.14 online |

These numbers are not interchangeable. A missing duration is null, not zero, and a reported partial or approximate duration is not promoted to a complete shift. The Dec 19 proxy may overstate realized earnings per unit if receipts or work occurred before the first checkpoint. Dec 20 is not classified as pure direct service based on its filename. Dec 17 distance is conditional on the prior-close proxy. Uber's online time excludes unmeasured offline return time; using all recorded miles with online minutes may produce different hourly economics than fully committed duty time.

### Comparators that can be discussed but not pooled

- Dec 16 direct: $31.58 per reported elapsed hour, $0.6818 per mile. Dec 23 Uber: $20.14 per reported online hour and $0.7273 per recorded mile. The Uber rate includes $1.74 known toll reimbursement; excluding it gives $19.34 per online hour and $0.6983 per recorded mile. Direct reimbursement details are unknown. On the gross reported-mile denominator, both Dec 16 and Dec 22 direct sessions are lower than Dec 23 Uber; both remain separate. The difference could reflect route mix, wait, trip distance, speed, reimbursement, geography, time and demand, rather than allocation or management.
- At the existing *assumed* inclusive $0.40/mile cost, Dec 16 direct modeled hourly residual is $13.05 ($62/4.75h), versus $8.26 for Dec 23 Uber after excluding known toll reimbursement ($17.90/2.1667 online hours). At $0.70/mile both have negative modeled residuals, −$0.84 and −$0.05 per respective reported hour. This illustrates why business design, vehicle economics, geography and opportunity cost matter across channels. It does not establish the actual cost, all-in income or a legal minimum-wage applicability. No extra fuel purchase deduction after applying an inclusive cost.
- Dec 17 and 19 have higher nominal component ratios than Dec 23 but incomplete or proxy denominators; do not use them as confirmed superior direct outcomes. No Lyft-only interval exists in this selected cohort; individual Lyft transaction receipts in the mixed afternoon observation cannot supply full-cycle Lyft costs. Direct opportunity, platform switching, and economic exit are valuable hypotheses, not demonstrated causal remedies.

## 3. Earnings compression: the first sensitivity test

Using the four completed Uber activity rows only, grouped by documented sequence, not by equal-hour windows. The platform activity labels do not verify trip start/end timestamps. First two vs last two is a retrospective diagnostic, not a prespecified experiment. No inference about the rejected offer or unknown offers follows.

| Metric | First two trips | Last two trips | Last vs first |
|---|---:|---:|---:|
| Gross receipts | $32.84 | $10.80 | −67.11% |
| Reported trip distance | 28.44 mi | 6.07 mi | Distinct trip mix |
| Reported trip duration | 49:56 | 20:15 | Unequal exposure |
| Gross / reported trip hour | $39.46 | $32.00 | −18.91% |
| Gross / reported trip mile | $1.15 | $1.78 | +54.09% |
| Receipts excluding tips and known toll reimbursement / reported trip hour | $33.16 | $32.00 | −3.51% |

Percent changes computed before rounding display. First two gross included $3.50 tip and $1.74 toll reimbursement; last two included neither. Excluding these narrows the rate difference, while Pro Perk remains included. This does not identify the dispatch logic, comparable offer value or actual hourly net. There are only four completed trips and no complete per-window opportunity series; count equal groups, not equal elapsed work windows. The 25.49 miles outside completed-trip distance and 59:49 online time outside reported completed-trip duration remain unallocated; neither residual equals verified empty travel or unpaid time. The $7.02 unaccepted offer is separately recorded in the source; no realized earning or mileage is added.

**Implication:** an absolute decrease in observed completed-trip receipts is genuine within the source, but its normalization materially weakens a strong earnings-cap interpretation. This is useful contrary evidence, not a rejection of the broader hypothesis of adverse full-cycle economics. Retain competing explanations, particularly trip mix, tips, reimbursement, demand, pickup allocation, regression toward the mean and the operator's early withdrawal. Do not present first/last trip rates as first/second online-hour rates or extrapolate to global drivers.

## 4. Human agency and sustainability evidence gates

| Question | Status after this run | What remains to be observed |
|---|---|---|
| Are transaction-only rates economically incomplete? | Descriptively supported in this interval: $37.31 gross per reported trip hour vs $20.14 gross per online hour, with different boundaries. | Actual committed time, paid/empty/pickup/canceled travel, cost allocation and reimbursement. |
| Does higher first-window income cause lower subsequent offers? | Indeterminate. Completed-trip group comparison is not an offer-series test; adjustment changes direction/magnitude by metric. | Complete comparable exposure, accepted/rejected/canceled offers, time/demand controls and prior earnings; predeclared analysis and sufficient observations. |
| Is direct work more sustainable than platform work? | Indeterminate. Hourly and per-mile results diverge, other boundaries differ, exact recurring costs unknown; not matched. | Matched routes, service type, customer segment, time, weather, equipment, overhead, demand and realized costs, including customer acquisition and unpaid time. |
| Can a driver exercise meaningful exit? | One observed decision: operator stopped at $43.64, below original $100 target, after perceived unattractive opportunities. | Actual exit/switch income, accessibility of alternatives, costs, consequences, repeat observations and voluntary account evidence. Do not infer general autonomy or platform penalty. |
| Does work design harm driver safety and bias the autonomous comparator? | Not measured; no incident or safety outcome inferred from financial records. | Independent matched exposure, operating domain, severity, risk and safety context; never provoke unsafe conditions. |
| Do corporate gains coincide with measurable human loss? | Not established by this individual record or the disclosed group finances. | Comparable population, period, worker distribution, enterprise accounting, causal design and rival mechanisms. |

No quantitative agency score or claim of deliberate harm. The strongest research contribution today is the **separation of apparent performance from properly bounded financial outcomes** and a genuine contrary observation that strengthens rather than predetermines the method.

## 5. Prospective field intake for the next authorized operating session

Use the existing longitudinal practice, no additional monitoring service. Record opening clock and odometer, closing clock and odometer, total time committed (breaks distinguished), platform online and engaged time, and receipts by channel, tips, reimbursements and unique transaction aliases. Note fuel purchase and actual consumption only if separately measured, weather/traffic, planned vs realized pickup and dropoff distances, return/repositioning, direct service overhead, refunds/cancellations and paid/unpaid miles where already available. Record safe voluntary stopping/switching and whether the original target was reached. Do not gather passenger identities, precise home addresses or private communications. Do not change behavior to create a risky condition or operate a phone while driving; document when parked. Incomplete items remain unknown.

For a same-day Dec 23 evening direct session, use its actual opening checkpoint (not automatically 7520 if intervening mileage occurs), actual closing checkpoint and receipts; do not carry over morning receipts/fuel or impute an evening result. User's evening plan is prospective. Descriptive channel comparison must label segment, route, time and cost differences. No new participant recruitment or recording is authorized by this packet.

## 6. Reproduction and reviewer handoff

From the repository root at a revision containing this packet and the unchanged source blobs:

```bash
P=GRI-Research-Journey/Algorithmic-Management/Uber-Lyft-Research/Validation/2026-12-23
python3 "$P/reconcile.py" --self-test --check-source-root . --output /tmp/gri-dec23-results.json
diff -u "$P/results.json" /tmp/gri-dec23-results.json
```

Python 3 standard library only. No network, external account, credential, collector, production modification or dependencies. Verify against source blobs pinned in inputs from the specified commit; if current source files differ, obtain a clean detached checkout of the frozen source revision using existing permission and pass its root to `--check-source-root`. The hash check validates bytes, not original field evidence. If original source is changed, fail closed and record a revision rather than silently altering inputs. Test run performed during packet creation: **source-blob check passed for all eight files**, expected arithmetic assertions passed, and six invalid mutations rejected (duplicate evidence ID, distance mismatch, unknown time replaced without status, duplicated direct payment, offer treated as receipts, duplicate completed trip sequence). Results are an authoring-workflow check; no independent person performed them.

Follow the existing [independent review SOP](../../../../Research-Governance/ConsciousAI-Research-Systems/INDEPENDENT_REVIEW_SOP.md). Two qualified human reviewers with no material conflict, and a third independent adjudicator only if disagreements require it; confirm permissions before sharing original private evidence. Reviewer assignments have not been made. A public GitHub merge does not establish academic endorsement.

| Review item | Reviewer 1 | Reviewer 2 | Adjudication |
|---|---|---|---|
| Source authenticity and rights-clearing, including access to redacted originals if appropriate | Pending | Pending | Pending if needed |
| Frozen SHA lineage, eight unique records and corrected December 21 payment | Pending | Pending | Pending if needed |
| Independent rerun, arithmetic, units and null handling | Pending | Pending | Pending if needed |
| Meaning of exposure, channel classification, receipt attribution and cost boundaries | Pending | Pending | Pending if needed |
| Contrary evidence, selection, regression toward mean and limits to causal interpretation | Pending | Pending | Pending if needed |
| Field protocol safety, consent, confidential data, and interpretation of financial and social outcomes | Pending | Pending | Pending if needed |

For each item use supported / unsupported / indeterminate with a rationale, revision, inspected sources, reviewer identity and conflict declarations recorded under the SOP; publish only necessary redacted audit metadata. Do not mark independently assured until the applicable reviews occur and disagreements are resolved. Academic methods review is not a substitute for separate safety or legal evidence.

**Result:** This is the first bounded empirical reconciliation packet under the newly integrated human agency/shared value method. It produces reproducible descriptive evidence and preserves limitations and contrary evidence. It does not establish that a corporation intentionally suppresses earnings, advance the independent assurance status, authorize external disclosure of private material, or create a new research stream.

- [Computational reproduction, prospective field replication and independent review](../2026-12-23-replication-and-review/README.md) — Second computational implementation, sensitivity analysis, prospective comparison pilot and independent review template; original frozen results unchanged.
