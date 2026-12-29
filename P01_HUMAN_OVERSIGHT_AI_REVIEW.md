# C10K — P01: HUMAN OVERSIGHT, CONTROL AND ACCOUNTABILITY IN AI-ASSISTED DECISION-MAKING

**Document ID:** C10K-P01-REVIEW-001  
**Version:** 0.1 — preliminary evidence review  
**Date:** 29 December 2026  
**Priority:** P01 / D2-Q04  
**Status:** Desk-based scoping synthesis; not a registered systematic review.

## Executive finding

The central finding of the literature located for this scoping review is that **the formal presence of a human in an AI workflow is not, by itself, evidence of meaningful human control**. Effective oversight is a socio-technical property: it depends on whether the human has relevant competence, sufficient information and time, clear authority, practical ability to intervene, and an organization that supports verification and accepts responsibility.

The strongest directly relevant source located is a November 2026 systematic review of 99 publications. It integrates trust, reliance, verification, intervention, override and accountability, and explicitly reports that nominal human involvement does not guarantee substantive control. Its framework is useful, but the authors themselves identify a need to validate oversight diagnostics and behavioural accountability measures. A 2025 systematic review focused on public-sector automated decision-making identifies 18 aggregate trustworthiness requirements and emphasizes context sensitivity and multiple forms of accountability; it also warns that its framework remains conceptual and needs empirical testing.

**Research implication for CIVILIZATION 10,000:** move beyond the binary question “human in the loop or not?” and evaluate the complete decision episode: system output, human interpretation, independent verification, decision authority, intervention opportunity, traceability, appeal and post-deployment learning.

## 1. Scope and review question

**Primary question:** Under what technical, human, task and organizational conditions does human oversight of AI-assisted decisions provide effective verification, intervention and accountability?

Subquestions:
1. What observable behaviours distinguish substantive oversight from passive approval?
2. How do task stakes, time pressure, operator expertise and system uncertainty affect reliance and override?
3. What information and interface features enable independent verification?
4. Who has authority to stop, reverse or escalate an AI-supported decision?
5. How can institutions demonstrate traceability, responsibility and learning after an error?

**Scope boundary:** AI-assisted decision-making in organizational and public-service settings, with relevant conceptual work on human control of foundation-model systems. This review does not assess military targeting systems in operational detail, nor does it make claims about the consciousness or moral status of AI.

## 2. Evidence base located

### 2.1 Recent systematic review of oversight and accountability

Sebastian, Ravy and Sahadevan (2026), *Acta Psychologica*, 271, 108146, DOI: https://doi.org/10.1016/j.actpsy.2026.108146.

The review reports a synthesis of 99 studies, using PRISMA 2020, with searches in Scopus and IEEE Xplore in July 2026, backward citation searching and an October 2026 update. The included decision processes cover humans accepting, modifying, verifying, rejecting or overriding AI outputs. The proposed TRAC process framework links AI-, human-, task- and organization-level antecedents to trust calibration, cognitive offloading, reliance, substantive evaluation, intervention and responsibility outcomes.

**What it supports:** oversight must be assessed as a process, not as a staffing checkbox. Trust calibration, verification behaviour, decision authority and organizational support matter.

**What it does not establish:** a universal causal model; a validated single score for oversight quality; proof that one intervention works across all sectors. The review notes that diagnostic and behavioural accountability measures still require validation. The study-level extraction workbook is described as supplementary material available on request, so independent re-analysis of every included study is not claimed here.

Publisher record: https://www.sciencedirect.com/science/article/pii/S0001691826019487  
Bibliographic record: https://pubmed.ncbi.nlm.nih.gov/43077888/

### 2.2 Trustworthy AI-enabled public-sector decisions

Agbabiaka, Ojo and Connolly (2025), *Technological Forecasting and Social Change*, article 124076, DOI: https://doi.org/10.1016/j.techfore.2025.124076.

This systematic review identifies 18 aggregate trustworthiness requirements, maps them to six dimensions of trust, and relates them to the OECD AI system lifecycle. It highlights context sensitivity, feedback, policy learning and multiple forms of accountability.

**What it supports:** trustworthiness is lifecycle-wide and context-dependent; accountability and transparency cannot be reduced to model accuracy.

