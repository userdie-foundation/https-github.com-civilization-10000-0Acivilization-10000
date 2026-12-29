# C10K — P05: CRITICAL SYSTEMS DEPENDENCY MAP — METHOD AND INITIAL HYPOTHESIS REGISTER

**Document ID:** C10K-P05-DEPENDENCY-MAP-001  
**Version:** 0.1 — evidence-tagged conceptual map  
**Date:** 30 December 2026  
**Status:** Research map specification; not a validated global network model or forecast  
**Parent review:** P05_SYSTEMIC_RISK_RESILIENCE_REVIEW.md

## 1. Purpose

This document establishes a disciplined first-pass map of dependencies among critical societal systems. It is designed to support evidence collection, scenario analysis and comparative case studies—not to assert that every listed dependency is equally critical everywhere.

The map distinguishes:
- **Documented (D):** a relationship explicitly described in a cited source or official technical assessment. The specific context and scope must still be recorded.
- **Inferred (I):** a plausible analytical relationship derived from documented mechanisms but not yet directly demonstrated for the case under study.
- **Scenario (S):** a conditional pathway used for stress-testing; it is not a factual claim or probability estimate.
- **Unknown (U):** evidence is currently insufficient or conflicting.

An edge must never be labelled documented merely because it sounds intuitively plausible. Each edge record requires a source passage, geography, time period, system boundary and confidence rationale.

## 2. System nodes and boundaries

| Node | System | Included functions (working boundary) | Example dependency questions |
|---|---|---|---|
| SYS-FOOD | Food | Production inputs, farming, processing, storage, transport, wholesale and retail | Which energy, water, labour, fertilizer, finance and logistics inputs are indispensable at each stage? |
| SYS-ENERGY | Energy | Electricity, fuels, generation, transmission, distribution, storage and balancing | Which digital, material, water and workforce dependencies constrain continuity? |
| SYS-WATER | Water | Abstraction, treatment, distribution, wastewater and irrigation | How do power, chemicals, maintenance, watersheds and governance affect service continuity? |
| SYS-HEALTH | Health | Public health, care delivery, medicines, medical devices, laboratories and supply chains | Which electricity, water, logistics, digital and workforce services are critical to care? |
| SYS-DIGITAL | Digital / information | Telecommunications, data centres, cloud, software, identity, positioning, cyber and information services | What physical power, cooling, connectivity, hardware and institutional trust sustain digital services? |
| SYS-FINANCE | Finance / payments | Banking, liquidity, payment rails, insurance, credit and settlement | Which digital, energy, legal, confidence and cross-border dependencies can interrupt transactions? |
| SYS-ECOLOGY | Ecological / climate systems | Ecosystem services, soils, biodiversity, climate processes and natural-resource functions | Which ecological changes affect food, water, health, infrastructure and livelihoods? |
| SYS-GOV | Governance / coordination | Public administration, regulation, emergency coordination, justice, public communication and international cooperation | What institutional capacity enables information sharing, prioritization, legitimacy and recovery? |
| SYS-LOGISTICS | Logistics / trade | Ports, roads, rail, shipping, warehousing, customs and freight coordination | Which energy, digital, labour, finance and governance services sustain movement of essential goods? |

These are analytical boundaries. Real-world systems overlap; a future version may split nodes by geography, infrastructure layer or service function where evidence requires it.

## 3. Initial dependency edge register

The following are **candidate edges for evidence collection**, not a claim that every edge has been verified globally. D means the general mechanism is documented in the cited research or established technical literature; local criticality, directionality and failure thresholds still require case-specific verification. I and S are explicitly provisional.

