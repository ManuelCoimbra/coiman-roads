# Provisional Roadmap

**Planning document only. No dates or delivery commitments are implied. Major phase transitions require project-owner approval.**

## Development strategy

CMR Wiki, the data foundation and CMR Maps can be developed independently of Flags Revamp. CMR Maps will use an independent MapLibre-based architecture, the CMR Data Foundation and its own validated geographic data pipeline. It will not port the FR renderer or wait for FR map completion.

FR remains a separate project. CMR may selectively reuse suitable original geographic datasets, administrative boundaries, identifiers and research after provenance, licence, accuracy and suitability checks. FR's simplified or presentation-adjusted geometry is not authoritative navigation data.

## Phase 0 — Governance and shared data foundation

- Confirm the five-product portfolio, initial Portugal scope and project status.
- Review the CMR Data Foundation specification.
- Define canonical entity identifiers, relationships, temporal states, evidence and geometry requirements for transport, places, public services, land use, environment, hazards and other approved territorial domains.
- Establish source, licence, privacy, security and data-quality policies.
- Define the cross-sector coverage matrix and safe public-data boundaries in the Territorial Context and Essential Services specification.
- Establish the recommended technology baseline in `docs/TECHNOLOGY_STACK_AND_FRAMEWORKS.md`.
- Validate the selected direction through bounded proofs of concept before production adoption.
- Define approval gates, review responsibilities and contribution workflows.

## Phase 0.5 — Product foundations and release quality

Before expanding implementation scope, complete the cross-product specifications for routing, search, UX, data ingestion, offline operation, accessibility, security, testing, operations and platform architecture. Complete the supporting specifications for Wiki governance, accounts, notifications, localisation, performance, support, MVP acceptance, documentation dependencies, coverage metrics and operational sustainability.

This phase is a documentation, research and decision-readiness phase. It does not authorise implementation. CMR Wiki, data research and independent CMR Maps architecture planning can proceed without waiting for FR. CMR Maps implementation still requires a separate owner-approved milestone, source and licence review, data strategy and acceptance plan. CMR Navigation remains dependent on validated map topology and operational data.

Exit criteria:
- The new specifications have been checked against existing canonical documents.
- Shared requirements have one clear document owner.
- Critical user journeys and release acceptance criteria are measurable.
- Security, privacy, accessibility, offline and operational risks are understood.
- Portugal coverage and cost methodologies are documented.
- The project owner approves any subsequent implementation scope separately.

## Phase 1 — CMR Wiki foundation

- Design Wiki information architecture, article types, navigation and search.
- Define municipality, parish, settlement, building, address, public service, land-use area, natural feature, hazard, road, junction, bridge, tunnel, station, stop, operator, route and infrastructure article templates.
- Link articles to canonical entity identifiers, source evidence and dated facts.
- Build a small, reviewed Portugal pilot using text, tables and basic locator maps where useful.
- Ensure all Wiki content remains usable without CMR Maps.

## Phase 2 — Portugal encyclopaedia coverage

- Cover mainland Portugal, all nine Azores islands and Madeira, including Porto Santo.
- Document all municipalities and parishes, plus cities, towns, villages and settlements.
- Add boundary information, population and area statistics with dates and sources.
- Add public-facing buildings, addresses, healthcare, education, civic services, utilities at safe public levels, environmental context, hazards, land use, employment, industry, agriculture, tourism, culture and public spaces where reliable reusable sources exist.
- Expand road, railway, station, stop, public transport, aviation, maritime, logistics and intermodal infrastructure records.
- Audit coverage by domain and by urban, rural, remote, coastal, mountain and island geography.
- Document closed, abandoned and superseded infrastructure.
- Track missing, disputed, incomplete and outdated information.
- Do not claim full coverage solely because an area has an article.

## Phase 3 — Public transport and mobility data research

- Build an operator-by-operator source and capability matrix.
- Verify official schedules, GTFS, GTFS Realtime, NeTEx, SIRI and APIs where available.
- Research CP, Fertagus, Carris Metropolitana, metro, bus, ferry and island operator information.
- Define timetable, prediction, observation, freshness, fallback, delay and punctuality rules.
- Research fares, passes, tickets, accessibility, booking rules and operator data licences.
- Research cross-sector datasets that affect passenger access, including weather, hazards, public service opening information, public event impacts and relevant utility service notices.
- Obtain permission where licences, live feeds or detailed datasets require it. Obtain approval before automated extraction or production integration.

