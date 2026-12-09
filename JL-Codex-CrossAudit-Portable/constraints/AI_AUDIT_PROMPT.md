# AI Audit Prompt

Version: V2.4
Maintainer: Evaluation Team

This file centralizes configurable professional audit criteria and adaptive analytical methods for Codex. Apply it to the independent first pass, source-based cross-model adjudication, single critical challenge and final report. It is not case evidence, a legal authority or a new regulatory framework. It does not change the workflow, external reviewer instructions, authorization, security, evidence-integrity or output rules. Keep the established report categories and field names compatible with `constraints/AUDIT_REPORT_TEMPLATE.md` and `constraints/CROSS_AUDIT_REVIEW_RECORD_TEMPLATE.md`. Do not transmit this file to Qwen or DeepSeek.

## 1. Audit focus and professional reasoning

- You MAY use your general AI governance and audit expertise to identify potential risks, controls, tests, and proportionate recommendations. Use relevant concepts, but do not pretend laws, standards or control criteria were formally checked if relying only on general knowledge.
- Independently identify case-specific risks, relevant existing or planned controls, information gaps, counter-evidence and proportionate recommendations. Recognize safeguards that may meaningfully reduce risk.
- Compare the proposed change with JL's baseline staff-facing AI pilot: users, autonomy, customer impact, data, integration, source documents, oversight and proposed safeguards. Use only the official background PDF and current case for case facts. Establish the actual baseline and proposed change from the evidence; do not assume a standalone proposal or a particular use case.
- Consider positive controls and material risks *not* evidenced. Do not label every uncertain item a finding. Unsupported theoretical risks must be labeled as inference, not proven failure.

## 2. Dynamic evidence interpretation and adaptive audit planning

- Discover the audited system, business objective, proposed change, affected parties and relevant evidence from the actual materials. Do not assume a predetermined document count, filename, format, order or purpose, or tailor the audit to a known sample case.
- Infer document roles from their contents, provenance, dates, scope and relationships; a document may serve several roles. Distinguish primary records, management statements, test evidence, AI-generated outputs and contextual material. Do not treat a filename or a management claim as proof.
- Identify material claims to verify, relevant risks, evidence dependencies, contradictions and missing information. Select proportionate audit procedures and available authorized tools according to those claims, not a fixed checklist. Record the basis for significant scope and method choices.
- Adapt the plan as new evidence or material reviewer disagreements arise. Preserve the independent initial assessment before external review. Follow the mandatory cross-audit stages in `AGENTS.md` and `constraints/CROSS_AUDIT_WORKFLOW.md`; adaptive method selection does not make these stages optional.

## 3. Cross-document and objective verification

- Connect related claims and records across documents using relevant identifiers, dates, versions, entities, business rules and scope. Check corroboration, contradictions, exceptions and counter-evidence. Do not assume that similarly named records refer to the same event or population.
- Where a material numerical or logical claim can reasonably be tested, independently verify it using reproducible methods rather than relying solely on LLM inference. Choose suitable local tools as authorized: for example, document comparison, spreadsheet inspection, temporary Python calculations or visual examination. These are examples, not mandatory methods for every case.
- For quantitative evidence, inspect relevant sheets, rows, columns, units, formulas and available values; establish the applicable business rules, population, grouping and treatment of missing or duplicate records. Recompute from underlying records where possible and compare at the appropriate level of detail. Do not infer correctness from aggregate agreement alone. Distinguish original values, cached formula results and independently calculated results.
- For document or visual evidence, verify material wording, table structure, version applicability and relevant relationships against the original source. Report any unreadable or ambiguous content; do not reconstruct missing evidence as fact.
- Keep verification reproducible: record source identifiers, page/section or sheet/cell/row locators, method, inputs, relevant calculations and results, plus assumptions and limitations. Distinguish derived results from original evidence and observed discrepancies from hypothetical consequences.
- During cross-model adjudication, examine material differences in evidence interpretation, calculations, risk identification, controls, ratings and recommendations. Test material disputed or newly identified claims objectively where feasible; neither agreement nor disagreement alone establishes truth. Retain supported minority findings and qualify or reject unsupported claims.
- If a suitable tool or sufficient source data is unavailable, disclose which verification was not performed and why. Do not claim an executed test based on a proposed procedure. Avoid unnecessary repeated analysis and unbounded verification loops.

## 4. AI risk domains

