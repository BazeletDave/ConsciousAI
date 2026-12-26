# December 26, 2026 | Person throughput, autonomous mobility and the capacity paradox

**Grand Research Institute | David Grand | Keys AI Connect Case Study 001 | AI Paradox | One Stage Before**

**Disposition:** Documentary extension of merged PR #369 [corridor intelligence and functional recovery](2026-12-26-corridor-intelligence-and-functional-recovery.md) and PR #370 [lifeline readiness and fiscal capacity](2026-12-26-lifeline-readiness-and-fiscal-capacity.md). Source review cutoff December 26, 2026. No new field entry, verified clearance or completed journey, service change, procurement recommendation, independent assurance, or private client information. This is a bounded comparative research extension, not a new research program.

## 1. The institutional research baseline

Florida ExpertNet records FDOT-sponsored Keys COAST predeployment evaluation funding of $272,635 (January 31, 2020 to May 15, 2023; FIU investigator Mohammed Hadi) and a separately indexed postdeployment Phase 2 project with University of Florida investigators Sanjay Ranka and Ageliki Elefteriadou, award $236,894 (April 5, 2024 to December 31, 2026). [T01–T02] An earlier UF active-funding snapshot contains different amounts and dates for related funding; do not reconcile across institutional accounting scopes without award documentation. [T03] The published profile dates and amounts are not evidence of total program expenditure, final results, successful deployment, or independent assurance. Do not add these awards as if they were a complete program budget. No final efficacy report was located and verified in this bounded review. GRI is not affiliated with these projects.

A July 1, 2025 City of Key West departmental report documents participation by the transit support manager in a Keys COAST evaluation focus group; its June report includes 7,069 Lower Keys Shuttle trips. [T04] That establishes participation and a dated local service count, not evaluation findings or access across the Upper Keys screenline. The service figures have other reporting boundaries; do not combine them with the Miami-Dade route boardings below.

**Research question:** can an interoperable, independently verified mobility system improve access and person throughput during ordinary demand and disruptions, rather than merely maximize registered vehicles, bookings, dispatches, or road reopening? Connected infrastructure and automated vehicles are distinct technologies; evidence for one does not prove outcomes for the other.

## 2. Existing intercounty services and contractual obligations

Miami-Dade's FY2026–2035 Transit Development Plan identifies two contracted express routes: Route 301 Florida City to Marathon via US 1, serving Upper Keys communities, and Route 302 Florida City to Ocean Reef via Card Sound. [T05] Monroe County lists intercounty and local bus options. [T06] These routes serve different travel markets; they are not interchangeable detours or proof of an available seat during an incident. Card Sound access beyond the Ocean Reef entrance is restricted; no diversion advice is offered.

On September 17, 2024, Miami-Dade County adopted Resolution R-816-24 (File 241508), approving award of contract EVN0003072 to Limousines of South Florida, Inc. for the two express routes, with an eight-year maximum authorized amount of $35,264,661. [T07–T08] The supporting materials describe accessible scheduled service and contractor responsibility for vehicles and operating inputs. The authorization is not actual expenditure, paid invoices, realized cost per boarding, or present service quality. Obtain executed terms, invoices, amendments, actual service miles and hours, and allocation by route before a fiscal-effect comparison.

The TDP also reports the July 2025 release of SoFloGO, bringing together Miami-Dade, Broward, Palm Tran and SFRTA public transit service interfaces. [T05] This is evidence of regional integration intent/implementation, not proof that all Keys local services, private transfers, accessible alternatives or emergency passenger communications are integrated. Audit the user journey including separate fares, transfers, digital exclusion, actual schedules and disruption messages.

### Monthly boarding baseline

| Route | October 2025 boardings | September 2026 boardings | October 2026 boardings | October year-on-year change | October 2025 / 2026 average weekday boardings |
|---|---:|---:|---:|---:|---:|
| 301 | 43,560 | 41,053 | 43,236 | -324 (-0.74%) | 1,379 / 1,406 |
| 302 | 3,523 | 4,074 | 4,342 | +819 (+23.25%) | 116 / 147 |
| Combined | 47,083 | 45,127 | 47,578 | +495 (+1.05%) | 1,495 / 1,553 |

Sources: Miami-Dade October 2026 technical ridership report, page 11, and October 2025 technical ridership report, page 11. [T09–T10] October 2026 is the latest monthly technical report located in this review, not a claim that a later report does not exist. Combined values and percent changes are calculations from the two rows; average weekday sums are sums of reported rounded route means. Month lengths and weekday/weekend mix affect comparisons. These are route-wide boardings in both directions, not unique people, linked journeys, screenline crossings, peak loads, occupancy, avoided car journeys, fleet availability or causal change. FTA's unlinked passenger trip definition counts boardings, including on transfers. [T11] Do not treat them as independent travelers or add Freebee and Key West trip statistics without compatible definitions, time periods and deduplication.

