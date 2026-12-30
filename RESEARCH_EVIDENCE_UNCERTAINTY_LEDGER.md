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


## 9. New case-A evidence records — 30 December 2026

### P05-E004 — Low cereal stocks amplified the 2007–2008 price response
- **Question:** P05 — How do buffers and vulnerabilities shape cross-system disruption?
- **Claim:** Low aggregate cereal stocks reduced the capacity of inventories to cushion production and demand shocks during the 2007–2008 food-price crisis.
- **Status:** SF — supported within the global cereal-market analysis examined; not a universal statement about every commodity or national reserve.
- **Sources:** S60 — FAO (2011), _Addressing High Food Prices_; S61 — Wright & Bobenrieth (2009), FAO _Food Outlook_ special feature.
- **Evidence locator:** S60, PDF lines 298–307 and 408–426; S61, sections “Consumption, stocks and their responses to price” and “Why were aggregate stocks low in 2007/2008?” at https://www.fao.org/4/ak341e/ak341e13.htm.
- **Scope:** Global cereal markets, especially wheat, maize and rice, during 2007–2008.
- **Limitations:** Aggregate stock estimates are imperfect; commodity-specific stock positions differed. S61 is a scholarly contribution hosted by FAO, not an official FAO position.
- **Contradictions / qualifiers:** Rice stocks were not unusually low in the same way as wheat stocks in 2007/08; avoid a uniform “all grains depleted” claim.
- **Next evidence:** Monthly commodity stock-to-use series and country-level reserve data.
- **Linked output:** P05_CASE_A_2007_2009_FOOD_ENERGY_CRISIS_RECONSTRUCTION.md.

### P05-E005 — Energy-market conditions transmitted to agricultural input costs
- **Question:** P05.
- **Claim:** Higher oil and energy prices increased agricultural production and delivery costs through fuel, irrigation, fertilizer and transport channels.
- **Status:** SF — supported as a documented transmission mechanism; the global magnitude is not estimated in the C10K reconstruction.
- **Sources:** S60 — FAO (2011); S62 — World Bank (2009); S63 — IMF (2008).
- **Evidence locator:** S60, PDF lines 411–420; S62, Chapter 2 section “The boom in agricultural prices reflects both high costs stemming from oil prices and increased demand from biofuels”; S63, July 2008 WEO update and related policy paper.
- **Scope:** Agricultural input and distribution channels; exposure differs by crop, production system and country.
- **Limitations:** Cost shares and pass-through are not uniform; do not generalize country examples as global coefficients.
- **Next evidence:** Crop- and region-specific energy/fertilizer cost series.
- **Linked output:** P05 case A reconstruction; P05 dependency map.

### P05-E006 — Export restrictions and panic buying amplified market stress
- **Question:** P05.
- **Claim:** Export restrictions, panic buying and hoarding during the 2007–2008 crisis disrupted international food markets and could intensify stress for import-dependent buyers.
- **Status:** SF — supported as an amplification mechanism; country- and commodity-specific effects require further tracing.
- **Sources:** S60 — FAO (2011); S61 — Wright & Bobenrieth (2009); S62 — World Bank (2009); S64 — UN (2008).
- **Evidence locator:** S60, PDF lines 305–307 and 458–462; S61, section “Why were aggregate stocks low in 2007/2008?”; S62, Chapter 3 discussion of multilateral and trade policies.
- **Scope:** International food trade, particularly cereal and rice markets, 2007–2008.
- **Limitations:** Policy announcements do not prove implementation or effect size; a complete chronology of national restrictions and trade volumes remains outstanding.
- **Next evidence:** Country-level restriction dates, affected products, export volumes, alternative suppliers and bilateral flows.
- **Linked output:** P05 case A reconstruction; P05 dependency map.

