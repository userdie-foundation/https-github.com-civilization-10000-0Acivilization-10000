# C10K — Source-Level Evidence Dossiers: R02, R03 and R05

**Document ID:** C10K-EVIDENCE-DOSSIERS-2027-01-02-001  
**Initiative:** CIVILIZATION 10,000  
**Version:** 0.1 — first structured extraction  
**Evidence cut-off:** 2 January 2027  
**Status:** Public-source desk research; not a systematic review, approved study, clinical assessment or institutional partnership.  
**Candidate scope:** C10K-R02 (human evolution), C10K-R03 (consciousness and intelligence), C10K-R05 (human activity beyond Earth).

## 1. Purpose and decision boundary

This dossier converts selected publications and institutional research material into traceable evidence records. It is designed to prevent a common failure in long-horizon research: turning a striking result, a large dataset or an institutional ambition into a conclusion stronger than the underlying evidence permits.

The unit of appraisal is the specific claim and the method used to support it—not the reputation of the journal, institution or research team.

This first extraction is deliberately bounded. It uses selected primary research, reviews and official programme material that provide concrete anchors for the three candidate questions. It does not claim exhaustive coverage of the literature, balanced global coverage, formal risk-of-bias scoring or a completed systematic review.

## 2. Evidence classification and confidence language

### 2.1 Source classes

| Code | Source class | What it can establish |
|---|---|---|
| PE | Peer-reviewed empirical study | Findings within the study design, sample, measurements and analysis |
| SR | Systematic review | A structured synthesis within its search, inclusion and appraisal limits |
| NR | Narrative review / perspective | A scholarly synthesis or argument; not a new pooled empirical result |
| TI | Theoretical / computational inference | Consequences of stated models and assumptions; not direct observation of the inferred past or mechanism |
| IP | Institutional programme source | Declared remit, research priorities, capabilities or programme design |
| PR | Preprint | A research claim not yet equivalent to peer-reviewed validation |

### 2.2 Confidence labels

The labels below are provisional judgements about a *specific claim*, not a universal quality score for a paper:

- **Established within scope:** directly supported by convergent evidence in the stated population or setting; generalization remains bounded.
- **Supported, with material limitations:** credible evidence exists, but design, sample, measurement or external validity constrain the inference.
- **Emerging:** promising early or single-line evidence requiring independent replication or broader validation.
- **Contested / underdetermined:** competing explanations or theories remain viable; available evidence does not discriminate decisively.
- **Not established:** the reviewed sources do not support the stronger claim sometimes inferred from them.

Do not assign numerical probabilities without a calibrated model and defensible base rates.

## 3. C10K-R02 — Human evolution, population history and adaptation

### R02-Q1. How can human evolutionary history be reconstructed without forcing a single-origin, single-wave or linear narrative?

#### E-R02-01 — Ancient southern African genomes

- **Source:** Malmström et al., “Homo sapiens-specific evolution unveiled by ancient southern African genomes,” *Nature* 650, 156–163 (2026). DOI: 10.1038/s41586-025-09811-4.
- **Source class:** PE.
- **Research object:** Whole-genome data from 28 ancient southern African individuals; six higher-coverage genomes; dated approximately 10,200 to 150 calibrated years before present.
- **Method signal:** Ancient human remains were sampled at South African collections; 20 remains underwent AMS radiocarbon dating; genome sequencing and population-genetic comparisons were used to characterize ancestry and variation.
- **Reported finding:** The authors report ancient southern African genomic variation outside the range observed in present-day human populations for individuals older than 1,400 calibrated years BP, with evidence of long-term regional population continuity and later gene-flow changes.
- **What this supports:** Ancient DNA can expose temporal and regional population structure not recoverable from modern genomes alone. Human evolutionary history must account for geographically differentiated populations and changing patterns of gene flow.
- **What it does not establish:** It does not identify a single birthplace or complete origin model for Homo sapiens; it does not show that one region alone accounts for human origins; it does not allow direct inference of complex behavioural or cognitive phenotypes from the observed variants.
- **Limitations / bias checks:** Sample count is modest and geographically concentrated; preservation and archaeological sampling are non-random; genomic coverage varies; inferred demographic history depends on reference populations and model assumptions. The 28 individuals cannot represent all African population diversity.
- **Provisional claim status:** Supported, with material geographic and sampling limitations.
- **C10K next test:** Compare ancient genomic series from multiple African regions with archaeology, palaeoenvironmental data and fossil chronology; explicitly model missingness and sample-selection processes.
- **Source:** https://www.nature.com/articles/s41586-025-09811-4

