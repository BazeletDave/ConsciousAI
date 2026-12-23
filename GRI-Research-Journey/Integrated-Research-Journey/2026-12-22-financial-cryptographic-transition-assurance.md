# Financial infrastructure | Cryptographic transition and institutional assurance

**Grand Research Institute | December 22, 2026**

**Classification:** Verified primary government policy evidence and bounded analytical extension of the existing AI Paradox, cybersecurity, financial infrastructure resilience and institutional assurance research. Research candidate; independent methodological review pending. No new research program.

## Evidence intake and provenance

| ID | Primary source | Evidence and limits |
| --- | --- | --- |
| E1 | [House Financial Services Committee announcement](https://financialservices.house.gov/news/documentsingle.aspx?DocumentID=411285), December 22, 2026 | The bipartisan leadership of the House Intelligence and Financial Services committees calls for faster post-quantum cryptography (PQC) adoption across financial services, emphasizing transaction authenticity, access to accounts and protection of assets and data. This is a policy intervention, not a sector readiness assessment. |
| E2 | [Congressional letter to financial services leaders, official two-page PDF](https://financialservices.house.gov/UploadedFiles/2026_12_22_house_letter_to_financial_services_leaders.pdf), December 22, 2026 | Signatories: Rick Crawford and Jim Himes (House Permanent Select Committee on Intelligence), French Hill and Maxine Waters (House Committee on Financial Services). The first page matches the founder-supplied image in substantive text, date and named signatories; the official document includes a second page distributing the letter across industry associations and infrastructure organizations. The letter raises risks associated with frontier AI, mathematics and criminal and state actors. It does not demonstrate a cryptographic compromise, report an incident, or enact a new law. E1 and E2 are related official records, not independent corroboration of threat magnitude. |
| E3 | [NIST statement on recent cryptographic security research](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), December 3, 2026 | NIST reports its assessment of Anthropic's research and expresses continued confidence in its PQC standards. It calls for faster migration, particularly for high-risk systems, and reassessment of the useful lifetime of quantum-vulnerable algorithms. NIST's assessment is a primary standards-authority statement; GRI has not independently reproduced the cryptanalysis. |
| E4 | [NIST PQC project and standards](https://csrc.nist.gov/projects/post-quantum-cryptography), updated December 14, 2026; [NIST IR 8547, final](https://csrc.nist.gov/pubs/ir/8547/final), October 27, 2026 | The initial August 2024 standards are FIPS 203 (ML-KEM, key establishment), FIPS 204 (ML-DSA, digital signatures) and FIPS 205 (SLH-DSA, digital signatures). The project calls for discovery and migration now; NIST's project overview refers to deprecation/removal of vulnerable algorithms by 2035 with earlier transitions for high-risk systems. E3 anticipates a revised, faster deprecation schedule; do not treat the existing horizon as a safe harbor, an institution-specific deadline or evidence a replacement schedule has already issued. |
| E5 | [NIST NCCoE migration FAQ](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/FAQ/), updated December 17, 2026 | Migration guidance emphasizes discovering and inventorying cryptographic dependencies, risk prioritization, agility, interoperability and benchmarking. This informs the proposed measurement protocol rather than demonstrating financial-sector implementation. |

**Retrieval and verification:** December 22, 2026 (US Eastern date). Retrieved E1, E3–E5 from official US government websites; E2 was retrieved by following the official announcement's document link after the direct retrieval did not resolve. Source classification verifies the published documents, not physical signature authentication, underlying classified intelligence, vendor implementations or a cryptographic exploit. Only public documents are referenced; no private customer data or client materials are included.

## Three distinct technical and institutional questions

1. **Quantum exposure:** A sufficiently capable quantum computer could undermine widely used public-key cryptography, including RSA and elliptic-curve methods. The timing of such capability is not established by these sources; no observed break of deployed RSA or ECC is inferred.
2. **AI-enabled threat acceleration:** More capable AI tools may change discovery and exploitation capacity, including cryptanalytic research. This does not logically imply that the mathematical assumptions behind standardized PQC have failed; E3 explicitly distinguishes its assessment of the standards from the urgency of migration.
3. **Governance and resilience:** Migration requires institutions to understand their dependencies, authorize changes, finance implementation, preserve transaction integrity and customer access, and validate that controls work. A standards publication, vendor claim or management declaration does not establish successful adoption or independent assurance.

## Relationship to the existing AI Paradox

**GRI analytical proposition for testing:** The interval between a credible change in the external threat environment or applicable assurance requirements and an independently validated institutional response may expose essential financial functions to avoidable risk. It is not established that the interval is widening, that every institution faces the same exposure, or that this letter demonstrates the causal proposition.

Apply the existing capability (C), deployment (D) and institutional assurance (G) clocks: date and classify the documented threat or standards signal (C context); observe actual versioned cryptographic transitions by service (D); record approval, independent testing, correction and verified service continuity (G). The December 22 letter is a dated policy signal, not a measured technological capability threshold. Do not substitute its publication date for an unknown compromise date or infer sector-wide migration progress.

Consider competing explanations for migration delay: supplier readiness, legacy compatibility, key and certificate lifecycle, scarce technical expertise, testing obligations, capital constraints, regulatory uncertainty and necessary safeguards against loss of access. Speed alone is not a quality measure. Compare institutions by criticality, dependency structure, size and applicable obligations, with appropriate denominators; do not rank sectors or institutions using unobserved data.

## Prospective measurement crosswalk

| Dimension | Proposed auditable indicator | Evidence and boundary |
| --- | --- | --- |
| Cryptographic visibility | In-scope critical services with a validated cryptographic dependency inventory / defined in-scope services | Fix the denominator and record excluded or undiscovered systems; map TLS, signing, key establishment, certificates and supplier dependencies. |
| Migration progress | Confirmed transitioned in-scope services / critical services requiring transition | Record algorithm/protocol version, dependencies, scope, deployment and independent validation separately. A pilot is not production coverage. |
| Assurance lag | Calendar days from a documented material system or governing-control change to corresponding independent evaluation and authorized approval | Record exact clock origins and dates; retain incomplete intervals as censored. A policy signal-to-verified-response interval may be measured separately, not conflated with this metric. |
| Operational continuity | Independently verified essential functions available / predefined functions during a staged change; observed restoration time and fallback effectiveness | Verify customer access, transaction integrity, settlement and reconciliation under normal and adverse conditions; record any interruption or unresolved discrepancy. |
| Supplier concentration and agility | Critical services with verified dependency mapping and supported upgrade/rollback or contingency plans / critical services | Record shared failure domains, contractual responsibilities, key rotation, algorithm/version changes and residual legacy exposure. Never presume an insecure fallback is acceptable. |
| Accountability and evidence | Change records with authorized approval, verifiable implementation evidence, independent review and exception handling / sampled changes | Report missing records and reviewer scope. Integrity of an audit artifact alone does not establish completeness or control effectiveness. |

All observations in this crosswalk are **proposed**, not measured. A prospective comparison should predefine services, clocks, test cases, evidence acceptance criteria and uncertainty handling; record unsuccessful migrations and adverse outcomes as well as successes. Use authorized, sanitized evidence and controlled nonproduction evaluation. No cryptographic change, penetration test, compliance determination, or production control is authorized by this note.

## Existing research lineage

- [Accelerating AI Governance Paradox: living research framework](../institutional-ai-governance-assurance/accelerating-ai-governance-paradox-living-research-framework.md) — three clocks and assurance lag.
- [Cyber response velocity and systemic exposure](2026-11-28-cyber-response-velocity.md) — separate detection, authorization, containment and verified recovery; avoid confusing response time with migration time.
- [Third party dependency and independent assurance](2026-11-20-third-party-dependency-independent-assurance.md) — dependency mapping, independent verification and change control.
- [Principal Financial operational resilience evidence](2026-12-08-principal-operational-resilience-evidence.md) — distinction between entitlement, functional access and recovery; a separate incident comparator, not evidence of a PQC-related failure or AI attribution.
- [Tiger Legacy assurance research](../Research-Governance/Tiger-Legacy/README.md) — evidence and synthetic-test assurance boundaries.

## Governance and duplicate control

Repository intake checked against indexed default-branch results for `post-quantum`, `quantum cryptography`, the committee announcement identifier `411285`, and the official letter title, plus pull request search for `post-quantum`. No matching dedicated record identified. The `PQC` search returned HTTP 429; collection on that search was stopped, so duplicate coverage cannot be ruled out exhaustively. Existing related studies were read and retained without superseding their findings. Reconcile any later discovered duplicate by linking to the canonical record and documenting corrections.

This record is a documentation-only extension under the existing research architecture. No new project, change to hypotheses, deployment, modification of frozen assurance artifacts, claim of industry readiness, ledger or dashboard promotion, independent certification, or institutional endorsement. Review should assess the claim-to-source mapping, non-causal interpretation, measurement definitions and subsequent authoritative guidance before any higher evidence-maturity classification.
