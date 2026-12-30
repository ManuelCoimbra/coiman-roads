# CMR Detailed Milestones 31-06

This file contains 40 detailed tasks across 4 parent milestones. It is part of the [detailed milestone register](../../DETAILED_MILESTONE_REGISTER.md). The period index owns each parent title, target window and workstream. Common dependencies and approval gates are defined once in the register. Read only the required parent section.

## Parent 31-06

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0961 | **Define interface boundary.** Specify data ownership, API contracts, identifiers and failure behaviour for the this parent milestone | An interface contract identifies producer, consumer and version. |
| CMR-0962 | **Inventory dependencies.** List external providers, internal products, platform services and permissions required by the this parent milestone | A dependency register records availability, terms and fallback. |
| CMR-0963 | **Verify source and platform terms.** Review licences, API terms, platform eligibility and data protection implications for the this parent milestone | Each dependency has an approved, rejected or unresolved status. |
| CMR-0964 | **Define data exchange.** Specify payloads, units, timestamps, provenance, freshness and error states for the this parent milestone | Example payloads validate against the documented contract. |
| CMR-0965 | **Prototype isolated exchange.** Use synthetic or approved sample data to test the this parent milestone without production side effects. | A repeatable prototype demonstrates the exchange and failure states. |
| CMR-0966 | **Implement only approved connection.** Build the connection for the this parent milestone only after separate integration and data-access approval. | The implementation uses documented interfaces and least-privilege access. |
| CMR-0967 | **Test failure and revocation.** Test timeouts, rate limits, stale responses, revoked consent and provider outages for the this parent milestone | The consumer degrades safely and stops access when permission is revoked. |
| CMR-0968 | **Audit privacy and security.** Review minimisation, retention, encryption, logging and access boundaries for the this parent milestone | The review records controls and any unresolved high-risk issue. |
| CMR-0969 | **Validate end-to-end behaviour.** Test the complete producer-to-consumer path for the this parent milestone with traceable sample records. | End-to-end tests confirm identity, timestamps, provenance and expected errors. |
| CMR-0970 | **Approve operational use.** Assess provider stability, support, incident ownership and rollback before the this parent milestone is used operationally. | A dated approval explicitly defines the allowed production scope. |

## Parent 31-07

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0971 | **Select candidate jurisdiction.** Define the country or jurisdiction under consideration within the this parent milestone and the reason for selecting it. | A selection note records the decision and alternatives. |
| CMR-0972 | **Map authorities and laws.** Identify national and regional authorities, road rules and transport regulation relevant to the this parent milestone | A jurisdiction matrix links each rule to primary legal sources. |
| CMR-0973 | **Inventory data publishers.** Identify authoritative geographic, transport and territorial data publishers for the this parent milestone | A source register records formats, coverage, update cadence and access. |
| CMR-0974 | **Assess licences and language.** Review data reuse rights, attribution, language requirements and terminology for the this parent milestone | A rights and localisation assessment records blockers. |
| CMR-0975 | **Compare canonical model fit.** Identify which existing CMR entities and rules transfer to the this parent milestone and which require extensions. | A compatibility report separates shared and jurisdiction-specific fields. |
| CMR-0976 | **Map cross-border cases.** Document border transitions, differing rules, identifiers and continuity issues for the this parent milestone | Test cases cover relevant cross-border journeys and data hand-offs. |
| CMR-0977 | **Estimate operational burden.** Estimate acquisition, translation, validation, maintenance and support costs for the this parent milestone | A capacity and cost note includes recurring maintenance. |
| CMR-0978 | **Identify local review needs.** List local legal, mapping, transport and language expertise required for the this parent milestone | A review plan names required competencies and unresolved questions. |
| CMR-0979 | **Prepare a bounded proposal.** Define a limited research or pilot scope for the this parent milestone, without authorising implementation. | The proposal includes geography, data, exclusions and success measures. |
| CMR-0980 | **Make expansion decision.** Present evidence for whether CMR should proceed with the this parent milestone | A recorded decision approves research only, authorises a defined next step, or rejects expansion. |

