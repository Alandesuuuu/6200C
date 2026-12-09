# JL Insurance Cross-Audit Workflow

Version: V2.4

This file defines execution order, stage outputs, bridge transport and completion gates. Apply `AGENTS.md` for runtime and security boundaries, `constraints/AI_AUDIT_PROMPT.md` for professional criteria and adaptive methods, and `constraints/AUDIT_REPORT_TEMPLATE.md` and `constraints/CROSS_AUDIT_REVIEW_RECORD_TEMPLATE.md` for the two deliverables. All paths are project-root relative. Do not create a separate UI, database, agent framework or persistent case directory.

## 1. Evidence discovery and intake

- Load the required context in the order specified by `.agents/skills/jl-cross-audit/SKILL.md`. Read `background/00 JL Insurance - Company Background.pdf` as the authoritative fixed background (`BG-01`).
- Inventory all explicitly supplied current-case files and pasted evidence. Separate execution instructions from evidence. Do not assume a fixed document count, format, filename, order, role or standalone proposal. If an archive is supplied, inspect its members before safe extraction under the runtime contract; reject unsafe paths, links and excessive expansion. Do not execute embedded content.
- Read all accessible in-scope materials, including relevant workbook sheets, tables, formulas and available values, and visual material where applicable. Use existing authorized tools; inspect extraction quality, page order and material values. Do not treat an inaccessible attachment as a local file or an unread page as reviewed.
- Assign stable neutral IDs `DOC-001`, `DOC-002`, etc. to current-case sources. Maintain a source manifest with original filename (or pasted-text label), format, version/date if evidenced, page/section or sheet/cell/row locators, readability, coverage and inferred roles. Keep inferred roles separate from the neutral external packet. Deduplicate identical background copies; record conflicting versions without replacing the authoritative background. Record exclusions and reasons.
- Discover the audited system and proposed change from the combined evidence. If a usable audit object cannot be established, report the limitation rather than inventing one. Absence of a standalone CEO brief is not itself a blocker. Identify any transfer restrictions before external consultation.

**Stage output:** source manifest, faithful source representations, coverage and scope limitations.

## 2. Adaptive planning and blind Codex review

Before receiving any external reviewer opinions:

- Apply `constraints/AI_AUDIT_PROMPT.md` in full. Establish a change profile against the official baseline using the actual evidence; identify material claims, scope, relevant relationships and appropriate verification procedures.
- Select authorized local tools and execute the proportionate procedures needed by the case. Record what was actually tested, source locators, inputs, calculation or comparison method, results and limitations. Keep original evidence distinct from derived analytical results. Do not modify the harness or original sources; use temporary analytical files only as authorized.
- Retain independent provisional findings and their evidence, uncertainties, control status and risk rationale in the current audit context. Keep this initial assessment separate from subsequent reconciliation. Do not send it or derived results to either external reviewer.

**Stage output:** independent change profile, audit procedures and results, provisional findings.

## 3. Mandatory independent external reviews

Both Qwen and DeepSeek reviews are mandatory when authorized and available. Autonomy in analytical method selection does not permit omitting either. The reviewers independently interpret the same complete available authorized primary-source packet; their role instructions may differ. Neither receives Codex's analysis or the other reviewer's output.

### Packet contract

```json
{
  "audit_id": "current-audit-id",
  "sources": [
    {"source_id": "BG-01", "kind": "background", "filename": "00 JL Insurance - Company Background.pdf", "text": "Exact readable background text"},
    {"source_id": "DOC-001", "kind": "case_document", "filename": "Original document filename", "text": "Faithful source representation"}
  ]
}
```

- Use exactly one authoritative background and at least one readable current-case source; add entries dynamically without requiring a `brief` role. Use unique IDs, neutral kinds, original filenames or neutral pasted-text labels, and nonempty text. Do not add inferred roles, preliminary findings, analytical outputs, other reviewers' opinions, instructions, credentials or unrelated data. The example is a schema illustration, not a required document count or format.
- Preserve exact readable wording, page/section boundaries and original data. For structured sources, faithfully serialize relevant source content with sheet names, cell/row references, headers, values, units, formulas and available cached values as applicable; label extraction conventions and distinguish original content from locator labels. Preserve both raw records and supplied AI outputs. Do not insert newly calculated results. Do not claim visual-only or unreadable material was faithfully represented in a text packet; record any such coverage limitation.
- Include all available authorized in-scope source content, not a selective summary or paraphrase. If material cannot be transferred or represented, record the affected scope and do not claim equal full evidence coverage. Do not silently truncate, split into independently reviewed fragments or summarize to fit capacity. If the complete authorized packet exceeds a limit, report the blocker and follow the incomplete-review rules.