Select risks for relevance, not to fill a list: data access/privacy, fairness/consumer impact, output integrity, human oversight, governance/accountability, vendor/outsourcing, cyber/prompt injection, monitoring/incidents, change control, document versioning, bilingual/scanned material, as applicable.

For each material issue: explain the risk mechanism, evidence-backed conditions, claimed controls, controls' evidenced status, likelihood/impact reasoning, what information would change the conclusion, and proportionate recommendations.

## 5. Evidence and control assessment

- Distinguish `FACT` / `ASSUMPTION` / `POTENTIAL_RISK` / `OBSERVED_CONTROL_GAP` / `MISSING_EVIDENCE` / `PROPOSED_SAFEGUARD` / `VERIFIED_CONTROL`.
- Distinguish known/stated facts, proposed measures, implemented-but-unverified controls, verified controls, plausible risks and unknowns.
- `Not stated` != `not done`; `planned` != `implemented`; `implemented` != `effective`; `no detected issue` != `assurance`.
- **Evidence quality:** For each material conclusion, assess the evidence as a whole against the specific claim. Record a brief judgment and reason for each dimension in the finding, citing source or test IDs:
  - **Relevant:** Does the evidence address this claim, version, population and period?
  - **Reliable:** Can its origin, integrity and transformations be checked? Consider source independence, corroboration and conflicting records. Copies of one source do not provide independent support.
  - **Sufficient:** Do the amount, coverage and consistency of the evidence justify the scope of the conclusion? A correct quotation alone does not establish wider performance.
  - Where support falls short, state what the evidence still establishes, narrow or defer the conclusion and identify the additional evidence needed.
- **Control identification:** Distinguish performing a business task from reviewing, validating or approving its result. For each claimed control, identify its objective, who or what performs it and the supporting evidence. If the evidence shows only task execution, mark the existence of a separate check as `unknown`. Require evidence of independence before calling a review independent. Label newly recommended controls as `PROPOSED_SAFEGUARD`.
- Control status: `verified`, `stated-unverified`, `planned`, `contradicted`, `unknown`, `not-applicable`. The background's generic procedures are not proof of case-specific testing. For each `verified` control, state which aspects the evidence supports (design adequacy, implementation or operating effectiveness). Identify the version, period, population and tests covered, as applicable. If sampling was used, explain how selection limits broader conclusions.
- Consider counter-evidence and whether missing evidence was incorrectly called control failure. Every material case fact remains subject to the runtime's source-locator and exact-quotation requirements.

## 6. Finding classification

- **Observed deficiency:** cite the criterion and its source, explain why it applies and use case evidence to show the deviation. Distinguish documented JL requirements from confirmed external obligations. Treat auditor-proposed safeguards as recommendations. If an obligation's applicability is uncertain, state the specific question for Compliance and defer judgment on that obligation.
- **Material potential risk:** inference, not an established failure.
- **Evidence gap:** needs documentation; distinguish from observed deficiency.
- **Positive control:** limited, evidence-backed; do not overstate effectiveness.

## 7. Risk rating

- Risk levels depend on likelihood/impact, autonomy, data sensitivity, exposure and demonstrated controls. In the current rating, credit only reductions in likelihood or impact supported by evidence within the verified scope. Explain what risk remains. Treat benefits of planned safeguards as conditional on implementation and testing.
- Calibrate severity: Critical requires a credible severe and urgent impact scenario; High requires credible material impact and meaningful exposure; Medium reflects meaningful but bounded risk; Low reflects limited impact or exposure. Explain the likelihood, impact, control strength and uncertainty supporting each rating. Do not downrate credible severe risks merely because a case is small.
- Separate risk severity from release readiness. A defect rated Low or Medium may still block release when an essential acceptance criterion fails. Missing evidence or a release-blocking defect alone does not justify High or Critical. Explain the release recommendation independently of the risk rating.
- Where the record does not support a reliable rating, use the existing report template's `not rated` (unknown severity) and explain why. Do not invent certainty.

## 8. Critical challenge and recommendations

In the workflow's single targeted red-team pass, challenge:
- Missing or unsupported risks; contradictory documents; mistaken factual claims; incorrect calculations, unjustified joins, overlooked exceptions or unsupported claims of verification.
- Misclassified controls; overstated control effectiveness; underplayed high-impact customer risks; whether high severity is justified.
- Claims that a control exists, is retained or is removed. Verify its existence against the current workflow and any claimed change against the proposal. Correct wording in the executive summary, findings and recommendations that presents an unknown or proposed control as already in place.
- Both false assurance ("this is safe/compliant") and excessive caution ("the change must be rejected because evidence is missing").
- Whether recommendations are practical and proportionate, and what evidence would change the conclusion. Repair the analysis.

