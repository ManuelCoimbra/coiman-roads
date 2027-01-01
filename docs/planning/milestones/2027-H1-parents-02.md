# CMR Detailed Milestones 27-06

This file contains 50 detailed tasks across 5 parent milestones. It is part of the [detailed milestone register](../../DETAILED_MILESTONE_REGISTER.md). The period index owns the order, workstream and expected outcome of each parent. Common dependencies and approval gates are defined once in the register. Read only the required parent section.

## Parent 27-06

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0051 | **Set the decision boundary.** Write down the decisions within scope, those outside scope, and the person authorised to approve each one. | A reviewed scope note lists inclusions, exclusions and approval authority. |
| CMR-0052 | **Record assumptions.** List technical, legal, staffing, source and timing assumptions that affect this work. | An assumption register assigns an owner and review date to every material assumption. |
| CMR-0053 | **Map dependencies.** Identify upstream inputs, downstream consumers and blocking dependencies | A dependency map names each dependency and its current status. |
| CMR-0054 | **Define risks.** Assess failure modes, likelihood, impact, detection and mitigation | A risk entry exists for each material failure mode, with an owner and trigger. |
| CMR-0055 | **Define decisions.** Prepare the options, evidence and decision criteria required to progress | A decision record documents the selected option or explicitly records that no decision was made. |
| CMR-0056 | **Break down work.** Split into reviewable tasks with owners, estimates and prerequisites. | A task breakdown has measurable outputs and no hidden cross-team dependency. |
| CMR-0057 | **Review capacity.** Estimate the available development and review capacity needed | The estimate states assumptions, tool limits, contingency and competing work. |
| CMR-0058 | **Run a checkpoint.** Compare actual progress with the planned order and effort estimates, and record variances. | A dated checkpoint report explains completed, blocked and deferred work. |
| CMR-0059 | **Resolve blockers.** Assign actions for blockers affecting the work, or formally defer the dependent scope. | Every blocker has an owner, next action and review date. |
| CMR-0060 | **Approve the next stage.** Present the evidence and request the specific next-stage decision. | A recorded approval or rejection exists; no approval is inferred from task completion. |

## Parent 27-07

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0061 | **Set the slice boundary.** List the entities, fields and exclusions. | A versioned list of what is in and out. |
| CMR-0062 | **Define entities and identifiers.** Include names, aliases and codes. | Each entity type has an identifier rule and an example. |
| CMR-0063 | **Define relationships.** Include ordered lists, such as exits. | Each relationship has a direction, a rule and an example. |
| CMR-0064 | **Define references.** Keep the place in a source with each citation. | One source supports two claims in different places. |
| CMR-0065 | **Define revisions.** Compare storing changes with storing full versions. | Options and a recommendation for 27-10. |
| CMR-0066 | **Define claim and correction states.** Use the status words from 27-04. | Every state has a meaning and allowed changes. |
| CMR-0067 | **Define dates and validity.** Separate event, source and review dates. | Examples with a known, an unknown and an ended date. |
| CMR-0068 | **Prepare made-up examples.** Cover normal and difficult cases. | Examples are labelled as made up and cover every rule. |
| CMR-0069 | **Check the slice.** Compare it with the 27-04 gaps, the prototype findings and assumption A11. | Each gap and finding is covered, or left open with a reason. |
| CMR-0070 | **Approve the slice.** Ask for the specific decision. | A recorded approval or rejection. |