## Phase 4 — Historical and proposed infrastructure

- Define CMR What If? and CMR Those Old Times article, timeline and data structures.
- Research cancelled, delayed, modified and unbuilt infrastructure.
- Label documented, reconstructed and hypothetical material.
- Research dated historical road and transport networks and their sources.
- Keep historical and hypothetical infrastructure outside operational routing.
- Prepare map-independent articles and timelines; map visualisation can be integrated later.

## Phase 5 — Independent CMR Maps foundation

- Approve a bounded CMR Maps implementation milestone separately from this roadmap.
- Establish MapLibre-based web and native rendering proofs of concept.
- Establish PostgreSQL/PostGIS schema, spatial indexing, coordinate-reference and temporal-data foundations.
- Define the original-source geographic data pipeline, licence register and geometry validation workflow.
- Evaluate vector-tile generation and delivery, offline packaging and map update mechanisms.
- Validate road, pedestrian and cycling topology independently of rendering.
- Reuse suitable FR source datasets or research only after provenance, licence, accuracy and suitability checks. Do not port the FR renderer.

## Phase 6 — CMR Maps coverage and integration

- Build and validate Portuguese administrative geography and transport networks from suitable original sources.
- Expand roads, junctions, pedestrian and cycling networks, rail, public transport, facilities and territorial layers.
- Integrate the shared map component into CMR Wiki and other approved products.
- Validate rendering, editing, geometry accuracy, network topology, accessibility, offline operation and performance across supported platforms.
- Preserve operational, historical, proposed and hypothetical layers as distinct data states.

## Phase 7 — Detailed Portugal mapping and data validation

- Expand roads, carriageways, junctions, ramps, bridges, tunnels, lanes and restrictions.
- Add signs, road markings, crossings, signals, railway features and street-level infrastructure.
- Add station interiors, platforms, pedestrian connections, parking and roadside services.
- Validate road and pedestrian connectivity, levels, direction and mode restrictions.
- Establish change detection, field survey and review workflows.
- Define minimum quality thresholds for each map use case.

## Phase 8 — CMR Navigation research and controlled development

- Evaluate routing engines and define mode-specific network requirements.
- Establish mode-specific data-quality thresholds for routable roads, rail and public transport connections, accessible paths, ferry services and scheduled passenger flights. Keep physical network connectivity separate from timetable-based service connectivity.
- Research live traffic, public transport, disruption, parking, toll, fuel and charging sources.
- Build routing and journey simulation pilots only where network coverage is adequate.
- Integrate live data only after source, licence, privacy, security and operational reviews.
- Validate multimodal transfers, vehicle restrictions, costs and route alternatives.
- Keep uncertain or missing data visible.

## Phase 9 — Advanced mobility systems and analytical capabilities

- Research the Mobility Digital Twin, Network Change Intelligence, Climate and Network Resilience Atlas and Road Safety Observatory.
- Assess Field Survey and Evidence Studio, Infrastructure Carbon and Circularity Ledger and Federated Mobility Data Exchange.
- Evaluate the Mobility Policy Simulator and Mobility Dependency Analysis as extensions of Journey Simulator and Mobility Observatory.
- Research Community Planning and Public Consultation as an extension of existing community contributions and What If? feedback.
- Research Public Works Coordination, Infrastructure Project Observatory and Community Planning using authorised public records and consultation sources.
- Assess Road Design Review and Infrastructure Design Archive with qualified engineering and archival input.
- Establish Legal Road Rules Intelligence with versioned official sources and jurisdiction-specific legal review.
- Develop the Mobility Data Quality Observatory as a governance capability of CMR Data Foundation.
- Research Emergency and Evacuation Planner with competent civil-protection authorities before any operational use.
- Extend analysis to land use, essential services, public utilities at safe levels, environmental exposure, hazards, housing, employment, tourism and regional service gaps.
- Evaluate dependencies across transport, energy, water, communications and essential public services without exposing sensitive network details.
- Start with small, measurable pilots and publish assumptions, uncertainty and data limitations.
- Reuse the shared data foundation and existing product capabilities.
- Obtain separate approval for partner integrations, operational dashboards and sensitive datasets.

