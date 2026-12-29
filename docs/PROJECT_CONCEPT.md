# Coiman Roads — Project Concept

**Status: Concept stage. This document describes a proposal, not an implemented product.**

## Vision
Coiman Roads (CMR) is a proposed platform for documenting, mapping and navigating road infrastructure. Its long-term objective is to connect an infrastructure encyclopaedia, a detailed map and a navigation system through one shared, authoritative and traceable road database.

Priorities are factual accuracy, source traceability, geographic consistency and clear separation between real and hypothetical infrastructure.

## Product areas

### CMR Wiki
An encyclopaedia for roads and road infrastructure, potentially covering road classifications, junctions, exits, bridges, tunnels, service areas, authorities, concessionaires, history, signage, regulations and references.

### CMR Maps
A detailed geographical representation of road infrastructure. Long-term possibilities include separate carriageways, ramps, lane-level information, junction layouts, bridges, tunnels, elevation, geolocated signs and road markings.

**Implementation gate:** Do not implement or port the detailed map until the project owner explicitly authorises that work and approves the source map and data strategy.

### CMR Navigation
A driver-oriented navigation system that may eventually use verified CMR road data. Potential capabilities include turn-by-turn routing, lane guidance, junction previews, signage guidance, traffic information and parking discovery.

Navigation is a later-stage objective. A detailed map alone is insufficient. Routing, traffic, coverage, data freshness and operational reliability must also be addressed.

### CMR What If?
A dedicated experience for infrastructure that was proposed, cancelled, delayed, modified or never built. Entries may include the original proposal, location, timeline, documented design, status, reconstructions, sources, confidence and unresolved questions.

**Critical separation rule:** What If? infrastructure must be visually and structurally separated from existing infrastructure. It must never enter operational road graphs or active navigation.

## Initial geographical scope
The first planned release focuses on mainland Portugal, all nine islands of the Azores, and Madeira including Porto Santo. The project should support later international expansion without requiring a rebrand or fundamental data-model redesign.

## Shared data model
The product areas should share stable identifiers and relationships. Articles should link to geographical representations; junctions should link to locations and connected road segments; navigation may consume verified segments when they meet defined quality thresholds. What If? proposals may reference real roads, but unbuilt segments must remain outside the operational network.

The database schema and technology stack have not been selected.

## Data quality
Important records should support source, source licence, publication or capture date, last verification date, confidence status, validation history, reviewer status and known limitations.

Initial statuses:
- **Verified** — supported by authoritative data or reliable direct measurement and reviewed.
- **Provisional** — supported by sources but requiring confirmation.
- **Unverified** — incomplete, inferred or inadequately supported.
- **Disputed** — credible sources disagree.
- **Historical** — describes a past state with an appropriate date or period.
- **Hypothetical** — belongs to a proposal or reconstruction, not operational infrastructure.

## Project status
This is a public planning repository. It does not announce that the products are implemented or available. Plans, features, technical choices and release targets may change after research and review.

## Wider CMR ecosystem

Beyond the five product areas, CMR may develop shared capabilities that make the geographical foundation useful to travellers, researchers, developers and public-interest organisations:

- Journey simulation for comparing routes, departure times, modes, vehicles, costs and clearly labelled hypothetical scenarios.
- Infrastructure condition and maintenance records based on authorised inspections, published assessments and traceable observations.
- An optional private travel journal with manual recording and explicit controls for any automatic location-based collection.
- Documented APIs, map embedding components, SDKs and licensed data exports for external developers.
- Research into authorised connected-vehicle and vehicle-to-infrastructure information, without vehicle control or autonomous-driving functionality.
- An aggregated Mobility Observatory for transport connectivity, accessibility and mobility research.

These capabilities complement the shared geographical database, 3D infrastructure mapping, data-quality controls, CMR Journey Intelligence, CMR Maps, CMR Wiki, CMR What If? and CMR Those Old Times. They remain proposals until their individual data, licensing, privacy, security, operational and cost requirements have been reviewed and approved.
## Additional passenger and mobility services

CMR Navigation may grow beyond route planning through an optional transport pass and ticket wallet, authorised travel booking, passenger-rights guidance, rural and island mobility, professional freight routing, mobility hubs, environmental journey comparisons, multi-person journey coordination, parking/charging reservations, cross-border travel intelligence and private journey-companion sharing.

These are capabilities within the existing CMR product portfolio, not new top-level products. They extend existing fare comparison, public transport, shared route planning, parking and disruption intelligence. Detailed boundaries, data requirements and approval gates are defined in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. All remain concept-stage proposals.
## Expanded passenger, specialist and operational mobility capabilities

CMR Navigation may also include airport and port journeys, passenger comfort information, stop/station quality profiles, end-to-end accessibility checks, roadside assistance, specialist private-vehicle routing, advanced EV journey intelligence, kerbside rules, event mobility, emergency support and a verified roadside services directory.

The wider CMR ecosystem may provide a traveller-facing essential-services access explorer, a restricted network-operations workspace for authorised partners, public transport reliability analysis within the Mobility Observatory and infrastructure lifecycle history within Infrastructure Monitor. These are capabilities and views within the existing five-product portfolio, not new top-level products.

All reuse the shared road, place, transport, vehicle, parking and disruption data. Detailed boundaries and approval requirements are defined in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. All remain concept-stage.

## Development sequence and map dependency

CMR Wiki and the shared data foundation may be developed while the detailed Flags Revamp map is being completed. CMR Wiki must remain useful without CMR Maps through sourced articles, structured records, tables and basic locator maps.

CMR Maps will be created by porting the completed FR map only after its scope, data model, geometry, editing, validation, performance, source rights and portability have been reviewed. The port must adapt to CMR's shared data foundation and must not make CMR dependent on FR-specific internal assumptions.

CMR Navigation follows the validated CMR map and network data. This sequence allows the encyclopaedia and data research to progress without rushing or duplicating map engineering. See the roadmap and CMR Data Foundation specification.

## Advanced mobility systems

CMR may investigate a network-scale Mobility Digital Twin, evidence-led Network Change Intelligence, a Climate and Network Resilience Atlas, a Road Safety Observatory, a Field Survey and Evidence Studio, an Infrastructure Carbon and Circularity Ledger and a Federated Mobility Data Exchange.

These extend the existing product portfolio and shared data architecture. They are not additional top-level products. Detailed scope and boundaries are defined in the Advanced Mobility Systems specification. All remain concept-stage.

## Additional planning, legal and data-governance capabilities

CMR may investigate a Mobility Policy Simulator, Public Works Coordination, Road Design Review, Emergency and Evacuation Planner, Legal Road Rules Intelligence, Infrastructure Project Observatory, Community Planning and Public Consultation, Mobility Dependency Analysis, Infrastructure Design Archive and Mobility Data Quality Observatory. These extend Journey Simulator, Mobility Observatory, Network Operations Intelligence, Emergency Mode, What If?, Those Old Times, Infrastructure Lifecycle and CMR Data Foundation. They do not create new top-level products. Detailed scope and strict boundaries are in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. All remain concept-stage.
