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

The route engine must evaluate toll rules before route scoring and cost comparison. It must consume the canonical benefit, vehicle, credential and tariff records from Journey Costs and Additional Mobility Services.

For Portugal, support at least:
- General toll-free motorway sections, including the A25 across its entire length from 1 January 2026 and the legally designated sections of A4, A13/A13-1, A22, A23, A24 and A28.
- The Alentejo exemption for qualifying residents and companies headquartered in the relevant NUTS III areas, on the statutory A2 and A6 sections.
- Temporary toll suspensions for heavy vehicles in classes 3 and 4 on A19 São Jorge–Leiria Sul and A8 Leiria Sul–Pousos, while the statutory conditions remain in force.
- The A41/CREP toll exemption from 15 September 2026 for heavy vehicles with at least three axles and a first-axle height of at least 1.1 metres, on the legally designated A41 sections.
- The Via Verde class 5 motorcycle discount, with its automatic-lane and concession exclusions.
- Lusoponte bridge discounts based on payment product, vehicle class, crossing frequency and time band.
- Retain the Ordinance 418/2023 professional transport reduction as historical legal context, but do not calculate it as a current saving on sections made toll-free by subsequent legislation.

The engine must distinguish residence from workplace, company registered office from worksite, vehicle toll class from statutory heavy-vehicle status, and device ownership from confirmed exemption enrolment. Unknown eligibility must not be treated as permission or a zero-cost journey.

For each candidate route, calculate the standard toll and the applicable legal benefit separately. Apply rules only to intersecting road segments and the relevant travel date/time. Show the final estimated toll and the source, effective date and verification status. Where eligibility is unverified, retain the standard-cost route estimate and label the possible benefit as unconfirmed.

Re-evaluate legal rules against their effective dates when planning future journeys. A conditional suspension must carry its statutory termination event and must not remain active after that event without renewed legal confirmation. Keep historical legal versions so saved journey estimates can be reproduced against the rules in force on the original travel date.

See docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md, docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md and docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md.
### Scheduled 2027 territorial rule change

The approved OE2027 amendment 2140C schedules a change to the Alentejo toll-exemption boundaries from 1 January 2027: Moura and Barrancos move from the A2 eligibility area to the A6 eligibility area. Activate the changed boundary only after verifying the final published law and effective date. Use the pre-change rule for journeys before that date and retain both legal versions.