**Limitations reported by the authors:** the review searched Scopus and Web of Science, included journal articles and conference papers, used English-language studies, and excluded books, chapters and grey literature. Its proposed frameworks are conceptual and require empirical validation in real decision-making contexts.

Publisher record: https://www.sciencedirect.com/science/article/pii/S0040162525001076

### 2.3 Human control: supervision and teaming

Tsamados, Floridi and Taddeo (published online 2024; journal volume 2025), *AI and Ethics*, 5, 1535–1548, DOI: https://doi.org/10.1007/s43681-024-00489-4.

The authors compare supervisory human control with human–machine teaming, focusing on foundation models and examples from defence and security. They argue that control is better understood through collaborative agency in a multi-agent system than as exclusive human supervision. They also distinguish control before, during and after deployment and stress the need to connect theory with real operational behaviour.

**What it supports:** a static “human approval” gate is an incomplete model of control; system updates, interaction patterns and post-deployment governance matter.

**Limitations:** conceptual review with domain emphasis on defence and security; transfer to health, public administration, education or other sectors requires contextual testing.

Publisher record: https://link.springer.com/article/10.1007/s43681-024-00489-4

## 3. Integrated analytical model

The reviewed literature supports a five-layer model for evaluating meaningful oversight.

| Layer | Core question | Observable evidence |
|---|---|---|
| A. System properties | Does the system expose uncertainty, provenance, limits and failure signals? | Calibration, uncertainty communication, logs, version history, known-limit disclosures |
| B. Human capability | Can the operator understand and independently assess the output? | Training, domain competence, access to source evidence, demonstrated verification skill |
| C. Decision conditions | Is there time, information and a genuine choice to accept, modify, reject or defer? | Workload, time pressure, interface friction, override availability and use |
| D. Organizational authority | Is someone clearly accountable and empowered to intervene? | Named decision owner, escalation route, stop authority, appeal and incident procedures |
| E. Lifecycle governance | Are decisions traceable, audited and improved after deployment? | Pre-deployment assessment, monitoring, incident review, audit trails, policy updates |

This is a proposed synthesis for testing, not a validated measurement instrument.

### 3.1 Necessary distinctions

- **Human presence:** a person is included somewhere in the workflow.
- **Human review:** a person sees or checks an output.
- **Meaningful oversight:** a person has competence, information, time and authority to challenge the output.
- **Effective control:** intervention is operationally possible and can change the system's behaviour or the decision outcome.
- **Accountability:** responsibilities and consequences are traceable across the people and organizations that design, deploy, operate and govern the system.

These categories must not be treated as synonyms.

## 4. Candidate failure mechanisms

The literature supports examining, rather than presuming, the following mechanisms:

1. **Automation bias / cognitive offloading:** a decision-maker accepts a recommendation without adequate independent verification.
2. **Over-trust or under-trust:** reliance is not calibrated to the system's demonstrated competence and task context.
3. **Rubber-stamp oversight:** a human is formally present but lacks time, information, skill or authority to change the outcome.
4. **Responsibility diffusion:** multiple actors participate, but no actor owns the decision or its consequences.
5. **Interface-induced passivity:** the system makes acceptance easy and verification, escalation or rejection difficult.
6. **Model drift and context shift:** a once-acceptable output becomes unreliable as data, task or environment changes.
7. **Monitoring fatigue:** continuous alerts and high workloads reduce the likelihood of detecting meaningful failures.
8. **Governance gaps:** procurement, deployment, operational use and post-incident review are treated as separate responsibilities without a continuous accountability chain.

These are hypotheses and coding categories for the next evidence phase. Their prevalence and causal importance have not been quantified in this document.

## 5. Proposed measurement framework for a future empirical study

A later study could operationalize oversight through a decision-episode record. Candidate measures:

- **Verification rate:** proportion of consequential outputs for which the human checks relevant primary evidence.
- **Challenge rate:** proportion of outputs questioned or escalated when predefined uncertainty or risk triggers are present.
- **Override competence:** whether operators can correctly identify when intervention is warranted in controlled scenarios.
- **Intervention latency:** time between a detectable failure signal and a human action.
- **Authority clarity:** whether operators know who may pause, reverse or appeal the decision.
- **Traceability completeness:** whether the record identifies model/version, input provenance, recommendation, human action, rationale and final outcome.
- **Appeal effectiveness:** whether an affected person can obtain meaningful review by an accountable decision-maker.
- **Post-incident learning:** whether detected failures lead to documented corrective action and follow-up testing.