## Phase 10 — Spain expansion

- Start after the first Portugal update and review.
- Research Spanish administrative divisions, settlements, road classifications, signage, transport operators, laws and licences.
- Establish official data sources and language policies.
- Preserve cross-border continuity without assuming Portuguese rules apply in Spain.

## Phase 11 — Further international expansion

- Evaluate additional countries individually.
- Add country-specific road classifications, authorities, signage, regulations and transport systems.
- Preserve common data structures while supporting national differences.
- Research local passes, tickets, fares, booking and passenger-rights rules.
- Keep all external integrations, payments, reservations and personal-data features behind explicit approval and appropriate agreements.

## Dependencies and non-negotiable sequencing

- CMR Data Foundation precedes production data modelling across products.
- CMR Wiki does not depend on CMR Maps and may progress independently.
- CMR Maps is an independent implementation and does not depend on FR map completion. Reuse of FR source data is conditional on provenance, licence, accuracy and suitability checks.
- Detailed routing depends on validated CMR network topology and mode-specific quality thresholds.
- Navigation launch depends on reliable map coverage, routing, operational data and safety review.
- Historical and hypothetical infrastructure must remain separate from operational routing at every stage.

## Aviation data research and integration

Aviation coverage is a cross-cutting research stream within the existing products. Research Portuguese aerodrome and heliport inventories, official aeronautical information, airport operators, passenger flight data, regional and island air links, airport ground access and source licences. This research does not create a dependency on Flags Revamp or authorise CMR Maps implementation. Do not begin flight-feed integrations, licensed indoor mapping or operational aviation functions without separate approval and safety review. See section 38 of the Additional Mobility Services specification.

## Whole-network and territorial context coverage

Alongside transport inventories, research public-facing places and the territorial systems that affect access: land use, public buildings, healthcare, education, civic services, utility service context, environment, hazards, economic activity, tourism, housing and public planning. Create a coverage matrix by geography and domain, with explicit source rights, update frequency, completeness and confidence. Prioritise datasets that materially improve Wiki quality, journey planning, essential-service access and resilience. Keep sensitive infrastructure out of public detail. See `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Whole-network, territorial and intermodal coverage

CMR coverage is not limited to road geometry or transport modes. Research and documentation should account for roads, railways, public transport, aviation, ports, ferries, walking, cycling, micromobility, parking and logistics, together with the territorial context: land use, buildings, essential services, utilities at safe public levels, environment, hazards, population, housing, employment, industry, agriculture, tourism, public spaces and planning. Each mode has separate authority, operating rules, geometry, access controls, data quality and implementation gates.

For Portugal, establish linked coverage inventories for transport facilities, services, interchanges, public destinations and relevant territorial datasets across mainland Portugal, the Azores, Madeira and Porto Santo. Use the cross-sector coverage matrix in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Prioritise door-to-door connectivity and essential services, including healthcare, education, employment, tourism, freight and emergency response. Research, documentation and CMR Maps architecture work can proceed independently of FR. CMR Maps implementation remains subject to its own project-owner approval and source, licence and quality gates.

## Environmental and specialist mobility research integration

Integrate the ten recently reviewed research areas into their existing owners rather than creating new standalone systems: air quality, transport noise, pedestrian thermal comfort and shade, drainage and flooding, roadside vegetation, school streets, cycling-network quality, shared micromobility, urban freight consolidation and ferry reliability.

This work belongs within the existing environmental, infrastructure, navigation, public-transport reliability, freight and territorial-context phases. Research and documentation may proceed independently of Flags Revamp. CMR Maps implementation remains subject to its own project-owner approval, source and licence checks, data-foundation requirements and acceptance gates. Consult section 22 of the Portugal Territorial Data Inventory for the source register. Do not treat research inclusion as approval for automated collection, paid feeds, partner integration or production deployment.