#### E-R02-02 — Large-scale ancient DNA time series and directional selection in West Eurasia

- **Source:** “Ancient DNA reveals pervasive directional selection across West Eurasia,” *Nature* 654, 419–428 (published 15 April 2026). DOI: 10.1038/s41586-026-10358-1.
- **Source class:** PE.
- **Research object:** 15,836 ancient West Eurasians, including 10,016 newly reported individuals, spanning approximately 18,000 years; analysis also uses modern reference data.
- **Method signal:** A time-series method tests for consistent allele-frequency trends to distinguish directional selection from changes caused by migration, population structure or other evolutionary processes. The paper estimates selection coefficients at 9.7 million variants.
- **Reported finding:** The authors report hundreds of alleles affected by directional selection during the past ten millennia. They also report changes in combinations of alleles that predict some complex traits in contemporary industrialized populations.
- **What this supports:** Large, temporally structured ancient-DNA datasets can improve detection of allele-frequency changes and help separate selection from population movement more rigorously than cross-sectional data alone.
- **What it does not establish:** Contemporary polygenic scores are not direct measurements of historical phenotype, intelligence, social status or past reproductive fitness. The authors explicitly note that the relationship between present-day predicted traits and past adaptive phenotypes remains unclear.
- **Limitations / bias checks:** Geographic scope is West Eurasia, not humanity globally; ancient DNA preservation and sampling are uneven; imputation and modern reference panels introduce assumptions; selection, migration and population structure remain analytically difficult to separate. Trait prediction must not be translated into deterministic claims about populations.
- **Provisional claim status:** Supported for the method and observed allele-frequency patterns within the sampled region; not established for broad claims about historical complex phenotypes.
- **C10K next test:** Seek independent replication across regions and datasets; compare alternative demographic models; audit polygenic-score portability and avoid ecological or population-level essentialism.
- **Sources:** https://www.nature.com/articles/s41586-026-10358-1 ; https://pubmed.ncbi.nlm.nih.gov/41986721/

#### E-R02-03 — Deep ancestral structure inferred with a structured coalescent model

- **Source:** Cousins, Scally & Durbin, “A structured coalescent model reveals deep ancestral structure shared by all modern humans,” *Nature Genetics* 57, 856–864 (2025). DOI: 10.1038/s41588-025-02117-1.
- **Source class:** PE / TI (empirical genomic application of a model-based inference).
- **Method signal:** The authors introduce a coalescent-based hidden Markov model, COBRAA, which explicitly represents ancestral population split-and-rejoin structure; the model is applied to simulated and real data across species.
- **Reported finding:** The authors infer an extended period of ancestral structure, proposing a divergence around 1.5 million years ago and admixture around 300 thousand years ago, with an estimated contribution ratio near 80:20.
- **What this supports:** Explicit structured demographic models can test alternatives to simplified population-tree narratives and make model assumptions visible.
- **What it does not establish:** The inferred split dates and ancestry proportions are not direct observations of ancient populations. They are conditional estimates produced by a particular model and data configuration.
- **Limitations / bias checks:** Model identifiability; sensitivity to mutation and recombination assumptions; possible alternative demographic histories; fit-to-data does not prove uniqueness. The estimates require independent model comparison and replication.
- **Provisional claim status:** Emerging model-based inference; not a settled account of Homo sapiens origins.
- **C10K next test:** Compare COBRAA with alternative demographic frameworks on shared datasets and simulations; publish sensitivity analyses and posterior predictive checks.
- **Source:** https://www.nature.com/articles/s41588-025-02117-1

### R02 synthesis

The evidence supports a plural, regionally structured and dynamically connected account of human population history. It does not justify a simple linear story or deterministic claims about the future biological direction of humanity. Ancient DNA now allows more direct temporal observation, but the inference remains bounded by preservation, geographic coverage, demographic models and the gap between genetic variation and complex phenotypes.

