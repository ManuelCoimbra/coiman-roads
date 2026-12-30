# CMR Detailed Milestones 31-01

This file contains 50 detailed tasks across 5 parent milestones. It is part of the [detailed milestone register](../../DETAILED_MILESTONE_REGISTER.md). The period index owns each parent title, target window and workstream. Common dependencies and approval gates are defined once in the register. Read only the required parent section.

## Parent 31-01

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0911 | **Define supported journeys.** Specify road classes, modes, vehicle profiles, geography and route types for the this parent milestone | A test-case catalogue defines supported and explicitly unsupported journeys. |
| CMR-0912 | **Verify network prerequisites.** Check routable connectivity, direction, turn restrictions, access, levels and temporal validity for the this parent milestone | Network validation reports coverage and critical topology defects. |
| CMR-0913 | **Model legal constraints.** Map applicable tolls, vehicle restrictions, access windows and legal effective dates for the this parent milestone | Each rule has jurisdiction, source, effective interval and test cases. |
| CMR-0914 | **Prepare reference routes.** Create representative expected routes and edge cases for the this parent milestone | Reference cases include expected feasibility and documented reasoning. |
| CMR-0915 | **Prototype route calculation.** Run non-operational routing simulations for the this parent milestone on validated network subsets. | Simulation output is reproducible and includes route explanations. |
| CMR-0916 | **Implement approved routing.** Only after the relevant implementation gate, implement the bounded the this parent milestone routing capability. | The approved scope passes functional route feasibility tests. |
| CMR-0917 | **Test recovery and rerouting.** Test missed turns, closures, diversions, GPS loss, stale feeds and route oscillation for the this parent milestone | Each scenario has an expected recovery result and recorded test outcome. |
| CMR-0918 | **Test driver interaction.** Evaluate manoeuvre clarity, lane context, audio priority, parked mode and distraction limits for the this parent milestone | Usability and distraction reviews record findings and blocking defects. |
| CMR-0919 | **Run safety and legal review.** Review foreseeable misuse, false guidance, data uncertainty and applicable legal obligations for the this parent milestone | A documented review identifies residual risks and required mitigations. |
| CMR-0920 | **Gate operational exposure.** Assess monitoring, incident response, rollback, coverage limits and user-facing status for the this parent milestone | No live or public exposure proceeds without explicit recorded approval. |

## Parent 31-02

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0921 | **Define coverage units.** Choose the geographic and subject units used to measure the this parent milestone | A coverage schema defines units and inclusion rules. |
| CMR-0922 | **Build geographic inventory.** List the relevant mainland, island, regional, municipal and local coverage units for the this parent milestone | The inventory includes identifiers and boundary/source references. |
| CMR-0923 | **Map source availability.** Record which authoritative sources cover each unit and domain in the this parent milestone | Coverage matrix distinguishes available, partial, missing and restricted data. |
| CMR-0924 | **Measure completeness.** Calculate required-field and feature coverage for the this parent milestone using a documented denominator. | Coverage metrics can be reproduced from the dataset snapshot. |
| CMR-0925 | **Measure freshness.** Compare source update dates and CMR ingestion dates for the this parent milestone | Freshness results include thresholds and stale-data counts. |
| CMR-0926 | **Identify geographic bias.** Compare urban, rural, remote, coastal, mountain and island representation in the this parent milestone | A gap report identifies underrepresented geographies and causes. |
| CMR-0927 | **Prioritise gaps.** Rank missing coverage by user impact, source quality, cost and maintenance effort for the this parent milestone | A prioritised backlog includes rationale and dependencies. |
| CMR-0928 | **Validate sample areas.** Manually inspect representative areas and records within the this parent milestone | Inspection records include sample selection, findings and corrections. |
| CMR-0929 | **Publish coverage statement.** Prepare precise supported-area and excluded-area wording for the this parent milestone | The statement does not imply national completeness without evidence. |
| CMR-0930 | **Review expansion gate.** Assess whether the next coverage increment has adequate sources, quality and maintenance capacity. | A recorded decision approves, defers or rejects the proposed expansion. |