| Edge ID | From → To | Mechanism to test | Initial status | Evidence needed / caution |
|---|---|---|---|---|
| E01 | ENERGY → FOOD | Electricity and fuel support irrigation, processing, cold storage and distribution | D — mechanism-level | Map by crop, region, facility and season; quantify substitution and backup duration. |
| E02 | WATER → FOOD | Irrigation and water availability constrain agricultural production | D — mechanism-level | Separate rain-fed and irrigated production; include water quality and basin governance. |
| E03 | ENERGY → WATER | Electricity and fuel support abstraction, treatment, pumping and wastewater | D — mechanism-level | Verify utility configuration, gravity-fed alternatives, backup power and local dependencies. |
| E04 | ENERGY → HEALTH | Power supports clinical equipment, diagnostics, refrigeration and facility operations | D — mechanism-level | Criticality varies by service; identify backup, fuel resupply and safe shutdown requirements. |
| E05 | LOGISTICS → HEALTH | Freight and distribution support medicines, oxygen, devices and consumables | D — mechanism-level | Map product-specific storage, substitution, stock duration and last-mile access. |
| E06 | DIGITAL → FINANCE | Digital networks and information systems support payments, clearing, communication and account access | D — mechanism-level | Distinguish retail payments, wholesale settlement, cash fallback and cyber disruption. |
| E07 | ENERGY → DIGITAL | Electricity sustains telecom networks, data centres and digital infrastructure | D — mechanism-level | Record power architecture, backup duration, cooling and fuel dependencies. |
| E08 | DIGITAL → LOGISTICS | Digital coordination supports routing, tracking, customs, inventory and freight operations | D — mechanism-level | Identify manual fallback, interoperability and single-provider concentration. |
| E09 | FINANCE → FOOD | Credit, insurance and payment services support producers, traders and retailers | I — case-specific | Validate by market structure, access to working capital and payment terms. |
| E10 | ECOLOGY → WATER | Watersheds, climate and ecosystem condition influence water quantity and quality | D — mechanism-level | Avoid attributing a local event without hydrological evidence and competing explanations. |
| E11 | ECOLOGY → FOOD | Soil, pollination, climate and ecosystem services affect production and resilience | D — mechanism-level | Specify service, geography, time lag and adaptation options. |
| E12 | GOV → ALL SYSTEMS | Regulation, coordination, public information and emergency response shape continuity and recovery | I — broad governance pathway | Disaggregate by specific function and test through comparative cases; do not treat governance as a single uniform input. |
| E13 | DIGITAL → HEALTH | Digital records, communications and software may support clinical coordination and diagnostics | D/I — context-dependent | Separate essential from substitutable services; map offline modes and data integrity. |
| E14 | FINANCE → LOGISTICS | Liquidity, insurance and settlement may affect carrier, port and supplier continuity | I — case-specific | Trace actual contractual/payment dependencies rather than assuming immediate stoppage. |
| E15 | HEALTH → GOVERNANCE | Population health and workforce capacity may affect institutional continuity | S — scenario pathway | Model only with explicit assumptions and evidence; avoid deterministic claims. |
| E16 | LOGISTICS → FOOD | Transport, ports, warehousing and distribution connect production to consumers | D — mechanism-level | Identify chokepoints, alternate routes, inventory buffers and import dependence. |

The labels above are starting classifications for the research programme. Before publication as a factual network, each D edge must be linked to exact source passages and a defined case; each I edge must be tested; each S edge must remain conditional unless empirical evidence supports reclassification.

## 3A. Evidence-first sequencing: retrodictive case analysis

Before assigning forward-looking cascade probabilities, apply the map retrospectively to documented cases. The 2025 Nature Communications framework develops its method through two historical global food-and-energy crises (2008 and 2022), illustrating the value of tracing observed stressors, triggers, system architecture, political economy, interventions and consequences. C10K should first select bounded regional/sectoral cases, reconstruct the observed sequence, compare competing explanations and record which candidate edges were actually active. Only then should forward stress scenarios be built. This does not validate the entire C10K graph or provide universal edge strengths.

## 4. Candidate cascade pathways for stress-testing

These are conditional scenarios, not predictions:

1. **Electricity disruption:** local power interruption → water pumping/treatment constraints and digital-service degradation → knock-on effects for health facilities, payments or logistics where backup and fallback capacity are insufficient.
2. **Transport interruption:** port, corridor or freight disruption → delayed fuel, food, medicines or critical components → inventory depletion where substitution and reserves are limited.
3. **Digital-service interruption:** telecom/cloud/payment disruption → reduced coordination and transaction capacity → operational friction in logistics, finance and selected health services where offline procedures are weak.
4. **Water stress:** reduced water availability or quality → pressure on agriculture, public health and energy operations → competing allocation demands and governance challenges.
5. **Compound shock:** concurrent disruption in two or more systems → reduced ability to compensate for the first disruption because buffers, staff, finance or information are already constrained.

For each scenario record initiating condition, exposed assets/populations, propagation mechanism, time-to-impact, buffers, substitutes, recovery dependencies, distributional effects, evidence and alternative explanations. Do not assign probability or severity scores without a transparent, validated method and suitable data.

## 5. Resilience attributes to map at every node and edge

- **Absorption:** capacity to withstand a shock without loss of essential function.
- **Continuity:** ability to maintain a minimum service level.
- **Adaptation:** ability to change operations as conditions evolve.
- **Recovery:** ability to restore service safely and equitably.
- **Transformation:** ability to reduce structural vulnerability rather than merely restore the prior state.
- **Redundancy and diversity:** alternative suppliers, routes, technologies, skills and governance channels.
- **Visibility and learning:** monitoring, incident reporting, after-action review and verified corrective action.
- **Equity:** distribution of exposure, service loss, protection and recovery resources.