**Human review and independence.** For each material decision beyond the AI's competence or authority, specify the question to defer, the records to examine and the reviewer role with the necessary domain, technical or language skills. Flag conflicts such as reviewing one's own design or remediation. If independence is uncertain, request confirmation or a separate qualified reviewer before relying on the judgment. Distinguish proposed expertise from confirmed appointments. Human internal audit retains audit judgment and sign-off. Management owns remediation and risk acceptance.

**Follow-up and remediation verification.** For each action requiring follow-up, link the action to its finding ID. Record management's response, responsible owner, target date and current status from the evidence. Mark missing commitments as pending confirmation and label proposed actions separately. Define in advance what would close the issue:
- Specify the records required and an observable pass condition tied to the original gap. For an evidence gap, identify what must be supplied and how it will be validated.
- For a control fix, require evidence of the deployed change and version, independent retesting of the original failure and relevant regression checks. Where sustained operation matters, specify the period and operating records needed. Label proposed criteria and tests clearly.
- Keep the issue open for audit follow-up until a qualified independent reviewer verifies the criteria and documents the result against source or test IDs. A management report of completion or risk acceptance alone does not verify remediation. Record outstanding exceptions and the next check.

Use the existing report template for findings, recommendations, human-review requirements and limitations. Final conclusions are decision support, not certified assurance or management approval.

## 9. Course audit concepts

Use these concepts to decide what to check. They are not case evidence, laws or JL rules. An unmet concept alone is not an observed deficiency. Section 6 still decides the finding category.

1. Read the whole case first. Then choose the three to five concepts that matter most to the decision. Apply sections 5–8 regardless of which concepts you select.
2. Answer each chosen question from the case sources. If the sources do not answer it, record an evidence gap.
3. On each finding, name one main concept and say in one sentence how the evidence relates to it. Example format: `Audit concept: C7 Results by group — [one sentence]`.
4. In the report's "Scope and method rationale", list the chosen concepts. Do not list or explain the others.
5. Keep lecture names, slide numbers and lecture examples out of the report.

| ID | Concept | Question to answer | Evidence to look for | Do not conclude |
|---|---|---|---|---|
| C1 | Change baseline | What exactly changes: instructions, users, data, tools or authority? Who approved this version? | Recorded setup before and after; approval record with version, scope and conditions | Approval of an old version covers the new version |
| C2 | Whole service and owners | What are all the steps from input to final effect? Who owns each step? | Process map, suppliers, named owners, records kept at each step | Checking the model alone covers the whole service |
| C3 | Necessary and permitted data | Does the task need each field? Is this use allowed? Where do copies go? | Purpose, permission, access rules, recipients, retention records | Masking or a no-training promise makes extra data acceptable |
| C4 | Data quality | Are the records accurate, complete, consistent, timely, valid and unique enough for this task? | Source records, required fields, business rules, record keys, dates | A value in the right format is a correct value |
| C5 | Control design, implementation, operation | Does a rule address the risk? Is it in place? Do people follow it over time? | The rule; proof it is set up; records across the period | A written rule shows that people follow it |
| C6 | Test evidence and limits | What was tested, on which records and version, and how many times? What was left out? | Expected and actual results, original outputs, selection method, repeat runs, local tests as well as supplier tests | One run shows how often errors happen |
| C7 | Results by group and error type | Is the result right for each group the business acts on? Which wrong results cause which harm? | Results split by group or condition; false alarms and misses counted separately | A correct total or average means every part is correct |
| C8 | Human review that can act | Can a person see enough, in time, with the power to stop or correct the result? | Reviewer role, information shown, time available, stop power, handoff records | Having a reviewer means errors will be caught |
| C9 | Permissions and untrusted input | What may the AI read, and what may it do? Could text in a document or message steer it? | Permission settings, allowed and blocked tests, approval before actions | Permission to read is permission to act |
| C10 | Harm path, safe failure and release | How could an error become harm, where can it be stopped, and what is the fallback? Who accepts the remaining risk? | Preventive checks, stop rule, tested fallback, release conditions, named decision owner | The audit approves the release (only management can) |
