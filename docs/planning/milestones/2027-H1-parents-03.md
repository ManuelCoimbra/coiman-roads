# CMR Detailed Milestones 27-11

This file contains 50 detailed tasks across 5 parent milestones. It is part of the [detailed milestone register](../../DETAILED_MILESTONE_REGISTER.md). The period index owns the order, workstream and expected outcome of each parent. Common dependencies and approval gates are defined once in the register. Read only the required parent section.

## Parent 27-11

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0101 | **Define article scope.** List the article families, geographic boundaries and content fields required | An article scope matrix identifies mandatory, optional and out-of-scope content. |
| CMR-0102 | **Specify editorial structure.** Define page structure, navigation, references, revision history and correction states | A reviewed content specification includes examples for each relevant article type. |
| CMR-0103 | **Prepare source evidence.** Collect permitted source references and record publisher, date, licence and claim coverage | Every sample factual claim links to dated source evidence. |
| CMR-0104 | **Design content relationships.** Specify canonical links, parent-child relationships, aliases and cross-references | Relationship examples pass uniqueness and broken-link checks. |
| CMR-0105 | **Prototype reader workflow.** Prototype the reader path through search, article, references and related entities | A testable prototype supports the defined reader tasks without dead ends. |
| CMR-0106 | **Implement approved workflow.** If implementation is approved, build the bounded workflow without making Maps a prerequisite. | The workflow passes its agreed functional acceptance tests. |
| CMR-0107 | **Test editorial operations.** Test creation, review, correction, rollback, attribution and moderation paths | Test records demonstrate auditable handling of each editorial state. |
| CMR-0108 | **Test accessibility and localisation.** Check keyboard use, screen readers, text scaling, language labels and PT-PT editorial consistency | A documented accessibility and localisation checklist has no unresolved release-blocking issue. |
| CMR-0109 | **Audit factual quality.** Sample-check for unsupported claims, outdated facts, ambiguous wording and missing citations. | An editorial audit records sample size, defects and remediation status. |
| CMR-0110 | **Prepare publication evidence.** Compile coverage, source quality, correction process and known limitations | A publication dossier supports a clear go, defer or reject decision. |

## Parent 27-12

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0111 | **Collect results.** List completed, blocked and deferred work from 27-01 to 27-15. | A dated report with a link for each result. |
| CMR-0112 | **Compare estimates with actual time.** | The estimate register shows actual time or "unknown". |
| CMR-0113 | **Review capacity.** Include other projects and tool limits. | Stated hours for the second quarter. |
| CMR-0114 | **Review risks, assumptions and open decisions.** | Each has a state, an action and a review date. |
| CMR-0115 | **Review scope and quality.** Include dependencies, coverage and product maturity. | Each quarterly point in the [roadmap](../../ROADMAP.md) has an answer. |
| CMR-0116 | **Check the 27-16 gates.** | Each of the ten gates is met or has a next action. |
| CMR-0117 | **Re-estimate the Wiki alpha.** | A new estimate with its basis. |
| CMR-0118 | **Re-estimate Maps research.** This does not start Maps work. | A new estimate with its basis. |
| CMR-0119 | **Re-estimate shared-foundation work.** | A new estimate with its basis. |
| CMR-0120 | **Decide the next quarter.** Present any change to the order. | A recorded decision, and an approved roadmap update if the order changes. |

## Parent 27-13

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0121 | **Write the prototype brief.** State what the first prototype did not test. | A brief that meets all eight conditions, approved before any code. |
| CMR-0122 | **Prepare content.** Use made-up or specifically approved test content. | The origin and permitted use of each item are recorded. |
| CMR-0123 | **Prototype article rendering.** Cover each approved article family, including a long article. | Each family shows its required fields. |
| CMR-0124 | **Prototype navigation.** | Reader tasks finish with no dead end. |
| CMR-0125 | **Prototype references.** Show claims without a source clearly. | Every claim shows a source or "no source". |
| CMR-0126 | **Prototype revision history.** | Two versions can be compared, with the reason for the change. |
| CMR-0127 | **Prototype correction and disputed states.** | Each state from 27-07 is shown and explained. |
| CMR-0128 | **Test accessibility and language.** Check keyboard, screen reader, contrast, text size and PT-PT labels. | Results with every open problem listed. |
| CMR-0129 | **Record results.** Include limits, clean-up and rollback. | A result for every pass criterion, including failures. |
| CMR-0130 | **Ask for the next decision.** | A recorded decision. No implementation is inferred. |

## Parent 27-14

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0131 | **Write the search brief.** List article types, entity types, reader tasks and exclusions. | A brief that meets all eight conditions, approved before any code. |
| CMR-0132 | **Define matching rules.** Cover names, aliases, codes, accents and spaces. | Each rule has an example. |
| CMR-0133 | **Prepare a test set.** Include similar names and searches with no result. | Made-up searches with expected results. |
| CMR-0134 | **Define results and order.** Show the type and context of each result. | Similar names can be told apart. |
| CMR-0135 | **Prototype the search.** | It runs locally with the approved test content. |
| CMR-0136 | **Run the test set.** | Passed and failed searches are listed. |
| CMR-0137 | **Test failures.** Cover empty, unclear and very long searches. | Each case gives a clear message. |
| CMR-0138 | **Test accessibility.** Check keyboard, screen reader and text size. | Results with every open problem listed. |
| CMR-0139 | **Measure speed at pilot size.** | Time, number of articles and laptop are recorded. |
| CMR-0140 | **Record results and ask for the next decision.** | Results, limits and a recorded decision. |

## Parent 27-15

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0141 | **Define the data slice.** Specify the entities, fields, relationships, geography and time range | A versioned data-scope definition names required and excluded records. |
| CMR-0142 | **Inventory candidate sources.** List candidate publishers, datasets, formats, geographic coverage and update frequency | A source inventory records authoritative URLs and retrieval dates. |
| CMR-0143 | **Check reuse rights.** Review licence, attribution, redistribution, derivative-work and commercial-use terms | Each source has a documented rights decision or is marked unusable pending review. |
| CMR-0144 | **Profile sample data.** Inspect representative samples for completeness, accuracy, duplicates, encoding, geometry and temporal gaps | A reproducible profiling report includes counts, defects and sample limitations. |
| CMR-0145 | **Define canonical mapping.** Map source fields and identifiers to the CMR canonical model | A field-mapping specification covers transformations, nulls and rejected values. |
| CMR-0146 | **Build a controlled import prototype.** If approved, create a repeatable non-production import, retaining source and transformation provenance. | A sample import can be repeated and produces the same validated output. |
| CMR-0147 | **Validate records.** Run schema, identifier, relationship, geometry and date checks | Validation output lists pass rates, rejected records and actionable defect examples. |
| CMR-0148 | **Test change handling.** Test additions, corrections, removals and superseded facts that affect the CMR records. | A change test demonstrates traceability from source revision to resulting CMR record. |
| CMR-0149 | **Document uncertainty.** Record missing, disputed, inferred, stale and low-confidence information | Uncertainty states are explicit and cannot be mistaken for verified facts. |
| CMR-0150 | **Review publication readiness.** Assess whether the validated dataset meets its intended use and publication boundary. | A signed review records coverage, known gaps, rights and release recommendation. |
