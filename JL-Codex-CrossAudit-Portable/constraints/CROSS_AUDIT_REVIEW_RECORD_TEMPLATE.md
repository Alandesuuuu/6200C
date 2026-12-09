# JL Insurance Limited — Cross-Audit Review Record

**Audit reference:** [same unique ID as the Audit Report]
**Report revision:** [same revision identifier as the Audit Report]
**Companion document:** Audit Report [same audit reference and revision]
**Audited system/change:** [same change as the Audit Report]
**Assessment type:** [same practice or live designation as the Audit Report]
**Cross-audit status:** COMPLETE CROSS-AUDIT | INCOMPLETE CROSS-AUDIT [same status as the Audit Report]
**Audit prompt version:** [actual loaded version of `constraints/AI_AUDIT_PROMPT.md`]

Use actual run evidence from the retained independent assessment, source packet, current bridge output and adjudication. Mark unavailable fields with the reason. Use the same source, test and finding IDs as the Audit Report. Model views identify issues to examine. Base each ruling on primary sources and reproducible checks where applicable.

## 1. Independent Codex first pass

- **Required context and evidence intake** — [files loaded, source inventory count, extraction coverage and limitations].
- **Sequence** — [whether the provisional assessment was retained before any external reviewer output was seen. Give actual times only if recorded].
- **Provisional assessment** — [material provisional conclusions, source or test IDs, and uncertainties. Record the findings count if available. Use candidate IDs that can be traced to section 3].

## 2. External packet coverage and reviewer execution

| Source ID | Coverage prepared for external review | Qwen inclusion | DeepSeek inclusion | Omission or coverage limitation |
|---|---|---|---|---|
| BG-01 | | | | |

State whether both reviewers were sent the same authorized packet, its source count and coverage, and any deviations. Distinguish the packet prepared for a reviewer from the packet actually submitted. Use the source IDs in the Audit Report manifest.

| Reviewer | Model ID requested | Bridge status | Response usable and complete | Findings count | Validation warnings or errors |
|---|---|---|---|---|---|
| Qwen | | | | | |
| DeepSeek | | | | | |

Use actual bridge statuses (`ok`, `needs_review`, `error`) or state that the reviewer was unavailable, unauthorized or never called. Describe failed or truncated responses and actual retry outcomes. Record token usage when returned and elapsed time when measured. Distinguish any literal quote check from the adjudicator's check that the source supports the claim.

## 3. Finding-by-finding reconciliation

| Candidate ID / final finding ID | Codex preliminary view | Qwen view | DeepSeek view | Primary-source locators or test IDs and results | Ruling and rationale |
|---|---|---|---|---|---|
| CAND-01 / F-01 | | | | | |

For material agreements, disagreements, omissions and unique findings, record the actual reviewer views. Distinguish an issue the reviewer did not raise, an explicit disagreement and an unavailable review. State whether the candidate was accepted, qualified, rejected or unresolved, with the reason. Include material rejected candidates and supported minority findings. Link candidates to any corresponding final finding IDs. Explain material changes to the preliminary assessment.

In **Primary-source locators or test IDs and results**, record the V-ID and summarize the result of each check that materially informed a ruling. Reuse the Audit Report's V-ID for any shared procedure. In **Ruling and rationale**, explain how the result affected the ruling. Include checks that materially supported rejection even when the candidate has no final finding ID.

When a disputed claim or a complex check needs more explanation, add a short **Verification note** below the table. Give the candidate ID and V-ID, what prompted the check, the primary-source locators, the procedure performed, the result, any material limitations and the effect on the ruling.

## 4. Critical challenge and completion

- **Critical challenge** — [checks performed, corrections made and remaining concerns. Link material changes to candidate, finding or test IDs].
- **Completion statement** — [actual completion status, unmet gates and effect on scope or reliance. State whether the independent reviews, source-based adjudication and critical challenge were completed].

Apply the completion gates in `constraints/CROSS_AUDIT_WORKFLOW.md`. A bridge status alone establishes only the response outcome. Record PDF export and verification in the delivery message.
