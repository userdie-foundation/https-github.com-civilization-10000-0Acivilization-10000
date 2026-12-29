# C10K — P01: OPERATIONAL MEASUREMENT MATRIX FOR EFFECTIVE HUMAN OVERSIGHT

**Document ID:** C10K-P01-MATRIX-001  
**Version:** 0.1 — research instrument proposal  
**Date:** 30 December 2026  
**Status:** Candidate measurement framework; not a validated scale or certification standard  
**Parent review:** P01_HUMAN_OVERSIGHT_AI_REVIEW.md

## 1. Purpose and construct

This matrix translates the P01 scoping synthesis into observable questions for empirical study and organizational audit. The target construct is **effective human oversight**: a socio-technical capability to understand, independently assess, challenge, modify, stop or escalate an AI-supported decision, with traceable responsibility and meaningful remedy.

A human click, signature, nominal approval role or theoretical override button is not sufficient evidence of effective control. The unit of analysis should normally be a **decision episode** nested within a workflow, team and organization. Results should be stratified by task type, stakes, operator experience, AI system, deployment context and decision stage.

The matrix is informed by Sebastian, Ravy & Sahadevan (2026), DOI https://doi.org/10.1016/j.actpsy.2026.108146; Agbabiaka, Ojo & Connolly (2025), DOI https://doi.org/10.1016/j.techfore.2025.124076; and Tsamados, Floridi & Taddeo (2025), DOI https://doi.org/10.1007/s43681-024-00489-4. These sources motivate a process- and lifecycle-oriented assessment; they do not validate the indicators below.

## 2. Measurement principles

1. Measure observed practice, not policy statements alone.
2. Combine system logs, case-file review, observation, operator interviews and user/appeal outcomes.
3. Use denominators that make missing data and excluded cases visible.
4. Separate capability (can intervene) from behaviour (does intervene) and outcome (does intervention improve the decision).
5. Report distributions and subgroup differences; do not rely on one aggregate score.
6. Treat low override rates as ambiguous: they may indicate accurate AI, poor detection, excessive trust, or constrained authority.
7. Do not reward intervention volume without checking correctness and proportionality.
8. Pre-register definitions, sampling, exclusions and analysis before comparative evaluation.

## 3. Candidate indicator matrix

All indicators are **proposed operational candidates**, not validated psychometric scales. The denominator must be defined for each deployment before data collection.

| Dimension | Candidate indicator and operational definition | Numerator / denominator | Evidence source | Gaming / interpretation risk |
|---|---|---|---|---|
| Competence | Scenario-based detection accuracy: proportion of seeded or independently adjudicated material AI errors correctly identified by the reviewer | Material errors correctly identified / material errors presented in a representative test set | Blinded case simulations; expert adjudication | Test familiarity; artificial cases; expert disagreement. Report sensitivity and false alarms separately. |
| Competence | Calibration: alignment between reviewer confidence and adjudicated correctness | Calibration error across confidence bins; report sample size per bin | Structured review tasks with confidence capture | Confidence scales may be interpreted differently; do not equate confidence with competence. |
| Information | Evidence sufficiency: proportion of sampled decisions where reviewer had access to the source evidence and relevant uncertainty needed for independent assessment | Cases meeting pre-defined evidence checklist / sampled cases | UI capture, audit logs, case files | Checklist completion can become ritualistic; assess actual usability and provenance. |
| Verification | Independent verification rate: proportion of eligible decisions where reviewer checks at least one material claim against an independent source or underlying record | Eligible decisions with documented independent check / all eligible sampled decisions | Workflow logs plus case-file audit | A click or opened document is not proof of meaningful verification; inspect content and relevance. |
| Challenge | Substantive challenge rate: proportion of outputs with a documented, reasoned challenge when a material discrepancy is present | Material discrepancies challenged / material discrepancies identified by independent audit | Case review, reviewer notes, observation | A high rate is not automatically good; false challenges and missed discrepancies both matter. |
| Intervention | Competent intervention rate: proportion of cases requiring intervention in which the reviewer selects an adjudicated appropriate action | Appropriate interventions / cases independently judged to require intervention | Case audit, simulation, outcome review | Requires credible ground truth; report action type and severity. |
| Authority | Effective authority availability: proportion of sampled reviewers who can demonstrate a usable route to pause, reverse, reject or escalate without improper penalty | Reviewers demonstrating access and knowledge / reviewers sampled | Role permissions, workflow tests, interviews | Written authority may not match workplace reality; test under realistic conditions. |
| Timeliness | Intervention latency: elapsed time from availability of material evidence of a problem to a documented intervention | Median and percentile time; denominator = eligible intervention episodes | Timestamped logs and incident records | Faster is not always safer; stratify by complexity and urgency. |
| Traceability | Decision trace completeness: proportion of sampled decisions with versioned model/output, relevant inputs, reviewer identity/role, evidence checked, rationale and final disposition recorded | Decisions meeting required trace schema / sampled decisions | Immutable or access-controlled audit records | More data can increase privacy risk; completeness does not establish correctness. |
| Accountability | Responsibility clarity: proportion of relevant staff who correctly identify the accountable decision owner and escalation path in scenario testing | Correct responses / staff tested | Structured interviews and scenario tests | Memorized answers may not reflect actual authority; cross-check with governance documents. |
| Remedy | Appeal accessibility and effectiveness: proportion of eligible affected persons able to submit an appeal and obtain a reasoned, independent review within the defined service standard | Appeals receiving independent reasoned review within standard / eligible appeals received; also report access and uptake separately | Appeal records, user research, service data | Low appeal volume may reflect barriers or lack of awareness, not absence of harm. |
| Learning | Corrective learning closure: proportion of substantiated oversight failures that result in a documented corrective action and subsequent effectiveness check | Failures with verified corrective action / substantiated failures due for review | Incident register, change records, follow-up audit | Closing an action administratively is not evidence that recurrence risk fell. |

