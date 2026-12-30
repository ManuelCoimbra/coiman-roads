# CMR Detailed Milestones 28-01

This file contains 50 detailed tasks across 5 parent milestones. It is part of the [detailed milestone register](../../DETAILED_MILESTONE_REGISTER.md). The period index owns each parent title, target window and workstream. Common dependencies and approval gates are defined once in the register. Read only the required parent section.

## Parent 28-01

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0321 | **Define article scope.** List the article families, geographic boundaries and content fields required for the this parent milestone | An article scope matrix identifies mandatory, optional and out-of-scope content. |
| CMR-0322 | **Specify editorial structure.** Define page structure, navigation, references, revision history and correction states for the this parent milestone | A reviewed content specification includes examples for each relevant article type. |
| CMR-0323 | **Prepare source evidence.** Collect permitted source references and record publisher, date, licence and claim coverage for the this parent milestone | Every sample factual claim links to dated source evidence. |
| CMR-0324 | **Design content relationships.** Specify canonical links, parent-child relationships, aliases and cross-references for the this parent milestone | Relationship examples pass uniqueness and broken-link checks. |
| CMR-0325 | **Prototype reader workflow.** Prototype the reader path through search, article, references and related entities for the this parent milestone | A testable prototype supports the defined reader tasks without dead ends. |
| CMR-0326 | **Implement approved workflow.** If implementation is approved, build the bounded the this parent milestone workflow without making Maps a prerequisite. | The workflow passes its agreed functional acceptance tests. |
| CMR-0327 | **Test editorial operations.** Test creation, review, correction, rollback, attribution and moderation paths for the this parent milestone | Test records demonstrate auditable handling of each editorial state. |
| CMR-0328 | **Test accessibility and localisation.** Check keyboard use, screen readers, text scaling, language labels and PT-PT editorial consistency for the this parent milestone | A documented accessibility and localisation checklist has no unresolved release-blocking issue. |
| CMR-0329 | **Audit factual quality.** Sample-check the this parent milestone for unsupported claims, outdated facts, ambiguous wording and missing citations. | An editorial audit records sample size, defects and remediation status. |
| CMR-0330 | **Prepare publication evidence.** Compile coverage, source quality, correction process and known limitations for the this parent milestone | A publication dossier supports a clear go, defer or reject decision. |

## Parent 28-02

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0331 | **Define coverage units.** Choose the geographic and subject units used to measure the this parent milestone | A coverage schema defines units and inclusion rules. |
| CMR-0332 | **Build geographic inventory.** List the relevant mainland, island, regional, municipal and local coverage units for the this parent milestone | The inventory includes identifiers and boundary/source references. |
| CMR-0333 | **Map source availability.** Record which authoritative sources cover each unit and domain in the this parent milestone | Coverage matrix distinguishes available, partial, missing and restricted data. |
| CMR-0334 | **Measure completeness.** Calculate required-field and feature coverage for the this parent milestone using a documented denominator. | Coverage metrics can be reproduced from the dataset snapshot. |
| CMR-0335 | **Measure freshness.** Compare source update dates and CMR ingestion dates for the this parent milestone | Freshness results include thresholds and stale-data counts. |
| CMR-0336 | **Identify geographic bias.** Compare urban, rural, remote, coastal, mountain and island representation in the this parent milestone | A gap report identifies underrepresented geographies and causes. |
| CMR-0337 | **Prioritise gaps.** Rank missing coverage by user impact, source quality, cost and maintenance effort for the this parent milestone | A prioritised backlog includes rationale and dependencies. |
| CMR-0338 | **Validate sample areas.** Manually inspect representative areas and records within the this parent milestone | Inspection records include sample selection, findings and corrections. |
| CMR-0339 | **Publish coverage statement.** Prepare precise supported-area and excluded-area wording for the this parent milestone | The statement does not imply national completeness without evidence. |
| CMR-0340 | **Review expansion gate.** Assess whether the next coverage increment has adequate sources, quality and maintenance capacity. | A recorded decision approves, defers or rejects the proposed expansion. |