**Priority gap:** African coverage beyond a small number of intensively sampled regions, followed by balanced comparative work across Asia, Oceania, the Americas and other underrepresented regions. Any future work on population differences must use strict anti-essentialist interpretation, protect sensitive data and avoid converting population statistics into claims about individual capability or worth.

## 4. C10K-R03 — Consciousness, measurement and intelligence

### R03-Q1. Which neural and physiological findings discriminate between theories of consciousness, and what can they actually establish?

#### E-R03-01 — Preregistered adversarial test of IIT and GNWT

- **Source:** “Adversarial testing of global neuronal workspace and integrated information theories of consciousness,” *Nature* 642, 133–142 (published 30 April 2025). DOI: 10.1038/s41586-025-08888-1.
- **Source class:** PE; open-science adversarial collaboration.
- **Research object:** 256 human participants viewing suprathreshold visual stimuli for variable durations.
- **Methods:** Functional MRI, magnetoencephalography and intracranial EEG; proponents and a theory-neutral consortium preregistered divergent predictions and interpretation criteria.
- **Reported findings:** Information about conscious visual content was found across visual, ventrotemporal and inferior frontal regions. Some results aligned with parts of both theories, while other results challenged central predictions: absence of sustained posterior synchronization challenged a key IIT claim; lack of the predicted prefrontal ignition at stimulus offset and limited representation of some conscious dimensions challenged aspects of GNWT.
- **What this supports:** Preregistered adversarial collaboration can make theories expose themselves to risky, discriminating tests. The results provide meaningful constraints on particular neural predictions.
- **What it does not establish:** The experiment does not prove that either theory is wholly true or false; it does not provide a complete account of phenomenal consciousness; it does not settle consciousness in animals or AI.
- **Limitations / bias checks:** Visual perception is a restricted operational domain; no experiment can exhaust phenomenological richness; intracranial electrode coverage is clinically determined and spatially uneven; the authors identify residual task-engagement and measurement limitations. Some findings are modality-dependent or inconclusive.
- **Provisional claim status:** Strong evidence that selected predictions of both theories require refinement; the broader theoretical dispute remains contested.
- **C10K next test:** Replicate across sensory modalities, states and populations; predefine cross-modal evidence integration; include theory-neutral constructs and competing explanatory models.
- **Sources:** https://www.nature.com/articles/s41586-025-08888-1 ; https://pubmed.ncbi.nlm.nih.gov/ (article indexed by DOI above)

#### E-R03-02 — Covert physiological measures of consciousness

- **Source:** Kronemer, Bandettini & Gonzalez-Castillo, “Sleuthing subjectivity: a review of covert measures of consciousness,” *Nature Reviews Neuroscience* 26, 476–496 (published 23 May 2025). DOI: 10.1038/s41583-025-00934-1.
- **Source class:** NR.
- **Research scope:** Human physiological indicators that may provide information when overt behavioural report is absent, unreliable or incompatible with the experiment.
- **Methods reviewed:** Eye, skin, respiratory and cardiac signals, with discussion of their relationship to conscious versus unconscious processing.
- **What this supports:** Reportability is not identical to experience; physiological channels may contribute useful evidence when behavioural report is unavailable.
- **What it does not establish:** No single covert signal is a direct readout of subjective experience. Physiological correlates can arise from unconscious processing, arousal, autonomic regulation or other mechanisms.
- **Limitations / bias checks:** Review-level conclusions depend on the included literature and construct definitions; candidate measures need independent validation, calibration across populations and explicit false-positive/false-negative analysis.
- **Provisional claim status:** Emerging measurement toolbox; no universal biomarker established.
- **C10K next test:** Build a construct-by-measurement matrix that separates wakefulness, arousal, conscious access, phenomenal content, metacognition and reportability.
- **Source:** https://www.nature.com/articles/s41583-025-00934-1

#### E-R03-03 — AI-assisted mechanistic modelling in disorders of consciousness