A buffer should be recorded with capacity, duration, geographic coverage, activation conditions, dependencies, ownership and evidence. The existence of a backup asset does not prove that it will work during a compound disruption.

## 6. Edge-level evidence record template

For every proposed dependency, capture:
- Edge ID and direction (source system → dependent system).
- Mechanism and precise service/function affected.
- Geography, facility/sector and period.
- Source citation, exact page/section/passage and source type.
- Evidence class (D/I/S/U) and rationale.
- Strength and limitations of evidence; contradictory findings.
- Substitutability, redundancy, buffer capacity and time-to-impact.
- Exposure and distributional consequences.
- Confidence statement and reviewer/date.
- Change history and reason for any reclassification.

## 7. Research questions and hypotheses

**RQ1:** Which inter-system dependencies are most consequential for continuity of essential services in specified regional and sectoral cases?  
**RQ2:** Under what conditions do buffers and substitutes prevent a local disruption from propagating?  
**RQ3:** How do concentration, common-cause failure and correlated dependencies change cascade pathways?  
**RQ4:** Who bears the costs of disruption and who receives priority in recovery?

Candidate hypotheses:
- H1: Systems with diverse suppliers and tested substitutes experience shorter service interruption than otherwise comparable systems with concentrated dependencies.
- H2: Backup capacity reduces disruption only when its own supply, maintenance, staffing and activation dependencies remain available.
- H3: Shared digital or energy dependencies create correlated exposure across otherwise distinct sectors.
- H4: Recovery time and service restoration are unevenly distributed across regions and population groups.
- H5: Cross-sector coordination and timely information sharing are associated with more effective containment, subject to institutional capacity and trust.

These are testable propositions, not established findings. Appropriate study designs may include comparative case studies, infrastructure dependency analysis, supply-chain tracing, tabletop exercises, network analysis and carefully bounded system-dynamics models.

## 8. Methodological safeguards

- Do not present the edge register as a complete global critical-infrastructure graph.
- Do not infer direction or criticality from correlation alone.
- Do not equate a plausible cascade with an observed cascade.
- Do not use unsupported numerical probabilities for existential outcomes.
- Avoid single-point estimates where data are sparse; use ranges and qualitative uncertainty.
- Model common-cause failures and dependencies of backup systems.
- Include local knowledge and affected communities; national averages can conceal unequal exposure.
- Keep sensitive infrastructure information at an appropriate level of aggregation; do not publish exploitable operational details.
- Record funding, conflicts, source selection and model assumptions.

## 9. Initial source anchors

- Arnscheidt et al. (2025). Systemic contributions to global catastrophic risk. *Global Sustainability*, 8, e19. https://doi.org/10.1017/sus.2025.20. Supports a systems framing involving hazards, amplification, vulnerabilities and latent risk; authors explicitly describe the framework as simplified, not a complete causal model.
- A systemic risk assessment methodological framework for the global polycrisis (2025). *Nature Communications*, 16, 7382. https://doi.org/10.1038/s41467-025-62029-w. Supports methodological attention to inter-system propagation and case-based assessment.
- An interdisciplinary review of systemic risk factors leading up to existential risks (2024). *Progress in Disaster Science*, 22, 100326. https://doi.org/10.1016/j.pdisas.2024.100326. Supports interdisciplinary terminology and risk-factor synthesis.
- Hochrainer-Stigler et al. (2024). Managing systemic risk through transformative change: Combining systemic risk analysis with knowledge co-production. *One Earth*. https://doi.org/10.1016/j.oneear.2024.04.014. Supports combining systemic-risk analysis with stakeholder knowledge and transformative governance.
- Ciullo et al. (2025). Climate-driven systemic risk to the sustainable development goals. *PLOS Climate*. https://doi.org/10.1371/journal.pclm.0000564. Supports examination of cross-goal and climate-related systemic pathways.
- Schweizer & Juhola (2024). Navigating systemic risks: Governance of and for systemic risks. *Global Sustainability*. Supports governance analysis; consult full bibliographic record in the parent P05 review/source register before formal citation.

## 10. Status and next validation steps

This is a conceptual v0.1 map and research specification. It is not a validated network, a ranking of critical systems, a probability model or an official infrastructure assessment. Next steps: attach exact evidence passages to each documented edge; select two contrasting regional case studies; collect data on buffers and service restoration; test alternative network boundaries; and obtain independent review from infrastructure, supply-chain, ecological, health and governance specialists.