### P05-E007 — Household effects depended on local pass-through and net buyer/seller position
- **Question:** P05.
- **Claim:** The welfare effects of international food-price increases varied by domestic price transmission, household food-budget share, net food-buyer/seller position and rural/urban context.
- **Status:** SF — supported by World Bank and FAO analysis; individual-country effects remain heterogeneous.
- **Sources:** S60 — FAO (2011); S62 — World Bank (2009).
- **Evidence locator:** S60, PDF lines 437–446; S62, Chapter 3, “Higher food prices and poverty,” especially the discussion of consumption and income channels and regional differences.
- **Scope:** Developing-country household welfare during the 2005–2008 price increase.
- **Limitations:** World Bank poverty effects are model-based and assumption-dependent; FAO hunger estimates use a different concept and methodology and must not be conflated.
- **Next evidence:** Country household expenditure surveys, retail price series, social-protection coverage and nutrition outcomes.
- **Linked output:** P05 case A reconstruction.

### P05-E008 — The dominant role of financial speculation remains contested
- **Question:** P05.
- **Claim:** The evidence reviewed does not justify classifying financial speculation as the established principal cause of the 2007–2008 food-price crisis.
- **Status:** UC — unresolved/contested.
- **Sources:** S61 — Wright & Bobenrieth (2009); S63 — IMF (2008); contrasting interpretations should be added before stronger conclusions.
- **Evidence locator:** S61, introduction and conclusion; S63, IMF analysis distinguishing underlying commodity-price drivers from short-term financial effects.
- **Scope:** International grain and commodity markets during 2007–2008.
- **Limitations:** The available sources do not settle every commodity-specific or short-term market effect; S61 is not an official FAO position.
- **Next evidence:** Compare futures positions, inventories, cash-market basis, timing and alternative econometric studies.
- **Linked output:** P05 case A reconstruction; P05 uncertainty register.

## 10. Updated open evidence gaps

1. Build monthly commodity-level series for wheat, maize and rice, including stocks-to-use and trade availability.
2. Reconstruct country-level export restrictions and compare announced measures with observed trade flows.
3. Add contrasting country cases for import dependence, domestic production, currency and social-protection capacity.
4. Add alternative and counter-evidence on the financialization/speculation debate.
5. Separate hunger, poverty, malnutrition, food availability and household access measures in all future comparisons.
6. Complete full-text passage extraction for the IMF and UN sources before using them for detailed claims.


## 11. P05 Case B — 2021–2023 food–energy–fertilizer shock (30 December 2026)

### P05-E009 — The 2021–2022 escalation had pre-existing pandemic and input-market conditions
- **Question:** P05.
- **Claim:** Food and fertilizer market pressures were already present before February 2022; pandemic-era supply-chain disruption and higher energy/input costs formed part of the pre-escalation context.
- **Status:** S — supported as a documented pre-existing condition.
- **Sources:** S67 — FAO/IMF/WBG/WFP/WTO joint statement (15 July 2022); S69 — USDA ERS (18 September 2023); S66 — World Bank (26 April 2022).
- **Evidence locator:** S69, opening paragraphs reporting fertilizer prices in August 2021 and pandemic-related production and transport bottlenecks; S67, overview of pandemic-related supply-chain disruption.
- **Scope:** International food and fertilizer markets, 2020–2022; fertilizer evidence is product-specific.
- **Limitations:** Does not quantify the independent causal contribution of pandemic restrictions, energy prices or freight conditions.
- **Linked output:** P05 Case B reconstruction.

### P05-E010 — Energy and natural gas were material fertilizer-market transmission channels
- **Question:** P05.
- **Claim:** Higher energy and natural-gas prices contributed to fertilizer cost pressure, while fertilizer price and availability changes created potential downstream risks for agricultural production.
- **Status:** S — supported as a transmission mechanism; crop- and country-level yield effects remain unquantified here.
- **Sources:** S66 — World Bank (2022); S68 — joint statement (21 September 2022); S69 — USDA ERS (2023).
- **Evidence locator:** S66, lines describing natural gas raising fertilizer prices and fertilizer prices pressuring agricultural prices; S68, fertilizer producer shutdowns associated with high natural-gas prices; S69, fertilizer price and farmer-response sections.
- **Scope:** Fertilizer markets and agricultural input exposure, 2021–2023.
- **Limitations:** Nitrogen, phosphate and potash are distinct products; no universal input-to-yield coefficient is inferred.
- **Linked output:** P05 Case B reconstruction; P05 critical systems dependency map.