## 3A. Performance and governance outcomes must remain separate

The source verification pass confirms that human involvement does not guarantee performance gains over the better standalone human or AI baseline. Where feasible and ethically appropriate, comparative evaluations should include human-only, AI-only and human–AI conditions. Report task performance (for example, accuracy, error severity and decision time) separately from oversight and governance outcomes (verification, authority, traceability, answerability and remedy). A strong governance process can exist without a performance gain; high accuracy can coexist with hollow oversight. Do not infer human–AI synergy from improvement over only one baseline.

## 4. Minimum audit protocol (draft)

### A. Define the deployment
Record system/version, intended use, prohibited use, decision authority, affected population, stakes, workflow stages, human roles, escalation and appeal routes.

### B. Build a representative sample
Sample ordinary, high-stakes, edge, disputed and appealed cases. Include cases where the AI was accepted, modified, rejected and overridden. Document sampling frame, exclusions and missing records. Do not infer performance from volunteered showcase cases.

### C. Establish independent adjudication
Use at least two qualified reviewers for material-error classification where feasible; resolve disagreements through a documented process. Record uncertainty and cases with no defensible ground truth.

### D. Test capability and actual practice
Combine realistic scenario testing with retrospective case audit. Test whether the reviewer can locate evidence, explain uncertainty, identify failure modes, exercise authority and document a rationale.

### E. Evaluate consequences and fairness
Examine false acceptance, false rejection, delay, reversal, appeal outcomes and distributional effects across relevant groups. Apply lawful privacy and data-minimization safeguards.

### F. Report without collapsing dimensions
Publish dimension-level results, sample sizes, confidence intervals where statistically appropriate, missingness, subgroup variation, limitations and corrective actions. Avoid a single pass/fail number unless a domain-specific validation study supports a threshold.

## 5. Candidate hypotheses for empirical validation

- H1: Access to source evidence and calibrated uncertainty information is associated with higher independent verification, after controlling for task and operator experience.
- H2: Clear intervention authority and psychologically safe escalation channels are associated with more appropriate interventions, not merely more overrides.
- H3: Time pressure and excessive workload reduce substantive verification, with effects varying by task complexity and stakes.
- H4: Scenario-based competence predicts detection of material errors better than self-reported confidence alone.
- H5: Traceability improves post-incident learning only when records are reviewed and linked to accountable corrective action.
- H6: Appeal quality and accessibility reveal oversight failures that internal workflow metrics may miss.

These are hypotheses, not findings. Observational associations do not establish causality; causal claims require suitable designs, controls and ethical review.

## 6. Data dictionary and reporting safeguards

For each indicator preserve: indicator ID; construct; exact operational definition; unit; numerator; denominator; eligibility rule; exclusions; time window; data provenance; adjudication method; missingness; subgroup; uncertainty; version; responsible analyst.

Never publish identifiable case data. Use privacy-preserving aggregation and access controls. Avoid using individual reviewer metrics as punitive performance rankings without validation, context and due process. Any use in consequential employment or public-service decisions requires separate legal, ethical and impact assessment.

## 7. Validation roadmap

1. Content review by human-factors, AI governance, domain-operation, legal and affected-community experts.
2. Cognitive interviews to test whether reviewers interpret definitions consistently.
3. Pilot in at least two contrasting workflow contexts; do not assume cross-sector equivalence.
4. Inter-rater reliability and test-retest analysis where appropriate.
5. Construct and criterion validity studies with transparent ground-truth limitations.
6. Measurement-invariance and subgroup-bias analysis before comparing organizations or populations.
7. Revision and publication of a versioned protocol; independent replication before proposing thresholds.

## 8. Limitations and status

This is a desk-based instrument proposal derived from the preliminary P01 review and selected literature. No field data have been collected; no indicator has been validated by CIVILIZATION 10,000; no universal threshold or certification claim is made. The framework should be treated as a research protocol candidate requiring expert review, pilot testing and revision.

## References

- Sebastian, G., Kodappully Ravy, D. & Sahadevan, J. (2026). Is a human in the loop all you need? A systematic review of trust, oversight, and accountability in AI-assisted decision making. *Acta Psychologica*, 271, 108146. https://doi.org/10.1016/j.actpsy.2026.108146
- Agbabiaka, Ojo & Connolly (2025). Requirements for trustworthy AI-enabled automated decision-making in the public sector: A systematic review. *Technological Forecasting and Social Change*. https://doi.org/10.1016/j.techfore.2025.124076
- Tsamados, A., Floridi, L. & Taddeo, M. (2025). Human control of AI systems: from supervision to teaming. *AI and Ethics*, 5, 1535–1548. https://doi.org/10.1007/s43681-024-00489-4