## 3. What autonomous systems can and cannot establish

* Stern et al. (2018) experimentally demonstrated damping of stop-and-go waves on a circular track using a controlled vehicle among more than twenty vehicles. [T12] That supports the plausibility of flow stabilization in a specific setting; it does not establish safe road clearance, closure bypass, or a transferable flow improvement in the Keys.
* A 2021 Transportation Research Part B study constructed traffic fundamental diagrams with automated vehicles and examined adaptive cruise control configurations. [T13] Different settings can produce different capacity effects; automation alone is not a capacity guarantee. No operational following-distance guidance or safety assumption is derived.
* FHWA cooperative automation research examines managed-lane applications and their design conditions. [T14] A managed or controlled environment differs from a constrained, mixed-use coastal arterial.
* Yan, Kockelman and Gurumurthy (2020) simulated shared automated fleets in a different metropolitan region, reporting empty travel shares of 7.2% to 25.2% across their scenarios. [T15] These are modeled empty distances under particular assumptions, not observed Florida Keys empty crossings or forecast rates.
* USDOT person-throughput planning context distinguishes the space demands of modes. [T16] The correct local question is comparative access under actual right-of-way and service constraints, without presuming a dedicated lane, a new bridge, forced mode shift, or universal availability.

## 4. Reproducible capacity screening, not a forecast

Use a single directional, hypothetical road screenline and a single hour.

Assume P = 900 intended passenger crossings/hour (people whose journeys are served, including private drivers; paid vehicle operators are not additional passengers), F = 150 passenger car equivalents (PCU)/hour for all other demand, and C = 1,000 PCU/hour of effective discharge capacity. The other-demand bucket is held constant and excludes modeled light vehicles and transit. Let s be the fraction of P assigned to bus transit, o mean served travelers per occupied light-service vehicle crossing, e the fraction of all modeled light-service crossings that are empty, b the mean served travelers per dispatched bus crossing (including empty buses if any), and k = 2 illustrative PCU/bus. For s=0 the bus term is zero. Model averaged fractional flows rather than whole-vehicle dispatch.

`q = F + P*(1-s)/(o*(1-e)) + k*P*s/b`

Demand q is compared with capacity C. q > C is overload, not realized flow. Equality has no spare capacity. A closed road with C=0 discharges no road traffic across that screenline; AI cannot make it physically passable. A vehicle trip may cross a different screenline, return at a different time, or be suppressed; the model excludes those effects and assumes equal assigned access demand. Bus passenger load is at the crossing, not monthly boardings or bus capacity.

| Illustrative case | P | o | e | s | b | q (PCU/h) | C minus q (PCU/h) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Private/reference | 900 | 1.5 | 0 | 0 | — | 750.00 | 250.00 |
| Low pooling fleet | 900 | 1.2 | .25 | 0 | — | 1,150.00 | -150.00 |
| Higher pooling fleet | 900 | 2 | .15 | 0 | — | 679.41 | 320.59 |
| Low pooling with transit | 900 | 1.2 | .25 | .25 | 20 | 922.50 | 77.50 |
| Same mix, 15% more person demand | 1,035 | 1.2 | .25 | .25 | 20 | 1,038.38 | -38.38 |

All values are synthetic; no local inputs are claimed. The bus PCU factor, transit share, load, occupancy and empty crossings are arbitrary sensitivities, not engineering design values, realized behavior, or adoption recommendations. A hypothetical 10% capacity gain from 1,000 to 1,100 PCU/hour still leaves the low pooling fleet case over capacity by 50 PCU/hour. With no shift, e=.25 and P=900, the occupancy needed for positive headroom is o > 900/(850*.75) = 1.41176 travelers/occupied crossing. Holding the low-pooling case's inputs and a 20-person mean bus load fixed, modeled positive headroom requires s > 150/910 = 16.4835%. Neither is a policy target or attainable local threshold.

These calculations are deterministic, reproducible and not fitted to data. No induced-demand elasticity, journey time savings, carbon savings, operating cost, crash reduction, evacuation capacity or vehicle safety is inferred. In particular, first/last mile legs, bus turnarounds, terminal queueing, loading dwell, fleet charging and repositioning, freight, seasonal directionality, signal restrictions, emergency vehicle priority, pedestrian safety and accessible journeys must be modeled explicitly before evaluating interventions. A transit shift is only meaningful if access and continuity are maintained; suppressed journeys are not an improvement.

## 5. Use existing H1–H5 and HARI; preserve competing explanations

