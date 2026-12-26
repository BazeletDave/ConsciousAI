# December 26, 2026 | Service completion, travel time reliability and the assurance gap

**Grand Research Institute | David Grand | Keys AI Connect Case Study 001 | AI Paradox | One Stage Before**

**Disposition:** Bounded extension of merged PRs #369–373, particularly [corridor intelligence and functional recovery](2026-12-26-corridor-intelligence-and-functional-recovery.md) and [functional mobility availability](2026-12-26-energy-communications-functional-availability.md). Source review date December 26, 2026. Same afternoon observation, participant reported final service completion, and documentary methods. No independent verification of the field occurrence, new research project, duplicate incident, operating intervention, or assurance promotion. Financial records, precise itineraries, client and account information, clocks and raw records remain in the private operational ledger.

## 1. Close the service record without closing the corridor evidence

The operator subsequently reported completing the previously documented direct mobility service after encountering stationary southbound traffic on approach to the Upper Keys. This is a status update to the ongoing episode in PR #369, not a second observation of the same disruption and not a new incident count. The earlier morning episode in PR #368 remains separate. The reported service was completed; the exact completion time, expected arrival window and comparable uncongested elapsed time are not established in the admitted record. The service closeout is not a confirmed full vehicle duty cycle or return to origin. No financial or identifiable trip detail is reproduced.

| Evidence question | Disposition |
| --- | --- |
| Was there an observed mobility interruption? | Stationary traffic reported by the participant; duration, extent and cause not independently established. |
| Was the subject service eventually delivered? | Participant reports completion, sufficient to amend the previous interim status; third-party verification not obtained. |
| Was the promised arrival window met? | Unknown; neither a validated arrival deadline nor an actual arrival clock is admitted. |
| Did the roadway reopen or normal traffic resume? | No verified recovery clock; completing one service cannot establish network recovery. |
| Was the service delayed five hours? | Not established. The earlier five-hour contextual report is not measured individual delay or a measured closure. |
| Did a particular crash, operator, technology or dispatch decision cause the interruption? | Not established; no causal attribution. |
| Did an automated driving system improve or fail to improve this trip? | No automated operation or matched comparison established. |

This outcome is evidence that an individual reported service was eventually completed despite an observed constraint. It is not evidence that the network, digital infrastructure, fleet or community lifeline maintained an acceptable service level.

## 2. Distinguish the public performance metric from the household outcome

The current eCFR sections 23 CFR 490.505, 490.511 and 490.513 define the National Highway System (NHS) Level of Travel Time Reliability (LOTTR) using P80/P50 travel time in prescribed annual time-period data sets. The rule calculates four segment metrics from ranked 15-minute average travel times, for weekday morning, midday, evening and weekend periods. A segment's values must be below 1.50 in all four for its person-miles to enter the reliable component of the relevant NHS measure; the overall percentage uses length, traffic volume and occupancy weights. [T01–T03] These are measures of system performance, neither promises of individual on-time arrival nor estimates of service success. Interstate and non-Interstate measures apply to their specified NHS scopes. No determination of the local reporting segment, its classification, raw observations, reporting year performance or agency compliance is made here.

FDOT identifies the PM3 measures and describes their calculations. Florida's methodology page reports using the 1.7 occupancy factor across its segments in that methodology; this is not locally observed occupancy or a fleet loading factor. Its Source Book lists separate mobility measures for person-hours of delay, planning time index, and LOTTR, and a September 1, 2026 announcement identifies 2025 federal system performance data as downloadable. [T04–T06] These are legitimate complementary instruments and a prospective public data discovery path. No segment-level data set was downloaded or evaluated in this extension.

The December 2026 Florida Transportation Fast Facts, p. 1, provides a useful statewide boundary: 12,287 state-maintained and 110,592 locally maintained public road miles (2025); 689 million daily vehicle miles across all public roads and 373 million on the State Highway System (2025); 5.6% of State Highway System centerline miles heavily congested at peak hours (2025). [T07] On the published rounded figures, state-maintained road miles are about 10.00% of the two road-mile categories and State Highway System daily vehicle miles about 54.14% of the all-public-road total (FDOT rounds to 54%). Road length, travel exposure and peak congestion classification have different denominators; state maintenance ownership and State Highway System scope should not be used as interchangeable network definitions without detailed documentation. No inference that the other 94.4% is delay-free, that any named corridor has a particular reliability ratio, or that a share of statewide expenditure ought to be allocated to one locality.