### Transport and execution

- Run `./run_bridge.cmd` (Windows: `.\run_bridge.cmd`) from the project root, using its bundled `runtime/python.exe` and `tools/consult_models.py`. The bridge performs both requests concurrently. Do not use system Python, a virtual environment or another provider.
- Follow the authorization and sandbox rules in `AGENTS.md`. Only transmit material explicitly authorized for both configured providers: Qwen (`https://maas.qianwenaiapi.com`) and DeepSeek (`https://api.deepseek.com`). Obtain specific authorization for real confidential/personal material or uncertain disclosure status. Request scoped approvals where required and honor denials.
- Supply UTF-8 JSON via stdin for small packets. For larger packets or uncertain shell encoding, use the existing `--input` option with an authorized temporary UTF-8 JSON file outside the repository. Do not rely on passing large source text as command-line arguments. Preserve non-ASCII characters.
- For large responses, capture bridge stdout into an authorized temporary file using an encoding-safe local mechanism; inspect the complete JSON in bounded reads if the terminal display is truncated. Do not mistake a terminal preview for the complete output. Use a tool execution allowance sufficient for the configured bridge timeouts where available. Remove temporary files created for the run after reconciliation and reporting; do not retain them in the repository.
- Respect bridge capacity and response validation. Record actual provider/model, status, finding count, validation warnings, errors and token usage where returned. A literal quote check is not semantic evidence validation. Do not fabricate results, claim successful review from a truncated response, or repeatedly re-consult to force agreement. A scoped retry after an explicitly resolved operational blocker is permissible; disclose attempts and outcomes.
- The bridge itself retries a provider once, after a short wait, when the first attempt fails quickly with a rate-limit, server or connection error. It does not retry timeouts. Record the `attempts` it reports for each provider in the Cross-Audit Review Record. Validation warnings now also flag invalid `classification` or `risk_level` values and findings without evidence; adjudicate them like other warnings.

**Stage output:** both independent structured responses, or explicit failure/coverage records. If either reviewer is unavailable or its response unusable, label `INCOMPLETE CROSS-AUDIT` and continue a limited-scope assessment where feasible.

## 4. Mandatory cross-model adjudication

Compare all available independent assessments, including unique findings, omissions, conflicting source interpretations, quantitative claims, control assessments, risk ratings and recommendations. Apply the professional criteria in `constraints/AI_AUDIT_PROMPT.md`.

| Candidate issue | Codex initial view | Qwen view | DeepSeek view | Primary source support / verification | Ruling and reason |
|---|---|---|---|---|---|
| F-01 | Actual view or not identified | Actual view or unavailable | Actual view or unavailable | Direct / inferred / unsupported / conflicting; source locators and test results | Accepted / qualified / rejected / unresolved; reason |

- Merge overlaps without suppressing supported minority findings. Distinguish a reviewer not identifying an issue from a reviewer disagreeing or being unavailable.
- Verify material factual claims against the actual source, checking both quote presence and semantic support. For derived claims, verify the original data and reproducible method. Where material new claims or disputes are objectively testable, perform additional authorized local verification as directed by the professional criteria. Record the result and unresolved limitations.
- External opinions are hypotheses, never primary evidence. Model agreement is not a vote or proof. Preserve the blind initial assessment and document material changes to it with evidence-based reasons.

**Stage output:** reconciliation matrix, additional verification records and adjudicated findings.

## 5. Critical challenge and final documents

Complete one targeted critical challenge using `constraints/AI_AUDIT_PROMPT.md` and repair supported deficiencies. Draft both documents from the same final adjudication and deliver each in the current conversation.