* H1: measure served persons, unmet trips, accessible alternatives, travel time distribution, transfer failures and recovery. Include people without app access, shift workers, residents, visitors and caregivers. Separate person throughput from vehicle bookings.
* H2: identify institutional authority and contract duties for service, dispatch, traffic restrictions and priority. Technical recommendation is not public authority; preserve human choice and independent remedy.
* H3: verify scheduled versus actually delivered service, warning delivery, boarding counts versus directional counts, field time windows, feed staleness, and fallback communications. Contract award, platform visibility, and operational assurance are separate states.
* H4: evaluate paired outcomes across normal and disrupted periods. Increased occupancy or fewer empty crossings can improve effective use of capacity, whereas induced demand, repositioning and queue displacement can offset gains. Identify who benefits and who bears new costs, including nonconnected travelers and emergency responders.
* H5: compare mainland redundancy with the constrained Keys, preserving different network geometry, alternate routes and public service obligations. Do not transfer results across incompatible conditions.

This operationalizes the existing [institutional authority](2026-12-12-autonomous-mobility-institutional-authority.md), [land use and public service](2026-12-25-land-use-mobility-public-service-obligations.md), and [One Stage Before](../2026-Global-Research-Synthesis/ONE_STAGE_BEFORE.md) framework. No new score, research program or assurance promotion.

### Next evidence gate

Seek a public, dated Keys COAST evaluation report and its methods; request or locate agency-approved aggregate directional counts, passenger loads at consistent crossing points, fleet empty versus occupied crossings, travel-time and closure recovery windows, scheduled and delivered service, route-specific accessible capacity, first/last-mile and missed-trip indicators, and modular operating-cost records. Validate definitions and availability before collection. No individual location trails, passenger identities, personal itineraries, sensitive infrastructure details, nonpublic fleet telemetry or confidential customer records are requested or published. Do not deliberately expose anyone to disruption or unsafe conditions to test a hypothesis.

## Sources (checked December 26, 2026)

* T01 Florida ExpertNet, Keys COAST predeployment evaluation: https://expertnet.org/index.cfm?fuseaction=projects.details&id=264600
* T02 Florida ExpertNet, Keys COAST postdeployment Phase 2: https://expertnet.org/index.cfm?fuseaction=projects.details&id=299142
* T03 University of Florida active funding snapshot, page 4: https://pepper.center.ufl.edu/wordpress/files/2024/07/Impact-Pepper-Investigators-active-funding.pdf#page=4
* T04 City of Key West, June 2025 departmental report, page 52: https://www.cityofkeywest-fl.gov/DocumentCenter/View/13856/June-Reports-PDF#page=52
* T05 Miami-Dade County, FY2026–2035 Transit Development Plan, chapter 4: https://www.miamidade.gov/resources/transportation_publicworks/documents/2026-2035-tdp-book.pdf#page=109
* T06 Monroe County, bus routes: https://www.monroecounty-fl.gov/busroutes
* T07 Miami-Dade County, adopted legislative matter 241508, R-816-24: https://www.miamidade.gov/govaction/matter.asp?file=true&fileAnalysis=false&matter=241508&yearFolder=Y2024 (indexed legislative record; direct site navigation may redirect)
* T08 Miami-Dade County, September 17, 2024 contract award memorandum: https://www.miamidade.gov/govaction/legistarfiles/Matters/Y2024/241508.pdf#page=2
* T09 Miami-Dade County, October 2026 technical ridership report, page 11: https://documents.miamidade.gov/library/MiamiDadeCounty/ridership-technical-report-october.pdf#page=11
* T10 Miami-Dade County, October 2025 technical ridership report, page 11: https://www.miamidade.gov/resources/transportation_publicworks/documents/2025-10-monthly-technical-ridership-report.pdf#page=11
* T11 FTA, 2026 National Transit Database Full Policy Manual, unlinked passenger trips: https://www.transit.dot.gov/sites/fta.dot.gov/files/2026-06/2026-NTD-Full-Policy-Manual_0.pdf#page=161
* T12 Stern et al. (2018), "Dissipation of stop-and-go waves via control of autonomous vehicles: Field experiments," Transportation Research Part C: https://doi.org/10.1016/j.trc.2018.02.005
* T13 "Constructing a fundamental diagram for traffic flow with automated vehicles: Methodology and demonstration" (2021), Transportation Research Part B: https://doi.org/10.1016/j.trb.2021.06.011
* T14 FHWA, cooperative automation and managed lanes research (2018): https://www.fhwa.dot.gov/publications/research/operations/19006/index.cfm
* T15 Yan, Kockelman and Gurumurthy (2020), shared automated fleet simulation, Transportation Research Part D: https://doi.org/10.1016/j.trd.2020.102577
* T16 USDOT, Land Use as a Strategy, person throughput context: https://www.transportation.gov/sites/dot.gov/files/2025-01/Land%20Use%20as%20a%20Strategy.pdf#page=14

**Status:** source-checked documentary claims and calculation-checked illustrative scenarios; independent review pending. Findings from external evaluation, measured crossing data, actual operating expenditure, and verified service recovery are unresolved.