FHWA's traveler-focused reliability guidance separately describes high-percentile travel times, buffer index and planning time index. [T08] The TRB SHRP 2 L02 research guide identifies multiple sources of variation (including demand, incidents, work zones, weather and base capacity) and develops travel time monitoring methods. Its presentation appendix distinguishes outcomes measured against a desired arrival window from available road-segment observations. [T09–T10] FHWA's later application guide explains that link travel times derived from commercial probe speeds can be synthesized and averaged, reducing apparent variability relative to directly measured path journeys. [T11; indexed excerpt inspected, direct page retrieval unavailable.] These are methodological caveats, not a finding about the current local probe product.

### Same central reliability number, very different tail

The following distributions are **fully synthetic**, representing 100 equally weighted observations in a single illustrative time stratum, with a hypothetical 20-minute free-flow time. Each case has 90 observations at 20 minutes. The remaining ten are 30 minutes in case A and 100 minutes in case B. Use nearest-rank quantiles (rank ceil(p*n)), mean = sum/n, illustrative ratio P80/P50, PTI = P95/20 and buffer index = 100*(P95−mean)/mean. This is a deterministic demonstration, not an official PM3 calculation, sample of Keys trips or a measurement of road capacity.

| Synthetic metric | A | B |
| --- | ---: | ---: |
| P50 (minutes) | 20 | 20 |
| P80 (minutes) | 20 | 20 |
| Ratio P80/P50 | 1.00 | 1.00 |
| Mean travel time (minutes) | 21 | 28 |
| P95 (minutes) | 30 | 100 |
| Planning time index | 1.50 | 5.00 |
| Buffer index | 42.86% | 257.14% |
| Observations within a hypothetical 40-minute window | 100/100 | 90/100 |

The central ratio is identical while the tail and time-window performance change markedly. This does not invalidate LOTTR or establish that either hypothetical segment would qualify under the actual rule; no four-period annual data, vehicle/person-mile weighting, or actual segment exists in this scenario. Preserve the regulatory metric and separately evaluate the tail and relevant service-level outcomes, including for people who could not travel.

## 3. The denominator problem: completed trips are not the population needing access

Define mutually exclusive outcomes for a prospectively specified eligible request cohort, during a fixed window: completed on time, completed outside the window, known noncompletion (canceled, rejected, safely suspended or failed, retained as separate categories in actual analysis), and unresolved/missing. Distinguish duplicate requests, changes of user intent, alternative access actually delivered, and people unable to request a service at all. A request cohort is not a population census; use separate lawful representative methods to examine suppressed demand.

A second synthetic example has 100 eligible requests, 80 confirmed on-time completions, 10 confirmed late completions, five confirmed noncompletions and five unresolved outcomes. The completed-only on-time fraction is 80/90 = 88.89%. The proportion with confirmed on-time delivery across all eligible requests is 80/100 = 80%; the identification interval if nothing else is known about the five unresolved outcomes is 80–85%. Confirmed completion is 90/100 = 90%, with possible completion 90–95%. These are deterministic identification bounds, not statistical confidence intervals, observed rates or performance estimates.

Retain all eligible requests in the denominator. Report telemetry coverage, observation window, reasons for noncompletion and missingness, plus arrival completion and independently verified alternatives. Do not equate a safe refusal or suspension by an operator with an unsafe failure; record the decision's safety validity separately from unmet access. Do not impute a duration, cancellation or successful trip from a missing timestamp. If reliable follow-up exists, update the same record without increasing the cohort size. Apply the same evidence standards to human, platform and automated services.

## 4. Commercial service capacity and the economics of uncertainty

A fixed fare may settle while time available for other work falls, clients incur missed-connection or waiting costs, and staffing obligations remain. A positive cash residual after purchased fuel is not profit, energy consumption, verified hourly earnings, economic loss, or counterfactual opportunity. Today's two private sessions are closed as reported, but exact elapsed hours, additional displaced work, post-dropoff distance and incremental delay costs remain unmeasured. The morning financial record is not duplicated; the final transfer's financial detail remains private.