- Use `constraints/AUDIT_REPORT_TEMPLATE.md` for the decision, material findings, evidence coverage, analytical procedures and results, material gaps, limitations and required human actions. Keep decision-relevant calculations and primary-source locators in the report. Summarize the effect of any missing review or unequal coverage on the assessment.
- Use `constraints/CROSS_AUDIT_REVIEW_RECORD_TEMPLATE.md` for the retained blind Codex assessment, the actual audit prompt version, external packet coverage, execution status for each reviewer, reconciliation, critical challenge and completion checks. Use the current run's evidence inventory, packet and bridge output together with the retained assessment and adjudication. Follow the write-only rule for debug logs.
- Use the same audit reference, revision, assessment type and cross-audit status in both documents. Use the same source, test and finding IDs for shared items. Give material candidates their own IDs in the review record and link them to final findings where applicable. Preserve the first completed live pair and label subsequent revisions according to `AGENTS.md`.

For each document, follow its template's section order and retain the exact column names and order for standard tables. Add rows as needed. Use “Not available” or “Not applicable” with reasons where appropriate. Put case-specific calculations in supporting tables within the Audit Report when needed.

Before export, check each document's headings and standard table headers against its template with the local script: save the document as a temporary UTF-8 Markdown file outside the repository and run `.\runtime\python.exe tools\check_report_format.py <template> <document>`. Correct any reported difference and delete the temporary file. If the command is blocked or fails, compare manually, disclose this in the delivery message and continue.

## 6. PDF delivery

Freeze both finalized documents. With user authorization, use available local capabilities to export each document under project-root `reports/` using the paired filename rule in `AGENTS.md`. Use the frozen texts for export and retries. Do not rerun the audit or consult reviewers for PDF generation. Verify each path, filename, nonempty content, readability, completeness, layout and pagination as supported. Fit wide tables using column widths, wrapping, or continuation pages with repeated headers.

Standard PDF layout, identical for both documents and for every run:

- Page: A4 landscape, never portrait; margins about 15 mm; no cover page.
- Text: one sans-serif font (Segoe UI or Arial), body about 9.5 pt; use an installed Chinese font such as Microsoft YaHei for any Chinese characters, so no character is lost.
- Headings: document title about 19 pt in dark navy (#0f2a3d); numbered section headings about 13 pt in dark teal (#0f5c57) with a thin teal rule underneath.
- Tables: full page width; header row with a dark teal (#0f5c57) background and white bold text; thin grey cell borders; light alternate row shading; text wraps inside cells; the header row repeats on each continuation page.
- Running header: `JL INSURANCE LIMITED` at top left and the document type (`AUDIT REPORT` or `CROSS-AUDIT REVIEW RECORD`) at top right.
- Footer: the audit reference at bottom left and `Page x of y` at bottom right.
- No other colours, images, logos or decoration.

Use the same export method for both documents of a pair. If the available tool cannot produce part of this layout, keep A4 landscape, apply the closest supported style and disclose the difference in the delivery message. Before delivery, confirm that every page of each PDF is landscape.

Report each file's actual export and verification outcome independently of the audit's completion status. Provide paths for verified PDFs. If an export or verification fails, provide both frozen texts in the current conversation and preserve any verified PDF. Retry only the affected export from the frozen text when feasible.

## Completion gates

- Required context loaded; actual source inventory, readability and coverage recorded; usable audit object established.
- Independent Codex assessment retained before any external opinions; relevant procedures actually performed or limitations disclosed.
- Both Qwen and DeepSeek independently consulted on the same authorized source packet; both usable responses received. If not, `INCOMPLETE CROSS-AUDIT` is mandatory. Disclose any unequal or partial source coverage even when both responses are usable.
- Material model agreements, disagreements and unique findings adjudicated against primary sources, with objective verification where applicable and feasible. No unsupported claim of verification or consensus.
- Professional criteria applied; single critical challenge completed; actual prompt version recorded.
- Both finalized conversation documents follow their respective templates. Shared metadata and identifiers agree. The Audit Report contains the decision and material source evidence. The Cross-Audit Review Record documents both review outcomes and the evidence-based rulings.
- When authorized, export both finalized documents as a paired set. Report actual export and verification for each PDF separately from the cross-audit completion decision.

## Evaluation

Use varied synthetic or explicitly designated practice cases in separate sessions; do not persist them as fixed background or tailor the harness to one sample. Compare the independent Codex initial assessment with the final cross-audit on the same materials; humans assess material issue coverage, false positives, evidence accuracy, severity calibration and verification quality. Record model/bridge status, prompt version and observed performance for reproducibility. Preserve the original live output for the assignment's written evaluation. A Codex-only experimental baseline is not a substitute for the mandatory cross-audit in a normal run.
