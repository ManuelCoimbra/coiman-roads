# CMR Detailed Milestones 27-17

This file contains 50 detailed tasks across 5 parent milestones. It is part of the [detailed milestone register](../../DETAILED_MILESTONE_REGISTER.md). The period index owns each parent title, target window and workstream. Common dependencies and approval gates are defined once in the register. Read only the required parent section.

## Parent 27-17

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0161 | **Define supported journeys.** Specify road classes, modes, vehicle profiles, geography and route types | A test-case catalogue defines supported and explicitly unsupported journeys. |
| CMR-0162 | **Verify network prerequisites.** Check routable connectivity, direction, turn restrictions, access, levels and temporal validity | Network validation reports coverage and critical topology defects. |
| CMR-0163 | **Model legal constraints.** Map applicable tolls, vehicle restrictions, access windows and legal effective dates | Each rule has jurisdiction, source, effective interval and test cases. |
| CMR-0164 | **Prepare reference routes.** Create representative expected routes and edge cases | Reference cases include expected feasibility and documented reasoning. |
| CMR-0165 | **Prototype route calculation.** Run non-operational routing simulations on validated network subsets. | Simulation output is reproducible and includes route explanations. |
| CMR-0166 | **Implement approved routing.** Only after the relevant implementation gate, implement the bounded routing capability. | The approved scope passes functional route feasibility tests. |
| CMR-0167 | **Test recovery and rerouting.** Test missed turns, closures, diversions, GPS loss, stale feeds and route oscillation | Each scenario has an expected recovery result and recorded test outcome. |
| CMR-0168 | **Test driver interaction.** Evaluate manoeuvre clarity, lane context, audio priority, parked mode and distraction limits | Usability and distraction reviews record findings and blocking defects. |
| CMR-0169 | **Run safety and legal review.** Review foreseeable misuse, false guidance, data uncertainty and applicable legal obligations | A documented review identifies residual risks and required mitigations. |
| CMR-0170 | **Gate operational exposure.** Assess monitoring, incident response, rollback, coverage limits and user-facing status | No live or public exposure proceeds without explicit recorded approval. |

## Parent 27-18

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0171 | **Define release boundary.** Specify the exact features, regions, platforms, user groups and exclusions | A release-scope statement is versioned and reviewable. |
| CMR-0172 | **Set acceptance criteria.** Define measurable functional, quality, privacy, security and operational criteria | Every criterion has a test or evidence source and pass threshold. |
| CMR-0173 | **Prepare test data.** Prepare synthetic or explicitly authorised data, avoiding unapproved personal or medical data. | Test-data provenance and permitted use are recorded. |
| CMR-0174 | **Complete functional checks.** Run the agreed functional test suite | Results identify software version, environment, passed tests and failures. |
| CMR-0175 | **Complete non-functional checks.** Run performance, accessibility, security, reliability and recovery checks relevant to | Reports include thresholds, measured results and unresolved exceptions. |
| CMR-0176 | **Review user-facing limitations.** Write the known limitations, coverage gaps, freshness and unsupported scenarios | Limitations are visible, specific and consistent with actual test evidence. |
| CMR-0177 | **Prepare operations.** Check monitoring, backups, restore, support ownership, incident handling and rollback | An operational readiness checklist is complete with named owners. |
| CMR-0178 | **Conduct release review.** Present test results, risk status and unresolved defects | A recorded release review gives a go, defer or reject recommendation. |
| CMR-0179 | **Obtain explicit approval.** Request owner approval for the specific release and its exact scope. | Approval is explicit, dated and tied to the reviewed build and scope. |
| CMR-0180 | **Publish and monitor.** If approved, publish, monitor agreed indicators and retain a rollback path. | Release record includes version, notes, coverage, monitoring and rollback status. |