- **Source:** Toker et al., “Adversarial AI reveals mechanisms and treatments for disorders of consciousness,” *Nature Neuroscience* 29, 964–977 (2026). DOI: 10.1038/s41593-026-02220-4; PMID: 41876853.
- **Source class:** PE.
- **Research object:** More than 680,000 ten-second neuroelectrophysiology samples; validation across 565 patients, healthy volunteers and animals; additional mechanistic checks include diffusion MRI in 51 patients with disorders of consciousness, RNA sequencing from tissue of six human coma patients and a rat stroke model.
- **Method signal:** A generative adversarial AI framework combines neural-network pattern detection with interpretable neural-field models to generate and test mechanistic hypotheses.
- **Reported finding:** The framework reproduced known responses and generated mechanistic predictions; two predictions received supporting evidence from the additional patient/tissue/animal analyses. The study also identifies a possible intervention target for further evaluation.
- **What this supports:** AI can be used as a hypothesis-generation and mechanistic modelling tool in clinical neuroscience when its outputs are tested against independent biological evidence.
- **What it does not establish:** The model does not demonstrate machine consciousness. Clinical classification of conscious/comatose brain states is not equivalent to explaining subjective experience. It does not establish the safety or efficacy of a proposed intervention.
- **Limitations / bias checks:** Heterogeneous data sources and species; dependence on clinical labels and sampling; small tissue-validation subsets; model assumptions and generalization require external replication. The intervention signal is not equivalent to a completed controlled clinical trial.
- **Provisional claim status:** Emerging, with multiple convergent validation layers but important translational limits.
- **C10K next test:** Independent replication; prospective validation; calibration and subgroup performance audits; causal intervention testing; explicit separation of clinical state classification from phenomenal consciousness.
- **Sources:** https://www.nature.com/articles/s41593-026-02220-4 ; https://pubmed.ncbi.nlm.nih.gov/41876853/

#### E-R03-04 — Construct-based and data-driven approaches beyond grand-theory competition

- **Source:** Overgaard et al., “There can be more to consciousness research than theory testing,” *Communications Psychology* 3, 172 (2025).
- **Source class:** NR / perspective.
- **Reported argument:** The authors propose a more iterative, construct-based and data-driven approach to build cumulative evidence rather than allowing the field to depend exclusively on competition among grand theories.
- **C10K relevance:** Supports the methodological option of combining theory tests with finer-grained empirical building blocks.
- **Limitations:** This is a scholarly argument, not an empirical demonstration that one research strategy is superior.
- **Source:** https://www.nature.com/articles/s44271-025-00357-9

### R03 synthesis

Three separate questions must not be collapsed:

1. Can a system be clinically classified as awake, unresponsive or in a disorder-of-consciousness state?
2. Which neural or physiological processes correlate with conscious access, content or report?
3. What, if anything, establishes the presence and nature of subjective experience?

The 2025 adversarial collaboration shows that theory-specific predictions can be challenged without settling the entire consciousness problem. The 2026 AI study shows that machine learning can assist mechanistic research into human and animal brain states; it is not evidence that the AI system itself is conscious.

**Priority gap:** A common construct ontology and evidence protocol that prevents behavioural performance, verbal self-report, neural complexity, physiological arousal and subjective experience from being treated as interchangeable.

## 5. C10K-R05 — Human biology and operational constraints beyond Earth

### R05-Q1. Which biological risks are established for spaceflight, and which remain uncertain for long-duration deep-space missions?

#### E-R05-01 — NASA Biological & Physical Sciences / Precision Health programme

- **Source:** NASA Science, “Precision Health — Leveraging space to unlock the secrets of aging and disease”; page last updated 30 November 2026.
- **Source class:** IP.
- **Institutional statement:** NASA identifies bone and muscle loss, immune function, microbiome changes and other biological responses as relevant spaceflight stressors. The programme describes research into physiological, cellular and genetic changes and the short- and long-term risks of prolonged exploration beyond low Earth orbit.
- **Specific programme examples:** AVATAR organ-on-a-chip research; microbiome of the built environment; bone-loss investigations; antimicrobial-resistance studies; nervous-system stem-cell work.
- **What this supports:** Human spaceflight biology is an active, multidisciplinary research programme with an explicit translational focus on crew health and deep-space risk mitigation.
- **What it does not establish:** A programme page is not proof that all risks have been quantified or that proposed countermeasures are validated for long-duration missions. Organ-chip and model-system results are not direct human clinical outcomes.
- **Limitations / bias checks:** Distinguish mission plans, ongoing experiments, completed experiments and demonstrated clinical outcomes. Separate low-Earth-orbit exposure from lunar, Martian and interplanetary conditions.
- **Provisional claim status:** Established as an institutional research priority; efficacy of individual countermeasures must be assessed study by study.
- **C10K next test:** Link each stated risk to the best available human flight evidence, analogue evidence, animal/cell model and countermeasure trial.
- **Sources:** https://science.nasa.gov/biological-physical/precision-health/ ; https://science.nasa.gov/biological-physical/explore-the-bps-science-road-map/