### P05-E011 — Export restrictions were a documented international market-amplification risk in 2022
- **Question:** P05.
- **Claim:** The five-institution joint statement reported export restrictions affecting more than 8 percent of global food trade and explicitly warned that trade restrictions can raise food prices.
- **Status:** S — supported as an aggregate institutional report and policy-risk mechanism.
- **Sources:** S67 — FAO/IMF/WBG/WFP/WTO joint statement (15 July 2022); S68 — second joint statement (21 September 2022); S70 — UNCTAD Black Sea Initiative page.
- **Evidence locator:** S67, overview and trade facilitation section; S68, trade policy recommendations.
- **Scope:** Global food trade measures in 2022.
- **Limitations:** Aggregate coverage does not identify the marginal price effect of each measure. Country-product implementation and trade-flow data are required for causal estimates.
- **Linked output:** P05 Case B reconstruction; future commodity-country-policy matrix.

### P05-E012 — International price easing did not imply immediate domestic affordability recovery
- **Question:** P05.
- **Claim:** International food prices eased from 2022 peaks, while domestic food prices continued to rise in many regions into 2023, consistent with delayed and heterogeneous pass-through.
- **Status:** S — supported at the multi-region institutional reporting level.
- **Sources:** S71 — IMF (2023); S68 — joint statement (21 September 2022); S70 — UNCTAD Black Sea Initiative page.
- **Evidence locator:** S71, summary of global prices by February 2023 and continuing domestic food-price increases; S68, statement that food remained beyond reach despite easing global prices.
- **Scope:** International and domestic food-price trends, 2022–2023.
- **Limitations:** Does not identify the country-specific contribution of exchange rates, retail distribution, wages, tariffs, subsidies or local production costs.
- **Linked output:** P05 Case B reconstruction.

## 12. Updated open evidence gaps

1. Harmonize monthly commodity, fertilizer, energy, freight and exchange-rate series across Case A and Case B.
2. Build a country-product-policy matrix and test announced restrictions against actual trade flows.
3. Distinguish global price indices, domestic consumer prices, food affordability and acute food insecurity.
4. Reconstruct Black Sea corridor and alternative-exporter volumes by commodity, month and destination.
5. Add full-text and dataset appraisal for the IMF, UNCTAD and GRFC sources before quantitative synthesis.
6. Do not calculate cross-case causal weights until definitions, baselines and coverage are harmonized.


## 13. P05 comparative synthesis — 2007–2009 and 2021–2023 (30 December 2026)

### P05-SYN-001 — Both historical cases show coupled food–energy–trade transmission, but are not equivalent
- **Question:** P05.
- **Synthesis:** The two case reconstructions identify interacting energy/input costs, trade policy, market flexibility and household vulnerability. The prominent configurations differ: low cereal stocks, harvest conditions and biofuel/feed substitution are more explicit in Case A; pandemic-era logistics, natural gas/fertilizer and Black Sea trade disruption are more explicit in Case B.
- **Status:** Synthesis of existing preliminary case documents; not an independent empirical observation and not a causal estimate.
- **Sources:** P05 Case A reconstruction; P05 Case B reconstruction; source records S01–S72 as cited in those documents.
- **Limitations:** Evidence depth differs by case; absence of a pathway from one reconstruction does not establish historical absence. The two periods have different baselines, market structures and data coverage.
- **Linked output:** P05 Comparative Evidence Matrix v0.1.

