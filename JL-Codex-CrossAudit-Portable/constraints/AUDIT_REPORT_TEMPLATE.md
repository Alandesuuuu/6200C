# JL Insurance Limited — Independent AI System Change Audit (Decision Support)

**Audit reference:** [unique ID]
**Audited system/change:** [identified from the combined current evidence]
**Assessment type:** SIMULATION / PRACTICE AUDIT | ORIGINAL LIVE AUDIT REPORT | REVISED LIVE AUDIT REPORT [select as applicable; live only if explicitly designated]
**Cross-audit status:** COMPLETE CROSS-AUDIT | INCOMPLETE CROSS-AUDIT [according to actual execution and workflow gates]
**Evidence coverage:** [complete available authorized material / limited; specify exclusions]
**Review method:** Codex independent initial assessment + Qwen and DeepSeek independent reviews + source-based adjudication [state actual scope]

Replace placeholders with actual results. Use only material, case-relevant entries; mark unavailable or not applicable with reasons. Do not invent test results, reviewer views or evidence. Follow the professional criteria and workflow in `constraints/AI_AUDIT_PROMPT.md` and `constraints/CROSS_AUDIT_WORKFLOW.md`.

## 1. Executive summary
- **Overall assessment:** [conditional and limited; not certification]
- **Most consequential findings:** [prioritized, with finding IDs]
- **Recommended disposition for human consideration:** [e.g. proceed subject to preconditions / revise scope / request further evidence]
- **Material scope limitations:** [including incomplete external review or evidence coverage]

## 2. Change profile and audit scope
| Aspect | Before (JL baseline) | Proposed change | Source / uncertainty |
|---|---|---|---|
| Business objective / use case | | | |
| Autonomy / human oversight | | | |
| Data and affected parties | | | |
| Technology / vendor | | | |

**Scope and method rationale:** [actual audit object, relevant relationships among documents, key claims selected for verification, why the chosen procedures were appropriate; add or omit profile rows as appropriate]

## 3. Verification procedures and results
Record material procedures actually performed, whether during the independent initial assessment or subsequent adjudication. Do not require a numerical test where irrelevant.

| Test ID / stage | Claim or question | Primary source(s) and precise locators | Method and inputs | Result / limitations |
|---|---|---|---|---|
| V-01 | | | | |

For material derived results, include sufficient calculation logic, grouping, units, assumptions and relevant intermediate values to reproduce the result. Distinguish original values and supplied AI outputs from independently derived values. Record contradictory evidence and unperformed or inconclusive tests separately from verified results. Use additional prose or compact tables when necessary.

## 4. Prioritized audit findings
Repeat this card only for **material** issues:

### F-01 — [descriptive title]
- **Category:** observed control deficiency / potential risk / evidence gap / positive control
- **Audit concept:** [one ID and name from `constraints/AI_AUDIT_PROMPT.md` section 9, and one sentence on how the evidence relates]
- **Risk priority:** critical / high / medium / low / not rated, with rationale
- **Established facts:** [source IDs + short verbatim quotations or precise data locators; include each materially relevant document]
- **Cross-document support and verification:** [relationship among sources, relevant V-IDs and results, or not applicable with reason]
- **Evidence quality:** [Relevant — fit to claim and scope. Reliable — provenance and corroboration. Sufficient — coverage and limits. Give a brief judgment and reason for each with source or V-IDs. State how any weakness limits the conclusion.]
- **Risk mechanism / consequence:** [clearly labeled inference; distinguish observed outcomes from potential consequences]
- **Current or proposed controls:** [verified / stated-unverified / planned / unknown / contradicted / not-applicable; state verification scope]
- **What remains unknown / counter-evidence:** [if applicable]
- **Practical recommendation:** [owner, action and proportionate test. Separate proposals from management's documented response, target date and status. Mark unconfirmed commitments as pending.]
- **Follow-up and closure:** [if action is needed, specify required records, independent verifier, retest or validation method and observable pass criteria. Give actual verification results with source or V-IDs if available, otherwise state what remains open and the next check.]
- **Human review requirement:** [decision and records to review, required role and expertise, any independence concerns and how to resolve them. Flag decisions deferred to a specialist.]

## 5. Material information gaps (not automatic findings)
| Information needed | Why it matters | Suggested verification | Priority |
|---|---|---|---|

## 6. Cross-model reconciliation and challenge log
| Candidate issue / finding ID | Codex preliminary view | Qwen view | DeepSeek view | Primary-evidence ruling and rationale |
|---|---|---|---|---|

Record actual independent views, distinguishing not identified, disagreement and unavailable. For material agreements, disagreements, unique findings and changes to the preliminary assessment, state accepted / qualified / rejected / unresolved, with evidence locators or verification IDs and the reason. Include material rejected candidates even if absent from the final findings.

- **Supported minority findings retained:** [or none]
- **External assertions rejected or qualified:** [why]
- **Additional objective verification:** [V-IDs / results / limitations]
- **Critical challenge:** [material issues checked, corrections made and unresolved concerns]
- **Missing/failed external reviewers:** [actual status]

## 7. Limitations and human review
- This is a decision-support assessment of supplied materials, not an independent inspection of source systems, a legal opinion or a compliance certification.
- [Specific case limitations, material unknowns, inaccessible evidence, verification constraints and unequal reviewer coverage]
- **Human reviewer:** [summarize specialist needs by finding ID, including any competence or independence checks still pending. Distinguish proposed roles from confirmed reviewers.]
- **Required human actions:** [identify unresolved decisions, who must verify closure, who signs off for internal audit and who accepts residual risk for management]

## 8. Source manifest
| ID | Original filename / source label | Inferred role(s) | Version/date and page/section or sheet/cell/row coverage | Read status / limitations | External packet inclusion |
|---|---|---|---|---|---|
| BG-01 | 00 JL Insurance - Company Background.pdf | Official background | | | |
| DOC-001 | [actual case document] | | | | |

Add rows dynamically for all current-case sources, including inaccessible or excluded documents. Record duplicate copies and conflicting versions with reasons for their treatment. Use the same stable IDs throughout the report; inferred roles are not evidence or external packet fields.

## 9. Execution verification
| Stage / check | Actual status and evidence of execution |
|---|---|
| Required context and audit prompt | [files loaded; actual AI_AUDIT_PROMPT version] |
| Source inventory and extraction | [actual count, coverage, exclusions and limitations] |
| Independent Codex first pass | [completed before external opinions? actual provisional findings count, if available] |
| External source packet | [same authorized packet supplied to both? actual source count and coverage; deviations] |
| Cross-model adjudication | [actual comparison and material rulings completed?] |
| Critical challenge | [completed / blocked; reference section 6] |

| External reviewer | Actual model | Status | Findings count | Validation warnings / errors | Token usage (if returned) |
|---|---|---|---|---|---|
| Qwen | | | | | |
| DeepSeek | | | | | |

Use actual bridge statuses (`ok`, `needs_review`, `error`) or accurately describe not called / not authorized / unavailable. Record retry attempts and outcomes if any; distinguish literal quote validation from semantic support. State whether each response was usable and complete. Report elapsed time only if measured. If either external review is missing or unusable, label the cross-audit incomplete; do not treat the bridge's overall status alone as proof of completed adjudication.

**Completion statement:** [actual completion status, unmet gates and remaining limitations]

After final adjudication, freeze the report and export the same substantive content to PDF as authorized. Apply the PDF filename rule in `AGENTS.md`. In the delivery message accompanying the conversation report, record actual PDF path, export outcome, verification performed and any limitations separately; do not claim successful export before it occurs. Preserve the original live report and label any subsequent revision separately.