#### E-R05-02 — Astroimmunology review

- **Source:** “Astroimmunology: the effects of spaceflight and its associated stressors on the immune system,” *Nature Reviews Immunology* (published 16 October 2025). DOI: 10.1038/s41577-025-01226-6.
- **Source class:** NR.
- **Reported synthesis:** Spaceflight stressors—including microgravity and galactic cosmic radiation—and mission-associated variables such as psychological stress and altered circadian rhythms can affect immune-cell biology. The review also discusses host–microbiome interactions and susceptibility to opportunistic pathogens or viral reactivation.
- **Key uncertainty:** The combined effects of multiple stressors during actual spaceflight remain less understood than the effects of individual stressors studied in isolation or in ground analogues.
- **What this supports:** Mission health risk is a coupled-systems problem; immune function cannot be assessed solely through one stressor or one biomarker.
- **What it does not establish:** It does not provide a validated quantitative prediction of infection risk for a specific future Mars mission or prove that a particular countermeasure is sufficient.
- **Limitations / bias checks:** Heterogeneity of mission duration, crew selection, sampling schedules, stressor combinations and ground analogues; small human astronaut cohorts; difficulty separating spaceflight effects from operational and individual factors.
- **Provisional claim status:** Supported synthesis with important external-validity limits.
- **C10K next test:** Prospective multi-omics and longitudinal monitoring; integrate radiation, gravity, sleep/circadian, stress, microbiome and infection outcomes; harmonize protocols across missions.
- **Source:** https://www.nature.com/articles/s41577-025-01226-6

#### E-R05-03 — Systematic review of microgravity-related human brain effects

- **Source:** “Neurobiological effects of microgravity on the human brain: a systematic review of spaceflight and analog studies,” *Life Sciences in Space Research* (2026; search through 8 April 2026).
- **Source class:** SR.
- **Research object:** 33 human studies covering actual spaceflight, simulated microgravity, acute microgravity and intracranial-pressure-focused investigations.
- **Reported synthesis:** The review describes changes in brain position and cerebrospinal-fluid distribution, white-matter measures, regional grey-matter measures, functional connectivity and selected biomarkers. It notes partial reversibility for some findings and incomplete recovery for others.
- **What this supports:** Human spaceflight and analog exposures are associated with measurable central nervous system adaptations across multiple modalities.
- **What it does not establish:** The review explicitly cautions that these findings are not definitive evidence of irreversible neural injury or neurodegeneration.
- **Limitations / bias checks:** Small cohorts, heterogeneous protocols, different exposure types, inconsistent follow-up timing and methodological differences. Actual flight and ground analogues must not be pooled as if they were identical exposures.
- **Provisional claim status:** Supported, with material limitations; causal and long-term clinical implications remain uncertain.
- **C10K next test:** Longitudinal, multimodal follow-up before, during and after flight; standardized measures; larger pooled cohorts; targeted countermeasure trials.
- **Source:** https://www.sciencedirect.com/science/article/pii/S2214552426001215

#### E-R05-04 — Review of cardiovascular and nervous-system effects of microgravity

- **Source:** Alzaabi et al., “Review of microgravity’s impact on cardiovascular and nervous systems in space exploration,” *npj Microgravity* 11, 77 (published 30 October 2025).
- **Source class:** NR.
- **Reported synthesis:** The review describes fluid shifts, cardiac remodelling and autonomic changes associated with microgravity, including post-flight orthostatic intolerance.
- **C10K relevance:** Cardiovascular and nervous-system risks are coupled and should be assessed together with exercise, fluid regulation, vestibular adaptation and operational demands.
- **Limitations:** As a review, it does not replace primary longitudinal data; exposure durations and countermeasure protocols vary.
- **Source:** https://www.nature.com/articles/s41526-025-00534-4

