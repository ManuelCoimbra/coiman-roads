# Routing and Journey Engine Specification

**Status: Approved concept-stage requirements.** This document defines intended behaviour, not an implementation choice or production authorisation.

## 1. Purpose and boundaries

The Routing and Journey Engine computes feasible journeys across CMR's supported transport modes. It is shared by CMR Navigation, Journey Intelligence, Student Mode, Journey Simulator, Airport and Port Companion, Accessibility Journey Assurance and other approved consumers. It must use the canonical entities and mode-specific network models defined by CMR Data Foundation and Map Specification. It must not create a competing map database.

Routing is advisory. It must not claim to guarantee safety, accessibility, service operation or arrival time.

## 2. Separate network models

Maintain mode-specific graph and service representations. Road vehicles, walking, running, cycling, micromobility, rail, scheduled public transport, ferries and passenger flights have different connectivity, legal access, direction, capacity and time rules. A geometric intersection does not establish a valid transfer or network connection.

Represent directed edges, nodes, turn restrictions, access permissions, barriers, levels, transfer pathways, operating calendars, vehicle restrictions and effective periods. Preserve source, licence, geometry accuracy, verification state and temporal validity.

Flight and ferry legs are scheduled services, not road edges. Walking connections at airports, ports and stations require mapped and permitted passenger paths.

## 3. Feasibility before optimisation

Reject infeasible paths before scoring them. Evaluate access restrictions, closures, vehicle dimensions and weights, emissions zones, permits, service calendars, opening hours, mode compatibility, transfer validity and time-dependent rules. Unknown eligibility must remain unknown and must not be interpreted as permission.

Keep confirmed restrictions distinct from inferred or user-reported restrictions. A low-confidence restriction may produce a qualified warning or route alternative, but must not silently become a legal fact.

## 4. Journey objectives

Support configurable optimisation for:
- Earliest arrival and shortest duration.
- Lowest total monetary cost.
- Fewest transfers and simplest journey.
- Highest timetable and connection reliability.
- Accessibility preferences and reduced walking.
- Avoidance of selected roads, tolls, ferries, motorways, unpaved roads or transport modes.
- Scenic or discovery preferences where suitable data exists.

Do not combine unlike objectives into an unexplained score. Show the criteria and meaningful trade-offs. Let users choose the primary objective and optional constraints.

## 5. Time-dependent and multimodal routing

Support departure-time and arrival-time planning, service calendars, exceptions, time zones, overnight services, seasonal operations, daylight-saving transitions and date-specific restrictions. Model minimum interchange times, station pathways, boarding cut-offs, terminal access, platform or bay assignments and transfer buffers.

A connection is feasible only when the passenger can reasonably complete the mapped transfer and the relevant service rules permit boarding. Distinguish published schedule, real-time prediction, observed operation and modelled transfer time. Recalculate when a connection is missed or changed.

## 6. Costs, energy and vehicle constraints

Use the shared Journey Costs and Vehicle Profile models. Calculate costs across the complete journey, including tolls, fares, fuel, charging, parking, reservations and known supplements. Record assumptions and effective dates. Do not double-count a fare or credential.

For electric vehicles, model usable energy, consumption uncertainty, charging curves where reliable, charger compatibility, access, availability freshness and reserve policy. Do not treat a listed charger as available or compatible without evidence.

## 7. Traffic, disruptions and rerouting

Consume only disruption records that meet source, freshness and confidence rules. Identify affected graph edges, services, trips and transfers. Recalculate alternatives while respecting mandatory stops, user constraints and legal restrictions. Explain why a route changed and show material time or cost differences.

Avoid oscillating reroutes. Use configurable materiality thresholds, route stability and user confirmation for changes that materially alter a journey. Never route through a confirmed closure or into a known hazard.

## 8. Route outputs and explanations

A route result should include ordered legs, geometry, distance, duration range, expected arrival, transfers, costs, restrictions, warnings, source freshness and confidence. Preserve per-leg provenance and distinguish calculated values from provider estimates.

Explain important decisions in plain language, including rejected alternatives where useful. Do not expose sensitive internal scoring or imply certainty unsupported by inputs.

## 9. Quality and validation

Test route feasibility, legal restrictions, topology, turn restrictions, time-dependent access, transfer paths, timetable exceptions, DST, closures, stale data, missing feeds, disconnected islands and cross-border journeys. Maintain curated reference journeys with expected constraints and owner-reviewed results.

Measure route validity, arrival-time error, cost error, missed-connection rate, reroute stability and mode-specific coverage. Publish scope and methodology with every metric.

## 10. Degraded operation and safety

When a required source is missing or stale, downgrade the claim and show the limitation. If the engine cannot establish a valid route, say so. Never fabricate a path to complete a request. Provide clear hand-off and stop guidance when navigation data becomes unreliable.

## 11. Dependencies and approval

Depends on CMR Data Foundation, Map Specification, Places and Public Transport, Live Disruption, Journey Costs, Accessibility and Offline specifications. Prototype work requires a separately approved bounded scope, data rights review, test evidence and project-owner approval.

## 12. Reference standards and research

Evaluate OGC API - Routes for interoperable route requests and exchange, GTFS Schedule and GTFS Realtime for public transport inputs, and relevant national and operator specifications. Standards do not replace source-specific validation:
- https://ogcapi.ogc.org/routes/overview.html
- https://gtfs.org/documentation/overview/
- https://gtfs.org/documentation/realtime/reference/
## 13. Legally versioned toll eligibility and route costing

The route engine must evaluate toll rules before route scoring and cost comparison. The canonical Portuguese legal source register is [section 23 of the Portugal Territorial Data Inventory](data/portugal/legal-tolls-and-audio.md#23-portuguese-toll-exemptions-reductions-and-temporary-suspensions). Journey Costs owns the calculation and presentation model. This specification owns route feasibility and application. Neither consumer should maintain a separate copy of statutory rule text, eligibility boundaries or tariff schedules.

For every candidate route, intersect its ordered road segments with the applicable rule geometry and evaluate the journey's travel date and time, direction, vehicle class, person or organisation eligibility, credential and enrolment state, required evidence, effective period and any conditional termination event.

Keep rule families distinct, including general toll abolition, territorial residence or registered-office exemptions, professional transport reductions, temporary vehicle-category suspensions, vehicle-class discounts and payment-product or crossing-frequency discounts. Apply only rules that match the affected segment and journey context. Follow the legally prescribed calculation order. Do not stack benefits unless the authoritative rule explicitly permits it.

Calculate the standard toll and each applicable benefit separately. Preserve the final estimated charge, rule identifiers and versions, source, effective date and verification status. Unknown eligibility must not be treated as permission or as a zero-cost journey. If eligibility or evidence is unverified, retain the standard-cost scenario and label the possible benefit as unconfirmed.

Preserve historical rule versions so saved journey estimates can be reproduced for their original travel dates. Future-effective or conditional rules remain inactive until the canonical source register confirms their legal status and effective date.