## Parent 31-03

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0931 | **Define interface boundary.** Specify data ownership, API contracts, identifiers and failure behaviour for the this parent milestone | An interface contract identifies producer, consumer and version. |
| CMR-0932 | **Inventory dependencies.** List external providers, internal products, platform services and permissions required by the this parent milestone | A dependency register records availability, terms and fallback. |
| CMR-0933 | **Verify source and platform terms.** Review licences, API terms, platform eligibility and data protection implications for the this parent milestone | Each dependency has an approved, rejected or unresolved status. |
| CMR-0934 | **Define data exchange.** Specify payloads, units, timestamps, provenance, freshness and error states for the this parent milestone | Example payloads validate against the documented contract. |
| CMR-0935 | **Prototype isolated exchange.** Use synthetic or approved sample data to test the this parent milestone without production side effects. | A repeatable prototype demonstrates the exchange and failure states. |
| CMR-0936 | **Implement only approved connection.** Build the connection for the this parent milestone only after separate integration and data-access approval. | The implementation uses documented interfaces and least-privilege access. |
| CMR-0937 | **Test failure and revocation.** Test timeouts, rate limits, stale responses, revoked consent and provider outages for the this parent milestone | The consumer degrades safely and stops access when permission is revoked. |
| CMR-0938 | **Audit privacy and security.** Review minimisation, retention, encryption, logging and access boundaries for the this parent milestone | The review records controls and any unresolved high-risk issue. |
| CMR-0939 | **Validate end-to-end behaviour.** Test the complete producer-to-consumer path for the this parent milestone with traceable sample records. | End-to-end tests confirm identity, timestamps, provenance and expected errors. |
| CMR-0940 | **Approve operational use.** Assess provider stability, support, incident ownership and rollback before the this parent milestone is used operationally. | A dated approval explicitly defines the allowed production scope. |

## Parent 31-04

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0941 | **Define release boundary.** Specify the exact features, regions, platforms, user groups and exclusions for the this parent milestone | A release-scope statement is versioned and reviewable. |
| CMR-0942 | **Set acceptance criteria.** Define measurable functional, quality, privacy, security and operational criteria for the this parent milestone | Every criterion has a test or evidence source and pass threshold. |
| CMR-0943 | **Prepare test data.** Prepare synthetic or explicitly authorised data for the this parent milestone, avoiding unapproved personal or medical data. | Test-data provenance and permitted use are recorded. |
| CMR-0944 | **Complete functional checks.** Run the agreed functional test suite for the this parent milestone | Results identify software version, environment, passed tests and failures. |
| CMR-0945 | **Complete non-functional checks.** Run performance, accessibility, security, reliability and recovery checks relevant to the this parent milestone | Reports include thresholds, measured results and unresolved exceptions. |
| CMR-0946 | **Review user-facing limitations.** Write the known limitations, coverage gaps, freshness and unsupported scenarios for the this parent milestone | Limitations are visible, specific and consistent with actual test evidence. |
| CMR-0947 | **Prepare operations.** Check monitoring, backups, restore, support ownership, incident handling and rollback for the this parent milestone | An operational readiness checklist is complete with named owners. |
| CMR-0948 | **Conduct release review.** Present test results, risk status and unresolved defects for the this parent milestone | A recorded release review gives a go, defer or reject recommendation. |
| CMR-0949 | **Obtain explicit approval.** Request owner approval for the specific the this parent milestone release and its exact scope. | Approval is explicit, dated and tied to the reviewed build and scope. |
| CMR-0950 | **Publish and monitor.** If approved, publish the this parent milestone, monitor agreed indicators and retain a rollback path. | Release record includes version, notes, coverage, monitoring and rollback status. |

## Parent 31-05

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0951 | **Define supported journeys.** Specify road classes, modes, vehicle profiles, geography and route types for the this parent milestone | A test-case catalogue defines supported and explicitly unsupported journeys. |
| CMR-0952 | **Verify network prerequisites.** Check routable connectivity, direction, turn restrictions, access, levels and temporal validity for the this parent milestone | Network validation reports coverage and critical topology defects. |
| CMR-0953 | **Model legal constraints.** Map applicable tolls, vehicle restrictions, access windows and legal effective dates for the this parent milestone | Each rule has jurisdiction, source, effective interval and test cases. |
| CMR-0954 | **Prepare reference routes.** Create representative expected routes and edge cases for the this parent milestone | Reference cases include expected feasibility and documented reasoning. |
| CMR-0955 | **Prototype route calculation.** Run non-operational routing simulations for the this parent milestone on validated network subsets. | Simulation output is reproducible and includes route explanations. |
| CMR-0956 | **Implement approved routing.** Only after the relevant implementation gate, implement the bounded the this parent milestone routing capability. | The approved scope passes functional route feasibility tests. |
| CMR-0957 | **Test recovery and rerouting.** Test missed turns, closures, diversions, GPS loss, stale feeds and route oscillation for the this parent milestone | Each scenario has an expected recovery result and recorded test outcome. |
| CMR-0958 | **Test driver interaction.** Evaluate manoeuvre clarity, lane context, audio priority, parked mode and distraction limits for the this parent milestone | Usability and distraction reviews record findings and blocking defects. |
| CMR-0959 | **Run safety and legal review.** Review foreseeable misuse, false guidance, data uncertainty and applicable legal obligations for the this parent milestone | A documented review identifies residual risks and required mitigations. |
| CMR-0960 | **Gate operational exposure.** Assess monitoring, incident response, rollback, coverage limits and user-facing status for the this parent milestone | No live or public exposure proceeds without explicit recorded approval. |
