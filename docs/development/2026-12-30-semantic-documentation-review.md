# Semantic Documentation Review, 30 December 2026

**Repository:** `ManuelCoimbra/coiman-roads`  
**Reviewed baseline:** `52a4a6635928bce9e6bca2fe3f81bb636df8e388`  
**Purpose:** Review documentation structure, product boundaries, approval language, release planning, source evidence and Claude Code context routing.

## Review scope

The repository inventory contains 220 Markdown files totalling 1,738,221 bytes. No Markdown file exceeds 25,000 bytes. The largest files are the AML cross-category source-readiness backlog (24,947 characters), the AML Priority A dataset audit (24,899) and the AML emergency and safety category audit (24,832).

This review examined the complete file inventory and the main governance and Claude routing layers, plus the core product and release documents, platform architecture, data foundation and lifecycle, map and historical imagery specifications, navigation and mobility capability documents, territorial and health boundaries, Portugal research indexes and selected source audits, and all seven parent-milestone indexes.

This is not a literal line-by-line review of all 220 Markdown files or all 1,000 detailed milestone tasks. Some individual research records and detailed task sections remain outside this pass. No claim of complete semantic certification is made.

## Findings

### 1. Milestone index names do not match their target dates

The seven index files contain 100 parent milestones in total. Their IDs and counts are consistent with the Detailed Milestone Register:

| Index file | Parent IDs | Count | Actual target windows shown |
|---|---:|---:|---|
| `2027-H1.md` | 27-01 to 27-16 | 16 | January to April 2027 |
| `2027-H2.md` | 27-17 to 27-32 | 16 | April to September 2027 |
| `2028-H1.md` | 28-01 to 28-12 | 12 | Q3 to Q4 2027 |
| `2028-H2.md` | 28-13 to 28-23 | 11 | Q1 to Q2 2028 |
| `2028-2029.md` | 29-01 to 29-19 | 19 | Q3 2028 to Q2 2029 |
| `2029-2030.md` | 30-01 to 30-17 | 17 | Q3 2029 to Q2 2030 |
| `2030-onwards.md` | 31-01 to 31-09 | 9 | H2 2030 to 2032 onward |

The first four filenames and index headings therefore do not describe the target periods shown in their own tables. The 2027 indexes also overlap in April, and the 2028 indexes place 2027 work under 2028 labels.

**Action required:** The project owner must choose whether to rename/reorganise the indexes around their actual date ranges or revise the target windows. This review does not change dates, milestone IDs, task content or schedule commitments.

### 2. Release acceptance coverage is incomplete across the product model

The product model contains four product areas: Wiki, Maps, Navigation and What If?. Those Old Times is a dedicated historical experience within the CMR ecosystem.

The MVP and Release Acceptance Criteria explicitly define independent release readiness for Wiki, Maps and Navigation. They describe What If? and Those Old Times mainly through their separation from operational routing. The roadmap allows other content-led experiences to progress when their source and editorial requirements are ready, but does not define separate release acceptance tracks for What If? or Those Old Times.

**Action required:** Decide whether What If? and Those Old Times may enter alpha, pilot or beta independently. If they may, add concise release gates that reference their canonical specifications. If they may not, state the intended release restriction explicitly. No release policy has been inferred or changed here.

### 3. Approval language needed tighter scope

Two statements used broad wording that could be read as approving every proposal, policy, architecture decision or research conclusion in the repository. The project concept approves product and capability concepts at concept and requirements level. Other documents explicitly remain architecture proposals, initial policy proposals or concept-stage research.

The wording in the project concept and aviation capability specification has been narrowed to the concepts they actually own. The What If? specification now states its approved concept and requirements status and retains its implementation boundary.

No implementation, data acquisition, provider contact, external integration, spending, deployment, pilot or release permission is added.

### 4. Canonical ownership and source uncertainty

The reviewed core documents generally maintain clear ownership:
- Roadmap owns release timing and sequencing.
- MVP criteria own release evidence and acceptance.
- Product Requirements acts as an index.
- Data Foundation owns canonical identity, relationships, provenance and temporal modelling.
- Data Standards owns evidence and source-quality rules.
- Data Ingestion owns the pipeline lifecycle.
- Focused domain documents own their respective product requirements and source inventories.

The AML source audits consistently distinguish catalogue metadata from feature survey dates, resource state from operational status, public visibility from reuse rights, and GIS query capability from permission to acquire or publish data. No change to source classifications or acquisition status was made.

### 5. Claude Code context structure

The task-guide index contains six focused guides. Their routes use one canonical Start with document and optional Add when needed documents. The context planner remains read-only and does not inject hidden context, call external models or make project approvals.

The four established context budgets remain within their documented limits:
- `CLAUDE.md`: 4,997 / 6,000 characters.
- Task-guide index: 2,442 / 3,000.
- Documentation index: 7,256 / 12,000.
- Detailed milestone register: 2,327 / 4,000.

The repository contains no Markdown file above 25,000 characters.

## Validation limits

The full-repository audit was run on the reviewed baseline `52a4a6635928bce9e6bca2fe3f81bb636df8e388` through GitHub Actions workflow-dispatch run [52861710122](https://github.com/ManuelCoimbra/coiman-roads/actions/runs/52861710122). It passed:
- 220 Markdown files checked.
- 1,000 task definitions found.
- 0 errors and 0 warnings.
- 8 canonical document ownership entries.
- 0 advisory conflict candidates.
- All 76 Python tests passed.
- The empty template and all four populated research registers validated; their coverage checks and draft report generation completed successfully.

A local clone was also attempted for direct inspection, but the environment could not resolve `github.com`. The successful hosted full audit provides the repository-wide structural validation that was unavailable locally. It does not replace the semantic review of every individual research record or detailed milestone task section.

The subsequent PR #80 changed-file documentation check also passed. Its full-repository audit step was skipped because the change was below the broad-documentation threshold.

The review also did not independently verify every external source, legal statement, licence or dataset claim. The source reports retain their own dates, methods and limitations.

## Changes in this review

- Narrowed the project-wide concept approval sentence to the product and capability concepts described in the Project Concept document.
- Narrowed the aviation approval sentence to the aviation capabilities described in section 38.
- Clarified the What If? concept and requirements approval status and its implementation boundary.
- Added this review report to the documentation index.

No product scope, approved dates, milestone IDs, source records, technical decisions, data permissions or release approvals were changed.

## Outstanding owner decisions

1. Correct the milestone index naming or the target windows, without silently changing the schedule.
2. Decide whether What If? and Those Old Times need independent release acceptance tracks.
3. Run the full repository audit when a local checkout or workflow-dispatch capability is available.
4. Complete the remaining semantic review of individual research records and detailed milestone task sections.