### R05 synthesis

Human spaceflight has already demonstrated that altered gravity and the space environment affect multiple physiological systems. The critical unresolved question is not whether spaceflight has biological effects, but how combined stressors, mission duration, destination, individual variation and countermeasures interact during missions beyond low Earth orbit.

**Priority gap:** Integrated human evidence for long-duration missions, especially combined radiation–gravity–immune–neurovascular effects, and the degree to which countermeasures maintain function over mission-relevant timescales.

## 6. Cross-domain claim–evidence–uncertainty matrix

| Claim under consideration | Supporting evidence | Counter-evidence / qualification | Current status | Next discriminating step |
|---|---|---|---|---|
| Human evolution is best represented as a single linear population history | Ancient and modern genomic methods can reconstruct ancestry and gene flow | Ancient southern African genomes and structured coalescent models reveal regional structure and complex histories; sample gaps remain | Not established | Region-balanced ancient DNA, archaeology and model comparison |
| Ancient DNA can reveal selection through time | 15,836-person West Eurasian time-series study | Geographic scope and polygenic-score interpretation constrain generalization | Supported within sampled scope | Replication outside West Eurasia; demographic sensitivity tests |
| One current consciousness theory has been decisively confirmed | Some theory predictions align with selected results | The 2025 preregistered test challenged key predictions of both IIT and GNWT | Contested / underdetermined | Replication and cross-modal tests with theory-neutral measures |
| Physiological signals can identify consciousness without report | Review identifies eye, skin, respiratory and cardiac candidate measures | Signals may track unconscious processing, arousal or autonomic states | Emerging | Prospective validation and false-positive/negative analysis |
| AI can help discover mechanisms in disorders of consciousness | 2026 study links AI modelling to several independent biological checks | It studies human/animal brain states; does not demonstrate AI subjective experience or treatment efficacy | Emerging | Independent prospective replication and controlled intervention studies |
| Long-duration spaceflight presents multi-system human health risks | NASA programmes and reviews cover bone, muscle, immune, cardiovascular and CNS effects | Human samples are small; combined stressors and deep-space external validity remain uncertain | Supported with limitations | Harmonized longitudinal multi-omics and countermeasure trials |
| Existing LEO evidence proves safe human settlement on Mars | None of the reviewed sources establishes this | Mission duration, radiation, gravity, isolation, life support and operational context differ | Not established | Integrated mission-specific risk and systems validation |

## 7. Research questions to carry forward

### R02 — Human evolution
1. Which conclusions about human population history remain stable across alternative demographic models?
2. How can missing geographic and temporal sampling be quantified rather than merely acknowledged?
3. What is the boundary between observed genetic adaptation and claims about complex phenotypes?
4. How can ancient DNA, archaeology, palaeoecology and fossil evidence be integrated without allowing one source type to dominate?

### R03 — Consciousness
1. Which constructs are being measured in each experiment: wakefulness, access, content, report, metacognition or phenomenal experience?
2. Which results distinguish theories rather than merely fit several theories?
3. How should evidence from clinical populations, healthy participants, animal models and computational systems be combined?
4. What evidence would justify attributing sentience or moral status to a non-human or artificial system, and what uncertainty threshold is ethically acceptable?

### R05 — Space and human futures
1. Which physiological risks scale nonlinearly with mission duration or combined stressors?
2. Which countermeasures have demonstrated human efficacy, and for what duration and environment?
3. What evidence from low Earth orbit can and cannot be extrapolated to partial gravity, deep-space radiation and long isolation?
4. What integrated data architecture is required to detect delayed or interacting health effects?

## 8. Minimum extraction record for the next research pass

Every new source added to these dossiers must record:

- DOI, PMID, dataset accession or stable institutional URL;
- exact title, authors, venue, publication date and correction/retraction status;
- source class (PE, SR, NR, TI, IP, PR);
- study design, sample or research object, geography and time coverage;
- operational definitions and measurement instruments;
- reported result, effect estimate and uncertainty where available;
- author-stated limitations and independent appraisal;
- counter-evidence and plausible alternative explanations;
- funding and conflicts of interest where disclosed;
- relevance to a named C10K research question;
- provisional claim status and next discriminating test.