### P05-SYN-002 — International price normalization and household affordability recovery must be measured separately
- **Question:** P05.
- **Synthesis:** Both cases require separation of international commodity prices, domestic retail prices, household purchasing power and food-security outcomes. Case B explicitly documents continued domestic price pressure after international prices eased; Case A also documents heterogeneous domestic pass-through and distributional effects.
- **Status:** Synthesis supported by the two case source bases; country-specific timing and magnitude remain unmeasured.
- **Sources:** Case A World Bank/FAO sources; Case B IMF 2023, September 2022 joint statement and UNCTAD records (S68, S70, S71).
- **Limitations:** No harmonized country-month dataset assembled yet.
- **Linked output:** P05 Comparative Evidence Matrix v0.1.

### Open methodological gate

No cross-case causal weights, country rankings, resilience scores or forecasts are authorized until shared variable definitions, units, baselines, monthly coverage and source grades are harmonized. The next empirical task is a candidate-country data-coverage audit and commodity-series inventory.


## 14. P05 dataset source discovery — S73–S80 (30 December 2026)

### P05-DATA-001 — Core public data infrastructure identified; country-level coverage remains unverified
- **Question:** P05.
- **Finding:** Official public sources have been identified for domestic/international food prices (FAO FPMA), producer prices and food CPI (FAO), annual crop production (FAOSTAT), monthly bilateral commodity trade queries (UN Comtrade), international commodity price benchmarks (World Bank Pink Sheet), market-year commodity balances (USDA PSD), monthly exchange rates (IMF ER), and agricultural stress indicators (FAO GIEWS/ASIS).
- **Status:** Source-discovery finding, not a completed extraction or empirical panel.
- **Sources:** S73–S80.
- **Critical asymmetry:** FPMA was launched in 2009; domestic market-price coverage for the 2007–2008 part of Case A must be validated separately and may be incomplete. USDA PSD is updated monthly but generally provides marketing-year observations, not monthly values.
- **Limitations:** No country/commodity query matrix, observation counts, missingness estimates or data harmonization has yet been completed.
- **Linked output:** P05 Data Source Inventory and Country Coverage Audit v0.1.

### Open data-quality gate

Do not select or rank countries until actual source queries establish monthly coverage, units, definitions, revisions, missingness and comparability across both case windows. Do not treat source update cadence as observation frequency.


## 15. P05 country / commodity availability screen — 30 December 2026

### P05-DATA-002 — Dataset-level coverage and named FPMA national tools verified; series-level country coverage remains open
- **Question:** P05.
- **Finding:** Official FAO pages report more than 2,900 monthly domestic retail/wholesale food-price series across 126 countries in FPMA (as of January 2024), and list national FPMA tools for Costa Rica, El Salvador, Guatemala, Kyrgyzstan, Tajikistan, Uzbekistan, Yemen and Zimbabwe. FAOSTAT catalogue metadata confirms annual crop production coverage for 1961–2024, with production in tonnes, harvested area in hectares and yield in hg/ha. FAO Prices describes monthly/annual producer-price and CPI families. IMF ER metadata confirms annual, monthly and quarterly exchange-rate frequency. The World Bank Commodity Markets page lists monthly and annual commodity-price workbooks.
- **Status:** Publisher-metadata and named-tool availability verified; no country × commodity observation series has yet been counted or validated.
- **Sources:** S73–S80; official pages checked 30 December 2026: FAO FPMA, FAO GIEWS Data & Tools, FAO Prices, FAOSTAT catalogue, IMF ER, World Bank Commodity Markets.
- **Critical limitations:** FPMA began in March 2009, creating a likely asymmetry for domestic market-price evidence in 2007–2008. The eight listed national tools do not prove the presence or continuity of any specific staple series. IMF/Comtrade/Pink Sheet series-level coverage and units remain to be extracted. USDA PSD update frequency is not monthly observation frequency.
- **Method note:** UN Comtrade preview endpoint could not be inspected through the available public retrieval interface in this pass; no observation counts or country-product availability claims are made.
- **Linked output:** P05 Country / Commodity Data Availability Screen v0.1.
- **Decision:** No country selected or ranked. The next gate is actual series-level extraction and coverage counts.