## Parent 28-03

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0341 | **Define the data slice.** Specify the entities, fields, relationships, geography and time range covered by the this parent milestone | A versioned data-scope definition names required and excluded records. |
| CMR-0342 | **Inventory candidate sources.** List candidate publishers, datasets, formats, geographic coverage and update frequency for the this parent milestone | A source inventory records authoritative URLs and retrieval dates. |
| CMR-0343 | **Check reuse rights.** Review licence, attribution, redistribution, derivative-work and commercial-use terms for the this parent milestone | Each source has a documented rights decision or is marked unusable pending review. |
| CMR-0344 | **Profile sample data.** Inspect representative samples for completeness, accuracy, duplicates, encoding, geometry and temporal gaps in the this parent milestone | A reproducible profiling report includes counts, defects and sample limitations. |
| CMR-0345 | **Define canonical mapping.** Map source fields and identifiers to the CMR canonical model for the this parent milestone | A field-mapping specification covers transformations, nulls and rejected values. |
| CMR-0346 | **Build a controlled import prototype.** If approved, create a repeatable non-production import for the this parent milestone, retaining source and transformation provenance. | A sample import can be repeated and produces the same validated output. |
| CMR-0347 | **Validate records.** Run schema, identifier, relationship, geometry and date checks on the this parent milestone | Validation output lists pass rates, rejected records and actionable defect examples. |
| CMR-0348 | **Test change handling.** Test additions, corrections, removals and superseded facts affecting the this parent milestone | A change test demonstrates traceability from source revision to resulting CMR record. |
| CMR-0349 | **Document uncertainty.** Record missing, disputed, inferred, stale and low-confidence information in the this parent milestone | Uncertainty states are explicit and cannot be mistaken for verified facts. |
| CMR-0350 | **Review publication readiness.** Assess whether the validated the this parent milestone dataset meets its intended use and publication boundary. | A signed review records coverage, known gaps, rights and release recommendation. |

## Parent 28-04

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0351 | **Define geographic extent.** Specify the test area, boundary, scale range, feature classes and excluded geography for the this parent milestone | A versioned extent and feature-scope file is reviewed. |
| CMR-0352 | **Audit geographic sources.** Inventory road, boundary, address, building and place sources relevant to the this parent milestone | Source records include licence, positional accuracy, update frequency and coverage. |
| CMR-0353 | **Check geometry integrity.** Profile coordinate reference systems, invalid shapes, duplicate features and positional anomalies in the this parent milestone | A reproducible geometry report quantifies defects and rejected features. |
| CMR-0354 | **Model spatial relationships.** Define identifiers, topology, grade separation, direction, access and temporal validity for the this parent milestone | Representative entities and relationships pass schema and topology checks. |
| CMR-0355 | **Prototype map presentation.** Prototype MapLibre rendering, labels, symbols, layer order and interaction for the this parent milestone | A bounded prototype renders the sample data at agreed scales and devices. |
| CMR-0356 | **Build approved pipeline.** If approved, implement the CMR-owned ingestion, validation and tile pipeline for the this parent milestone | A repeatable non-production pipeline creates versioned outputs from authorised inputs. |
| CMR-0357 | **Test interaction and search.** Test selection, feature details, search hand-off and Wiki linking for the this parent milestone | Defined user journeys complete with correct feature identity and fallback states. |
| CMR-0358 | **Test offline behaviour.** Measure package creation, storage, updates, interrupted downloads and recovery for the this parent milestone | Offline tests report package size, integrity and recovery results. |
| CMR-0359 | **Benchmark quality and performance.** Measure rendering, query latency, tile delivery, memory and geometry quality for the this parent milestone | Benchmark results meet or document gaps against approved thresholds. |
| CMR-0360 | **Review map release scope.** Assess geography, data freshness, visual defects, accessibility and known limitations for the this parent milestone | A map-readiness report supports a bounded go or defer decision. |

## Parent 28-05

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0361 | **Define article scope.** List the article families, geographic boundaries and content fields required for the this parent milestone | An article scope matrix identifies mandatory, optional and out-of-scope content. |
| CMR-0362 | **Specify editorial structure.** Define page structure, navigation, references, revision history and correction states for the this parent milestone | A reviewed content specification includes examples for each relevant article type. |
| CMR-0363 | **Prepare source evidence.** Collect permitted source references and record publisher, date, licence and claim coverage for the this parent milestone | Every sample factual claim links to dated source evidence. |
| CMR-0364 | **Design content relationships.** Specify canonical links, parent-child relationships, aliases and cross-references for the this parent milestone | Relationship examples pass uniqueness and broken-link checks. |
| CMR-0365 | **Prototype reader workflow.** Prototype the reader path through search, article, references and related entities for the this parent milestone | A testable prototype supports the defined reader tasks without dead ends. |
| CMR-0366 | **Implement approved workflow.** If implementation is approved, build the bounded the this parent milestone workflow without making Maps a prerequisite. | The workflow passes its agreed functional acceptance tests. |
| CMR-0367 | **Test editorial operations.** Test creation, review, correction, rollback, attribution and moderation paths for the this parent milestone | Test records demonstrate auditable handling of each editorial state. |
| CMR-0368 | **Test accessibility and localisation.** Check keyboard use, screen readers, text scaling, language labels and PT-PT editorial consistency for the this parent milestone | A documented accessibility and localisation checklist has no unresolved release-blocking issue. |
| CMR-0369 | **Audit factual quality.** Sample-check the this parent milestone for unsupported claims, outdated facts, ambiguous wording and missing citations. | An editorial audit records sample size, defects and remediation status. |
| CMR-0370 | **Prepare publication evidence.** Compile coverage, source quality, correction process and known limitations for the this parent milestone | A publication dossier supports a clear go, defer or reject decision. |
