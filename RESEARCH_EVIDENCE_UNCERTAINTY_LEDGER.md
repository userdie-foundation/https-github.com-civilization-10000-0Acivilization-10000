# CIVILIZATION 10,000 — RESEARCH EVIDENCE & UNCERTAINTY LEDGER

**Document ID:** C10K-RESEARCH-EVIDENCE-LEDGER-001  
**Version:** 0.1 — operating template and initial records  
**Date:** 30 December 2026  
**Status:** Working research-control register; not a completed systematic evidence synthesis

## 1. Purpose

This ledger provides a traceable bridge between research questions, hypotheses, source material, supporting passages, contradictory evidence, uncertainty and decisions about the status of claims. It is intended to prevent references from being treated as proof merely because they appear in a bibliography.

The ledger is cumulative. Every material claim used in a research output should be traceable to one or more evidence records. A source can support one narrow claim while being insufficient for a broader claim.

## 2. Evidence-status vocabulary

| Status | Meaning | Permitted use |
|---|---|---|
| Established finding (EF) | Supported by convergent, methodologically credible evidence within a clearly defined scope | State with scope and relevant qualifications |
| Supported finding (SF) | Supported by one or more credible sources, but important limits or replication gaps remain | State with attribution and limits |
| Preliminary evidence (PE) | Early, indirect, limited or context-specific evidence | Describe as preliminary |
| Interpretation (IN) | Analytical synthesis or explanation derived from evidence | Label as interpretation; expose assumptions |
| Hypothesis (HY) | Testable proposition not yet adequately tested | Present as a question for research |
| Scenario assumption (SA) | Conditional premise used to explore a possible future or stress pathway | Keep explicitly conditional |
| Speculation (SP) | Claim with insufficient evidential basis for stronger classification | Do not present as factual conclusion |
| Unknown / contested (UC) | Evidence absent, conflicting, or unresolved | Report the uncertainty and competing positions |

These labels apply to claims, not whole publications. A paper may contain findings of different strengths.

## 3. Required evidence-record fields

Each record must contain:

- Evidence ID and date entered.
- Research domain and priority-question ID.
- Claim text, limited to one proposition.
- Claim type and current evidence status.
- Source ID from VERIFIED_SOURCE_REGISTER_2026.md.
- Full citation, persistent identifier and stable URL.
- Source type and method.
- Exact passage, page, section, table or figure supporting the claim.
- Geography, population, system boundary and time period.
- Whether evidence is direct, indirect or contextual.
- Key assumptions and alternative explanations.
- Contradictory, qualifying or null evidence.
- Methodological limitations, funding and conflicts where available.
- Confidence rationale and reviewer.
- What evidence would change the classification.
- Links to documents, hypotheses and decisions that rely on the claim.

No exact passage should be invented from an abstract or search snippet. If full text was not examined, mark the passage field as unavailable and limit the claim accordingly.

## 4. Initial linked records: P01

### P01-E001 — Human presence is not equivalent to effective oversight
- **Question:** P01 — Under what conditions does human oversight provide effective verification, intervention and accountability?
- **Claim:** The nominal presence of a human reviewer does not, by itself, demonstrate substantive verification or effective control.
- **Status:** SF — supported finding, scoped to the literature synthesized in the cited review.
- **Source:** S51 — Sebastian, G., Kodappully Ravy, D. & Sahadevan, J. (2026), Acta Psychologica 271, 108146. DOI https://doi.org/10.1016/j.actpsy.2026.108146.
- **Evidence locator:** Review synthesis of 99 publications; inspect the full article's results/discussion and supplementary materials before extracting a precise quotation or page-specific claim.
- **Scope:** AI-assisted decision-making across the studies included in that review; not a universal estimate across all sectors.
- **Limitations:** The review identifies a need to validate oversight diagnostics and behavioural accountability measures. Its synthesis does not validate the C10K indicator matrix.
- **Contradictions / qualifiers:** Human review may be effective in some well-designed contexts; the claim is not that human oversight is inherently ineffective.
- **Next evidence:** Field studies linking observed verification and intervention to independently adjudicated decision quality.
- **Linked output:** P01_HUMAN_OVERSIGHT_AI_REVIEW.md; P01_EFFECTIVE_HUMAN_OVERSIGHT_MEASUREMENT_MATRIX.md.

### P01-E002 — Trustworthiness requirements are lifecycle- and context-dependent
- **Question:** P01.
- **Claim:** Trustworthy public-sector AI decision-making involves multiple requirements and accountability dimensions across the system lifecycle.
- **Status:** SF — supported by a systematic review, with conceptual and coverage limitations.
- **Source:** S52 — Agbabiaka, Ojo & Connolly (2025), Technological Forecasting and Social Change, DOI https://doi.org/10.1016/j.techfore.2025.124076.
- **Evidence locator:** Review reports 18 aggregate requirements mapped to six trust dimensions and the OECD AI lifecycle; consult the full text for exact wording and mapping.
- **Scope:** Public-sector automated decision-making literature included by the review.
- **Limitations:** The review reports database, language and publication-type restrictions; proposed frameworks require empirical validation.
- **Contradictions / qualifiers:** Requirements and their priority may differ by legal, institutional and service context.
- **Next evidence:** Comparative implementation studies and evaluations of specific requirements in live public services.
- **Linked output:** P01 review and measurement matrix.