## Parent 27-19

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0181 | **Define article scope.** List the article families, geographic boundaries and content fields required | An article scope matrix identifies mandatory, optional and out-of-scope content. |
| CMR-0182 | **Specify editorial structure.** Define page structure, navigation, references, revision history and correction states | A reviewed content specification includes examples for each relevant article type. |
| CMR-0183 | **Prepare source evidence.** Collect permitted source references and record publisher, date, licence and claim coverage | Every sample factual claim links to dated source evidence. |
| CMR-0184 | **Design content relationships.** Specify canonical links, parent-child relationships, aliases and cross-references | Relationship examples pass uniqueness and broken-link checks. |
| CMR-0185 | **Prototype reader workflow.** Prototype the reader path through search, article, references and related entities | A testable prototype supports the defined reader tasks without dead ends. |
| CMR-0186 | **Implement approved workflow.** If implementation is approved, build the bounded workflow without making Maps a prerequisite. | The workflow passes its agreed functional acceptance tests. |
| CMR-0187 | **Test editorial operations.** Test creation, review, correction, rollback, attribution and moderation paths | Test records demonstrate auditable handling of each editorial state. |
| CMR-0188 | **Test accessibility and localisation.** Check keyboard use, screen readers, text scaling, language labels and PT-PT editorial consistency | A documented accessibility and localisation checklist has no unresolved release-blocking issue. |
| CMR-0189 | **Audit factual quality.** Sample-check for unsupported claims, outdated facts, ambiguous wording and missing citations. | An editorial audit records sample size, defects and remediation status. |
| CMR-0190 | **Prepare publication evidence.** Compile coverage, source quality, correction process and known limitations | A publication dossier supports a clear go, defer or reject decision. |

## Parent 27-20

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0191 | **Define article scope.** List the article families, geographic boundaries and content fields required | An article scope matrix identifies mandatory, optional and out-of-scope content. |
| CMR-0192 | **Specify editorial structure.** Define page structure, navigation, references, revision history and correction states | A reviewed content specification includes examples for each relevant article type. |
| CMR-0193 | **Prepare source evidence.** Collect permitted source references and record publisher, date, licence and claim coverage | Every sample factual claim links to dated source evidence. |
| CMR-0194 | **Design content relationships.** Specify canonical links, parent-child relationships, aliases and cross-references | Relationship examples pass uniqueness and broken-link checks. |
| CMR-0195 | **Prototype reader workflow.** Prototype the reader path through search, article, references and related entities | A testable prototype supports the defined reader tasks without dead ends. |
| CMR-0196 | **Implement approved workflow.** If implementation is approved, build the bounded workflow without making Maps a prerequisite. | The workflow passes its agreed functional acceptance tests. |
| CMR-0197 | **Test editorial operations.** Test creation, review, correction, rollback, attribution and moderation paths | Test records demonstrate auditable handling of each editorial state. |
| CMR-0198 | **Test accessibility and localisation.** Check keyboard use, screen readers, text scaling, language labels and PT-PT editorial consistency | A documented accessibility and localisation checklist has no unresolved release-blocking issue. |
| CMR-0199 | **Audit factual quality.** Sample-check for unsupported claims, outdated facts, ambiguous wording and missing citations. | An editorial audit records sample size, defects and remediation status. |
| CMR-0200 | **Prepare publication evidence.** Compile coverage, source quality, correction process and known limitations | A publication dossier supports a clear go, defer or reject decision. |

## Parent 27-21

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0201 | **Define article scope.** List the article families, geographic boundaries and content fields required | An article scope matrix identifies mandatory, optional and out-of-scope content. |
| CMR-0202 | **Specify editorial structure.** Define page structure, navigation, references, revision history and correction states | A reviewed content specification includes examples for each relevant article type. |
| CMR-0203 | **Prepare source evidence.** Collect permitted source references and record publisher, date, licence and claim coverage | Every sample factual claim links to dated source evidence. |
| CMR-0204 | **Design content relationships.** Specify canonical links, parent-child relationships, aliases and cross-references | Relationship examples pass uniqueness and broken-link checks. |
| CMR-0205 | **Prototype reader workflow.** Prototype the reader path through search, article, references and related entities | A testable prototype supports the defined reader tasks without dead ends. |
| CMR-0206 | **Implement approved workflow.** If implementation is approved, build the bounded workflow without making Maps a prerequisite. | The workflow passes its agreed functional acceptance tests. |
| CMR-0207 | **Test editorial operations.** Test creation, review, correction, rollback, attribution and moderation paths | Test records demonstrate auditable handling of each editorial state. |
| CMR-0208 | **Test accessibility and localisation.** Check keyboard use, screen readers, text scaling, language labels and PT-PT editorial consistency | A documented accessibility and localisation checklist has no unresolved release-blocking issue. |
| CMR-0209 | **Audit factual quality.** Sample-check for unsupported claims, outdated facts, ambiguous wording and missing citations. | An editorial audit records sample size, defects and remediation status. |
| CMR-0210 | **Prepare publication evidence.** Compile coverage, source quality, correction process and known limitations | A publication dossier supports a clear go, defer or reject decision. |