## Parent 31-08

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0981 | **Select candidate jurisdiction.** Define the country or jurisdiction under consideration within the this parent milestone and the reason for selecting it. | A selection note records the decision and alternatives. |
| CMR-0982 | **Map authorities and laws.** Identify national and regional authorities, road rules and transport regulation relevant to the this parent milestone | A jurisdiction matrix links each rule to primary legal sources. |
| CMR-0983 | **Inventory data publishers.** Identify authoritative geographic, transport and territorial data publishers for the this parent milestone | A source register records formats, coverage, update cadence and access. |
| CMR-0984 | **Assess licences and language.** Review data reuse rights, attribution, language requirements and terminology for the this parent milestone | A rights and localisation assessment records blockers. |
| CMR-0985 | **Compare canonical model fit.** Identify which existing CMR entities and rules transfer to the this parent milestone and which require extensions. | A compatibility report separates shared and jurisdiction-specific fields. |
| CMR-0986 | **Map cross-border cases.** Document border transitions, differing rules, identifiers and continuity issues for the this parent milestone | Test cases cover relevant cross-border journeys and data hand-offs. |
| CMR-0987 | **Estimate operational burden.** Estimate acquisition, translation, validation, maintenance and support costs for the this parent milestone | A capacity and cost note includes recurring maintenance. |
| CMR-0988 | **Identify local review needs.** List local legal, mapping, transport and language expertise required for the this parent milestone | A review plan names required competencies and unresolved questions. |
| CMR-0989 | **Prepare a bounded proposal.** Define a limited research or pilot scope for the this parent milestone, without authorising implementation. | The proposal includes geography, data, exclusions and success measures. |
| CMR-0990 | **Make expansion decision.** Present evidence for whether CMR should proceed with the this parent milestone | A recorded decision approves research only, authorises a defined next step, or rejects expansion. |

## Parent 31-09

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0991 | **Select candidate jurisdiction.** Identify the countries or jurisdictions that could follow Portugal, then define selection criteria. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A shortlist records candidate countries, rationale and exclusion criteria. |
| CMR-0992 | **Map competent authorities.** Identify national and regional road, transport, mapping and data authorities for the proposed jurisdiction. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | An authority register links each responsibility to an official publisher. |
| CMR-0993 | **Inventory applicable laws.** Identify road rules, vehicle restrictions, signage regulations, transport law and data-protection obligations. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A legal register cites primary sources and records effective dates. |
| CMR-0994 | **Inventory geographic datasets.** Identify official road, boundary, address, building, place and terrain datasets. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A source matrix records coverage, format, accuracy, update frequency and access. |
| CMR-0995 | **Assess reuse licences.** Review attribution, redistribution, derivative-work, database and commercial-use conditions. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | Every candidate dataset has a documented rights decision. |
| CMR-0996 | **Assess language requirements.** Define user-facing languages, local terminology, editorial review and translation needs. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A localisation plan identifies reviewers and terminology sources. |
| CMR-0997 | **Compare data model compatibility.** Compare the country's road classes, administrative units, addresses and transport entities with CMR's canonical model. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A compatibility report identifies reusable structures and required extensions. |
| CMR-0998 | **Model cross-border continuity.** Define cross-border roads, border controls, rule changes, route continuity and data hand-offs. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A test catalogue covers representative border transitions. |
| CMR-0999 | **Estimate maintenance capacity.** Estimate initial research, ingestion, validation, legal review, localisation and ongoing update effort. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A capacity estimate includes recurring maintenance and operational costs. |
| CMR-1000 | **Make an expansion decision.** Present the evidence and recommend research only, a bounded next step or no expansion. Scope: the parent milestone “Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed.” | A dated decision records scope, rationale, prerequisites and approval status. |