## Parent 27-08

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0071 | **Define article scope.** List the article families, geographic boundaries and content fields required | An article scope matrix identifies mandatory, optional and out-of-scope content. |
| CMR-0072 | **Specify editorial structure.** Define page structure, navigation, references, revision history and correction states | A reviewed content specification includes examples for each relevant article type. |
| CMR-0073 | **Prepare source evidence.** Collect permitted source references and record publisher, date, licence and claim coverage | Every sample factual claim links to dated source evidence. |
| CMR-0074 | **Design content relationships.** Specify canonical links, parent-child relationships, aliases and cross-references | Relationship examples pass uniqueness and broken-link checks. |
| CMR-0075 | **Prototype reader workflow.** Prototype the reader path through search, article, references and related entities | A testable prototype supports the defined reader tasks without dead ends. |
| CMR-0076 | **Implement approved workflow.** If implementation is approved, build the bounded workflow without making Maps a prerequisite. | The workflow passes its agreed functional acceptance tests. |
| CMR-0077 | **Test editorial operations.** Test creation, review, correction, rollback, attribution and moderation paths | Test records demonstrate auditable handling of each editorial state. |
| CMR-0078 | **Test accessibility and localisation.** Check keyboard use, screen readers, text scaling, language labels and PT-PT editorial consistency | A documented accessibility and localisation checklist has no unresolved release-blocking issue. |
| CMR-0079 | **Audit factual quality.** Sample-check for unsupported claims, outdated facts, ambiguous wording and missing citations. | An editorial audit records sample size, defects and remediation status. |
| CMR-0080 | **Prepare publication evidence.** Compile coverage, source quality, correction process and known limitations | A publication dossier supports a clear go, defer or reject decision. |

## Parent 27-09

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0081 | **Define quality dimensions.** Identify correctness, completeness, consistency, freshness and confidence measures | A quality specification defines each measure and its interpretation. |
| CMR-0082 | **Create representative fixtures.** Prepare normal, boundary, malformed and regression examples | Fixtures are versioned and traceable to acceptance criteria. |
| CMR-0083 | **Automate structural checks.** Add or specify repeatable schema, identifier, link and invariant checks | Automated results are reproducible and fail on seeded defects. |
| CMR-0084 | **Test failure handling.** Exercise missing, stale, contradictory and unavailable inputs that affect the workflow. | Each failure mode produces a documented safe and understandable state. |
| CMR-0085 | **Measure performance.** Measure latency, throughput, memory, storage or processing cost | Benchmarks include hardware, dataset size and repeatable commands. |
| CMR-0086 | **Review accessibility.** Evaluate keyboard, screen reader, contrast, text scaling and interaction requirements | Findings map to applicable accessibility criteria and severity. |
| CMR-0087 | **Review privacy and security.** Threat-model data flows, permissions, retention, access and abuse risks | A review records mitigations and unresolved risks. |
| CMR-0088 | **Run regression suite.** Re-run the relevant regression set after changes | No known release-blocking regression remains unexplained. |
| CMR-0089 | **Triage defects.** Classify defects by severity, scope, reproducibility and owner | Each blocker has a disposition and retest evidence. |
| CMR-0090 | **Record quality decision.** Summarise measured quality and residual limitations | A reviewer can reproduce the decision from linked evidence. |

## Parent 27-10

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0091 | **Set the decision boundary.** Write down the decisions within scope, those outside scope, and the person authorised to approve each one. | A reviewed scope note lists inclusions, exclusions and approval authority. |
| CMR-0092 | **Record assumptions.** List technical, legal, staffing, source and timing assumptions that affect this work. | An assumption register assigns an owner and review date to every material assumption. |
| CMR-0093 | **Map dependencies.** Identify upstream inputs, downstream consumers and blocking dependencies | A dependency map names each dependency and its current status. |
| CMR-0094 | **Define risks.** Assess failure modes, likelihood, impact, detection and mitigation | A risk entry exists for each material failure mode, with an owner and trigger. |
| CMR-0095 | **Define decisions.** Prepare the options, evidence and decision criteria required to progress | A decision record documents the selected option or explicitly records that no decision was made. |
| CMR-0096 | **Break down work.** Split into reviewable tasks with owners, estimates and prerequisites. | A task breakdown has measurable outputs and no hidden cross-team dependency. |
| CMR-0097 | **Review capacity.** Estimate the available development and review capacity needed | The estimate states assumptions, tool limits, contingency and competing work. |
| CMR-0098 | **Run a checkpoint.** Compare actual progress with the planned order and effort estimates, and record variances. | A dated checkpoint report explains completed, blocked and deferred work. |
| CMR-0099 | **Resolve blockers.** Assign actions for blockers affecting the work, or formally defer the dependent scope. | Every blocker has an owner, next action and review date. |
| CMR-0100 | **Approve the next stage.** Present the evidence and request the specific next-stage decision. | A recorded approval or rejection exists; no approval is inferred from task completion. |
