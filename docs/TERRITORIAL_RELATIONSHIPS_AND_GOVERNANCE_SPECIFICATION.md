# Territorial Relationships and Governance Specification

**Status: Concept-stage requirements.** This specification defines the cross-sector territorial context model and research boundaries. It does not authorise data acquisition, external contact, implementation or release.

This file owns cross-sector entity relationships, cross-product responsibilities, quality and privacy controls, and ownership boundaries with other CMR documents.

## 14. Cross-sector relationships

Use the shared CMR Data Foundation to connect territorial entities without forcing unrelated systems into a single graph.

Examples:
- A school links to its building, public entrance, published catchment, crossings, walking routes, bus stops and service timetable.
- A hospital links to public entrances, appropriate public emergency access information, accessible paths, public transport, parking and nearby support services.
- A rural settlement links to its population reference, roads, bus services, healthcare access, mobile coverage and published utility-service context.
- An industrial estate links to freight routes, public transport for workers, loading access, environmental constraints and planning status.
- An island community links to ferry and air services, port and airport access, essential services, weather exposure and alternative connections.
- A public event links to its venue, public transport, temporary closures, accessible entrances and parking.

Relationships must state type, direction, effective dates, source and confidence. Proximity does not prove service, access, ownership, dependency or legal connection.

## 15. Cross-product responsibilities

- CMR Wiki owns every explanatory article about places, services, geography, environment, infrastructure, history and public planning records, also about the past.
- CMR Maps owns appropriate geographic layers, public entrances, destinations, paths, boundaries and public-facing infrastructure.
- CMR Navigation owns journeys to places and services, with opening hours, access rules, disruptions and mode availability where verified.
- CMR What If? owns proposed, cancelled, modified and hypothetical changes, kept separate from current reality. It keeps the one record of an unbuilt project until the work is verified as open.
- CMR Those Old Times owns the dated map, timeline and events for historical geography, land use, services, settlements and infrastructure, and shows the related Wiki articles.
- CMR Data Foundation owns stable identities, typed relationships, provenance, licences, temporal states and quality controls.
- Mobility Observatory and advanced systems own aggregate access, resilience, dependency, environmental and policy analysis.

Do not create a separate map database, independent address system, duplicate routing engine or parallel incident lifecycle for each domain.

## 17. Quality, privacy and safety

Every dataset must record publisher, authoritative role, source URL or identifier, licence, attribution, permitted reuse, geographic and temporal coverage, publication and retrieval times, effective dates, resolution, methodology, transformations, completeness, known gaps, verification state, confidence and responsible review.

Do not infer missing services, opening hours, utility coverage, legal permissions, accessibility or operational status. Keep unknown separate from unavailable and closed. Apply data minimisation, GDPR principles, security review and appropriate aggregation. Do not expose critical-infrastructure vulnerabilities, protected personal information, private property details or sensitive emergency operations.

## 20. Relationship to other CMR documents

This document owns the cross-sector territorial-context model and institutional-cooperation policy. Dataset-by-dataset findings and correspondence operations are owned by the Portugal Territorial Data Inventory. The research index links to those records and must not duplicate them. Domain-specific requirements remain in:
- PORTUGAL_TERRITORIAL_DATA_INVENTORY for Portuguese dataset findings, source-readiness assessments, unresolved permissions and provider correspondence workflow.
- RESEARCH_AND_DATA_SOURCES for concise research navigation and source categories.
- PORTUGAL_COVERAGE_PLAN for geographic coverage goals and completeness criteria.
- PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION for settlements, places and public transport.
- MAP_SPECIFICATION for map geometry and visual representation.
- CMR_DATA_FOUNDATION_SPECIFICATION for identities, relationships and temporal data.
- ADVANCED_MOBILITY_SYSTEMS_SPECIFICATION for digital twin, resilience, observatory and dependency analysis.
- ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION for passenger, specialist, planning and operational capabilities.
- LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION for current incidents and disruptions.
- WHAT_IF_SPECIFICATION for hypothetical and proposed states.
- THOSE_OLD_TIMES_SPECIFICATION for historical states.
- DATA_STANDARDS for evidence, quality, legal reuse and privacy rules.
