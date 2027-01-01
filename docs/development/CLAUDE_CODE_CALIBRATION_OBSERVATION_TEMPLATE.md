# CMR Manual Calibration Observation Template

**Status:** Blank template. No usage or quality observations have been recorded in this file.
**Purpose:** Collect small, opt-in, privacy-respecting observations during normal CMR development.
**Owner:** CMR project owner.
**Method:** Manual entry only. Do not add telemetry, automatic collection or external reporting.

## 1. Claude Code task observation

Create one record for each completed task where the relevant usage information is visible in Claude Code.

### Record

- Observation ID:
- Date (local):
- Task category:
- Task complexity: low / medium / high
- Task-guide route label:
- Task-guide filename:
- Model identifier as displayed:
- Effort as displayed:
- Required document paths:
- Optional document paths actually selected:
- Planner-reported character count:
- Observed input/context tokens: unavailable unless explicitly shown
- Observed output tokens: unavailable unless explicitly shown
- Elapsed time to validated result:
- Acceptance criteria met: yes / partly / no
- Tests run and result:
- Corrections required: 0 / 1 / 2 / 3+
- Correction severity: none / minor / moderate / major
- Escalation required: yes / no
- Outcome summary (brief, non-sensitive):
- Measurement source: Claude Code UI / other visible local indicator
- Notes on comparability:

### Comparison rules

Compare observations only when task scope, route, selected documents, model identifier and effort are sufficiently similar. Keep materially different tasks in separate groups.

For each group, report:
- Number of observations.
- Median and range for visible token counts and elapsed time.
- Acceptance rate, with the denominator.
- Correction counts and severity.
- Any missing measurements.

Do not infer token counts from character counts. Do not create a token-per-character factor from one observation. Keep planner token estimates null until repeated observations support a defensible calibration method across more than one task category.

## 2. Audit finding quality observation

Use this section when a real development task provides enough independent evidence to review a toolkit result. Record confirmed findings, false positives and independently identified omissions. Do not treat an unreviewed finding as correct.

### Review batch

- Review batch ID:
- Date (local):
- Toolkit and command:
- Repository commit:
- Task category:
- Input class: synthetic fixture / approved project artefact / other
- Number of findings reviewed:
- Confirmed findings:
- False positives:
- Duplicate or redundant findings:
- Independently identified missed findings:
- Findings not assessable:
- Review method:
- Reviewer:

### Individual finding record

- Finding ID or stable rule code:
- Severity reported:
- Expected behaviour:
- Observed behaviour:
- Disposition: confirmed / false positive / missed finding / not assessable
- Short rationale, without copying source content:
- Follow-up issue or test reference:
- Follow-up status:

### Review rules

- A false positive requires evidence that the reported condition is not a defect under the applicable contract.
- A missed finding requires an independently identified condition that the applicable contract says the toolkit should detect.
- Do not count unreviewed results as confirmed.
- Keep the number of reviewed findings and the number not assessable visible. Never hide them from the denominator.
- Separate synthetic-fixture results from results on approved project artefacts.
- Do not use a single review batch to claim a stable false-positive or missed-finding rate.
- Record rule changes separately and preserve before/after test evidence.

## 3. Privacy and data handling

Record metadata and aggregate outcomes only. Do not copy prompts, conversation transcripts, source text, code excerpts, credentials, personal information or sensitive data into these records.

Use repository paths, task labels, rule codes and issue references only where they do not expose sensitive information. If a reference could expose sensitive content, omit it and record a non-sensitive local identifier.

Do not attach Claude Code screenshots or session exports unless a separate review establishes that they contain no prohibited content and the owner explicitly approves their storage.

## 4. Phase 7 completion evidence

These records support later review. They do not automatically close Phase 7 or authorise changes to the context planner, toolkit rules, dependencies or public interfaces.

Before proposing calibration or quality targets, confirm that:
1. Observations cover repeated tasks and more than one relevant task category.
2. Comparable runs use matching route, selected documents, model and effort where applicable.
3. Missing values and exclusions are reported.
4. Results include sample sizes and appropriate summary statistics.
5. Finding reviews distinguish confirmed, false-positive, missed and unassessable cases.
6. Any proposed change has a bounded scope, tests and separate owner approval where required.

**Current status:** As of 1 January 2027, [one finding review batch](2027-01-01-play-recreation-finding-review-batch.md) has been recorded in a separate file. It covers one register and does not support a quality rate. No actual Claude Code token observations have been added. This template does not supply the missing measurements.