A URL resolving is not enough to call a source verified. Bibliographic identity, source class, date, method, claim-to-source fit and limitations must be checked.

## 9. Priority actions

1. **R02:** expand ancient-genome coverage beyond West Eurasia and selected southern African samples; build a dataset and sampling-bias map before proposing a global synthesis.
2. **R03:** connect the existing theory prediction register to the evidence records above; add a construct-to-measurement matrix and an explicit AI-consciousness inference firewall.
3. **R05:** build a mission-stressor matrix separating actual human flight, ground analogues, animal studies, organ-chip studies and engineering models.
4. For all three candidates, prepare reproducible search strings, inclusion/exclusion criteria and a source log before calling the work a systematic or scoping review.
5. Keep all candidates at desk-research status until governance approval, qualified contributors, lawful data access, resources and independent review are documented.

## 10. Integrity and ethical safeguards

- Population-level genetic findings must not be used to rank populations, infer individual worth or make deterministic claims about intelligence or behaviour.
- Clinical consciousness classifiers must not be treated as direct measurements of subjective experience without a validated inference bridge.
- AI performance on neural data is not evidence that the AI itself is conscious.
- Spaceflight risk evidence must not be inflated into either claims of inevitable harm or claims of established safety for future settlements.
- Do not imply that C10K has contacted, partnered with or received endorsement from any institution cited here.
- Do not imply that these desk-research dossiers are funded, staffed, approved or peer-reviewed by an independent C10K scientific council.

## 11. References

### R02 — Human evolution
1. Malmström et al. (2026), *Nature* 650, 156–163. DOI: 10.1038/s41586-025-09811-4. https://www.nature.com/articles/s41586-025-09811-4
2. “Ancient DNA reveals pervasive directional selection across West Eurasia” (2026), *Nature* 654, 419–428. DOI: 10.1038/s41586-026-10358-1. https://www.nature.com/articles/s41586-026-10358-1
3. Cousins, Scally & Durbin (2025), *Nature Genetics* 57, 856–864. DOI: 10.1038/s41588-025-02117-1. https://www.nature.com/articles/s41588-025-02117-1

### R03 — Consciousness
4. “Adversarial testing of global neuronal workspace and integrated information theories of consciousness” (2025), *Nature* 642, 133–142. DOI: 10.1038/s41586-025-08888-1. https://www.nature.com/articles/s41586-025-08888-1
5. Kronemer, Bandettini & Gonzalez-Castillo (2025), *Nature Reviews Neuroscience* 26, 476–496. DOI: 10.1038/s41583-025-00934-1. https://www.nature.com/articles/s41583-025-00934-1
6. Toker et al. (2026), *Nature Neuroscience* 29, 964–977. DOI: 10.1038/s41593-026-02220-4. https://www.nature.com/articles/s41593-026-02220-4
7. Overgaard et al. (2025), *Communications Psychology* 3, 172. https://www.nature.com/articles/s44271-025-00357-9

### R05 — Space biology and physiology
8. NASA Science, Precision Health, page last updated 30 November 2026. https://science.nasa.gov/biological-physical/precision-health/
9. NASA Science, Explore the BPS Science Road Map. https://science.nasa.gov/biological-physical/explore-the-bps-science-road-map/
10. “Astroimmunology: the effects of spaceflight and its associated stressors on the immune system” (2025), *Nature Reviews Immunology*. DOI: 10.1038/s41577-025-01226-6. https://www.nature.com/articles/s41577-025-01226-6
11. “Neurobiological effects of microgravity on the human brain: a systematic review of spaceflight and analog studies” (2026), *Life Sciences in Space Research*. https://www.sciencedirect.com/science/article/pii/S2214552426001215
12. Alzaabi et al. (2025), *npj Microgravity* 11, 77. DOI: 10.1038/s41526-025-00534-4. https://www.nature.com/articles/s41526-025-00534-4

---

**Document status:** Initial source-level evidence extraction complete for selected anchors only. The next step is reproducible, region-balanced and methodologically appraised review work. This document does not establish a comprehensive evidence base or approve any candidate study.