### P01-E003 — Human control can be framed beyond one-way supervision
- **Question:** P01.
- **Claim:** Human control may require lifecycle-oriented human–AI teaming concepts in addition to supervisory review.
- **Status:** IN — conceptual interpretation, not an established empirical outcome.
- **Source:** S53 — Tsamados, Floridi & Taddeo (2025), AI and Ethics 5, 1535–1548. DOI https://doi.org/10.1007/s43681-024-00489-4.
- **Evidence locator:** Conceptual comparison of supervision and teaming; verify the relevant sections in the full text before quoting.
- **Scope:** Conceptual analysis of human control of AI systems.
- **Limitations:** Conceptual framing does not establish that teaming is safer or more effective in every task.
- **Next evidence:** Comparative experiments and field studies that operationalize authority, mutual adaptation, verification and responsibility.
- **Linked output:** P01 review and measurement matrix.

## 5. Initial linked records: P05

### P05-E001 — Systemic risk can involve interacting hazards, amplification, vulnerabilities and latent risk
- **Question:** P05 — How do hazards, exposure, vulnerability, interdependence and response interact across critical systems?
- **Claim:** A systemic framing of global catastrophic risk should examine interactions among hazards, amplification, vulnerabilities and latent risk.
- **Status:** SF — supported as a proposed analytical framework, not a complete causal model.
- **Source:** S54 — Arnscheidt et al. (2025), Global Sustainability 8, e19. DOI https://doi.org/10.1017/sus.2025.20.
- **Evidence locator:** Framework sections describing the four elements; inspect the full text for exact passages and context.
- **Scope:** Interdisciplinary synthesis of systemic risk and global catastrophic risk.
- **Limitations:** Authors characterize the framework as simplified and not a complete causal model; post-collapse reasoning is speculative.
- **Contradictions / qualifiers:** Not every hazard propagates; buffers, substitution, governance and system boundaries alter outcomes.
- **Next evidence:** Case-based causal tracing of observed disruptions and cross-sector transmission.
- **Linked output:** P05_SYSTEMIC_RISK_RESILIENCE_REVIEW.md; P05_CRITICAL_SYSTEMS_DEPENDENCY_MAP.md.

### P05-E002 — Systemic risk assessment requires analysis of cross-system propagation
- **Question:** P05.
- **Claim:** A methodological assessment of polycrisis should consider how failures can cascade within and between systems.
- **Status:** SF — supported by a methodological framework and case discussion.
- **Source:** S55 — A systemic risk assessment methodological framework for the global polycrisis (2025), Nature Communications 16, 7382. DOI https://doi.org/10.1038/s41467-025-62029-w.
- **Evidence locator:** Framework and food/energy crisis case sections; inspect full text before recording exact passage or table.
- **Scope:** Methodological contribution and cases examined by the authors.
- **Limitations:** Case evidence does not establish universal dependency strengths or thresholds.
- **Next evidence:** Replication across regions and sectors with comparable definitions and service-level data.
- **Linked output:** P05 review and dependency map.

### P05-E003 — The initial critical-systems edge list is a research hypothesis set
- **Question:** P05.
- **Claim:** The 16 candidate edges in the C10K dependency map are not yet a fully verified global network.
- **Status:** IN — explicit methodological status of the C10K map.
- **Source:** C10K-P05-DEPENDENCY-MAP-001, version 0.1; source anchors S54–S59 in the verified source register.
- **Evidence locator:** Sections 1–3 and 10 of P05_CRITICAL_SYSTEMS_DEPENDENCY_MAP.md.
- **Scope:** Current C10K working model as of 30 December 2026.
- **Limitations:** Exact passages and case-specific evidence remain to be attached edge by edge.
- **Next evidence:** Two contrasting regional case studies; trace each edge to a source passage, geography, period, substitutability and buffer capacity.
- **Linked output:** P05_CRITICAL_SYSTEMS_DEPENDENCY_MAP.md.

## 6. Open evidence gaps and next actions

1. Retrieve and record exact passages and page/section locators for P01-E001 to P01-E003 and P05-E001 to P05-E002.
2. Add counter-evidence and boundary conditions rather than only supporting sources.
3. Link each P01 indicator to validation literature or label it clearly as a new candidate measure.
4. For P05, attach at least one direct source and one defined case to every edge labelled documented; downgrade any edge that cannot meet this test.
5. Add source-level quality appraisal: search coverage, selection process, study design, sample, measurement validity, reproducibility and conflicts.
6. Track changes in claim status with date, author, rationale and prior classification.

## 7. Integrity rules

- Do not upgrade a claim because multiple sources repeat the same uncited assertion.
- Distinguish a review's conclusion from the primary evidence it summarizes.
- Do not treat an institutional webpage as proof of a research result.
- Do not infer causation from correlation or scenario plausibility.
- Preserve negative, null and contradictory evidence.
- Never convert uncertainty into a precise probability without a defensible model and data.
- Keep source inclusion, evidence appraisal and institutional endorsement entirely separate.
- If exact source passages are unavailable, say so; do not fabricate quotations or page numbers.

## 8. Status statement

This ledger is an initial operating structure with six substantive records linked to P01 and P05. It is not a completed evidence synthesis. The next research pass should prioritize full-text passage verification, counter-evidence and case-level evidence for the dependency edges.