USDOT's 2026 benefit-cost guidance (issued December 2025), section 5.2, identifies distinct travel reliability valuation issues and does not prescribe a specific method for monetizing reliability benefits. It calls for transparent methodology and separation from the value of mean travel-time savings. [T12] This extends the previous investment-screening discussion: do not count time and the same lateness penalty twice, do not convert forecast hours into achieved revenues, and do not confuse displaced receipts, fiscal cost and social resource cost. No local valuation adopted. A future approved appraisal should measure reliable arrival by purpose, travel variability within comparable conditions, meaningful safe substitution, and observed additional costs, then transparently evaluate distribution and uncertainty.

## 5. Independent review and existing H1–H5 / HARI

| Existing research dimension | Evidence gate |
| --- | --- |
| H1 access and continuity | Paired annual network indicators and independently observed requested, offered, completed, on-time, noncompleted and safely substituted services. Denominators declared explicitly. |
| H2 institutional authority | Responsible road agency confirms restrictions/recovery; operators report service status within their own authority; public and private measures remain distinct. |
| H3 independent verification and remedy | Independently reconciled timestamps and qualified source coverage; pre-specified endpoint/window; retain unknowns and correction trail; distinguish software status and delivered service. |
| H4 feedback | Matched analysis of scheduling, dispatch, arrival reliability, person demand, transit and disruption spillovers; unresolved outcomes are not excluded by design. |
| H5 institutional context | Comparable measures across mainland and constrained coastal networks, modes and purposes, with matched seasons, direction, time strata and event severity. No extrapolation of state averages or synthetic inputs to the Keys. |

Keep source clocks, quality flags, lawful access, minimized aggregate outputs and any approved comparison protocol; no individual passenger trace, exact route record, private commercial ledger, live infrastructure testing, program intervention or new surveys requested. The next documentary step is to identify available official reporting segments and applicable data dictionaries, then seek authorized aggregate matched distributions, event/recovery observations and privacy-preserving service outcomes. Whether a service can be reliably delivered remains a socio-technical question involving physical capacity, authority and actual human access. The distinction between internally successful status and verified external service is the existing AI Paradox, not a new assurance rating.

## Sources (reviewed December 26, 2026)

* T01 eCFR, 23 CFR 490.505, definitions: https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-E/section-490.505
* T02 eCFR, 23 CFR 490.511, calculation of metrics: https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-E/section-490.511
* T03 eCFR, 23 CFR 490.513, system measures: https://www.ecfr.gov/current/title-23/chapter-I/subchapter-E/part-490/subpart-E/section-490.513
* T04 FDOT Source Book, PM3 System Performance methodology: https://fdotsourcebook.com/federal-measures/system-performance
* T05 FDOT Systems Forecasting and Trends, September 1, 2026 Source Book update: https://www.fdot.gov/planning/fto
* T06 FDOT Source Book, federal measures and linked mobility categories: https://fdotsourcebook.com/federal-measures
* T07 FDOT, Florida Transportation Fast Facts, December 2026, p. 1: https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/planning/fastfacts.pdf
* T08 FHWA, Travel Time Reliability: Making It There On Time, All The Time: https://ops.fhwa.dot.gov/publications/tt_reliability/brochure/
* T09 TRB, SHRP 2 L02, Guide to Establishing Monitoring Programs for Travel Time Reliability (catalog summary): https://trid.trb.org/view.aspx?id=1248909
* T10 TRB, SHRP 2 L02 presentation appendix, p. 8: https://onlinepubs.trb.org/onlinepubs/shrp2/L02/L02Handbook.pdf#page=13
* T11 FHWA, Application of Travel Time Data and Statistics to Travel Time Reliability Analyses, chapter 2: https://ops.fhwa.dot.gov/publications/fhwahop21058/chap2.htm (indexed agency excerpt available; direct retrieval failed, further source review required).
* T12 USDOT, Benefit-Cost Analysis Guidance for Discretionary Grant Programs, 2026 update, section 5.2, p. 19: https://www.transportation.gov/sites/dot.gov/files/2025-12/Benefit%20Cost%20Analysis%20Guidance%202026%20Update%20%28Final%29.pdf

**Status:** participant-reported service completion, documentary review and independently reproducible synthetic arithmetic. No claim of causal attribution, actual travel time, roadway clearance, local performance measure, autonomous operation, measured savings, validated service quality or independent assurance. Independent review pending.