No single metric should be treated as a sufficient proxy for meaningful control. Metrics need context-specific validation, privacy safeguards and evaluation for gaming or perverse incentives.

## 6. Candidate testable hypotheses

The following are proposals for preregistered research, not findings:

- **H1:** Access to source evidence and uncertainty information increases appropriate verification compared with a recommendation-only interface.
- **H2:** Explicit stop/override authority increases effective intervention only when accompanied by competence, time and organizational protection against retaliation.
- **H3:** High time pressure and workload reduce verification quality, even where formal human review is required.
- **H4:** Calibrated uncertainty communication improves the alignment between system reliability and human reliance, compared with confidence displays that are not calibrated.
- **H5:** Clear decision ownership and traceable escalation reduce responsibility diffusion and improve incident resolution.
- **H6:** Oversight effectiveness varies materially by task stakes, reversibility, user expertise and the consequences of false positives and false negatives.

### Suggested designs

- Controlled human-factors experiments using simulated, non-sensitive decisions and randomized interface conditions.
- Prospective observational studies in low-risk operational settings with independent outcome adjudication.
- Structured audits of existing systems, using privacy-preserving and legally authorized records.
- Comparative case studies across sectors, with pre-specified case-selection criteria.

Do not begin high-stakes live experimentation without institutional, legal, ethics and safety review.

## 7. Research gaps and caution

1. Need for validated, context-sensitive measures of substantive oversight.
2. Limited comparability between studies using different definitions of trust, review, intervention and accountability.
3. Need to distinguish stated willingness to override from demonstrated ability to detect and correct errors.
4. Need for longitudinal evidence as systems, operators and organizational processes change.
5. Need for evidence from non-English, non-Western and resource-constrained contexts.
6. Need to examine affected-person rights, contestability and appeal, not only operator behaviour.
7. Need to assess the costs and failure modes of oversight itself, including overload, false alarms and misplaced confidence in audits.

The 2025 public-sector review is explicitly English-language and database-limited; the 2026 review's search sources and supplementary-data access also delimit independent coverage checks. These constraints make this a preliminary synthesis, not an exhaustive global review.

## 8. Proposed next research protocol

1. Retrieve and inspect the full texts and supplements of the three anchor studies.
2. Run reproducible searches in Scopus, Web of Science, IEEE Xplore, ACM Digital Library, PsycINFO and relevant public-administration databases, subject to access.
3. Record search date, exact query, language limits, source type, deduplication and screening counts.
4. Pre-register a protocol before full screening if a systematic review is undertaken.
5. Extract operational definitions, setting, sample, design, outcomes, limitations and funding/conflicts.
6. Separate experimental evidence, field evidence, conceptual proposals and normative guidance.
7. Conduct independent methodological review before presenting causal conclusions.

## 9. Preliminary conclusion

The evidence supports a shift from **“human in the loop” as a structural requirement** to **“effective human control” as a measurable lifecycle capability**. The key research task is to establish which combinations of system transparency, human competence, decision authority, intervention capacity and organizational accountability reliably improve outcomes under real operating conditions.

CIVILIZATION 10,000 should not claim to have solved the human-control problem. Its contribution at this stage is a disciplined research framework and a testable measurement agenda.

## References

1. Sebastian, G., Kodappully Ravy, D., & Sahadevan, J. (2026). Is a human in the loop all you need? A systematic review of trust, oversight, and accountability in AI-assisted decision making. *Acta Psychologica*, 271, 108146. https://doi.org/10.1016/j.actpsy.2026.108146
2. Agbabiaka, O., Ojo, A., & Connolly, N. (2025). Requirements for trustworthy AI-enabled automated decision-making in the public sector: A systematic review. *Technological Forecasting and Social Change*. https://doi.org/10.1016/j.techfore.2025.124076
3. Tsamados, A., Floridi, L., & Taddeo, M. (2025). Human control of AI systems: from supervision to teaming. *AI and Ethics*, 5, 1535–1548. https://doi.org/10.1007/s43681-024-00489-4

**Document control:** This review is an internal research scoping output of the independent CIVILIZATION 10,000 initiative. It does not imply institutional endorsement, formal approval of an empirical study, or a claim of scientific novelty.
