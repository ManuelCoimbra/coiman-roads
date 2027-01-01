# Coiman Roads — Project Concept

**Status: Concept stage. This document describes a proposal, not an implemented product.**

## Vision
Coiman Roads (CMR) is a proposed multimodal infrastructure and mobility platform. Roads remain a core focus, while the shared system also covers rail, public transport, aviation, maritime and ferry connections, walking, cycling, micromobility, freight, parking, accessibility and the places and services connected to them. Its long-term objective is to connect an infrastructure encyclopaedia, a detailed geographical model and multimodal journey planning through one authoritative, traceable and time-aware data foundation. The geographical context extends beyond transport assets to land use, buildings, essential services, utilities, environmental systems, hazards, economic activity, tourism, demographics and public planning records. CMR studies these domains where they affect places, public services, infrastructure, access and everyday mobility.

Priorities are factual accuracy, source traceability, geographic consistency and clear separation between real and hypothetical infrastructure.

## Product areas

### CMR Wiki
An encyclopaedia for transport infrastructure, places and mobility services. It covers roads and road assets, but also railway networks, public transport, airports, aerodromes, heliports, ports, ferry terminals, walking and cycling networks, logistics facilities, accessibility, operators, authorities, regulations, history and references.

### CMR Maps
A detailed geographical representation of connected transport and public infrastructure. It includes road geometry and lane detail, railways and stations, public transport stops, airports and aerodromes, public-facing aviation facilities, ports and ferry terminals, pedestrian and cycling networks, parking, mobility hubs, buildings and access routes. Each mode retains its own geometry, rules, access status and network semantics.

**Implementation gate:** Do not begin CMR Maps implementation until the project owner explicitly authorises its scope, data sources, licences, architecture and validation plan. CMR Maps uses an independent MapLibre-based implementation. The Flags Revamp renderer will not be ported.

### CMR Navigation
A multimodal journey-planning and navigation system that may eventually use verified CMR data. It supports car, public transport, walking, running, cycling, micromobility, taxi/TVDE, ferry and passenger flight connections where reliable data exists. Ground navigation guides users to the correct airport terminal, port, station, entrance or interchange. CMR does not provide pilot navigation or operational flight guidance.

Navigation is a later-stage objective. A detailed map alone is insufficient. Routing, traffic, coverage, data freshness and operational reliability must also be addressed.

### CMR What If?
A dedicated experience for transport infrastructure and services that were proposed, cancelled, delayed, modified or never built. Coverage may include roads, railways, airports, aerodromes, runways, ports, ferry terminals and public transport projects. Entries may include the original proposal, location, timeline, documented design, status, reconstructions, sources, confidence and unresolved questions.

**Critical separation rule:** What If? infrastructure must be visually and structurally separated from existing infrastructure. It must never enter operational networks or active navigation.

## Historical experience: CMR Those Old Times
A historical encyclopaedia and time-aware map for the evolution of transport infrastructure and services. Coverage includes roads, railways, ports, airports, aerodromes, heliports, ferry routes, public transport, historic vehicles and the settlements and regions they connected. Historical states must remain dated and separate from current operational networks.

## Initial geographical scope
The first planned release focuses on mainland Portugal, all nine islands of the Azores, and Madeira including Porto Santo. The project should support later international expansion without requiring a rebrand or fundamental data-model redesign.

## Shared data model
The product areas should share stable identifiers and relationships. Articles should link to geographical representations; roads, tracks, paths, facilities and terminals should link to their valid networks; scheduled services should link facilities through time-dependent service records; and transfers should connect modes only where a real and permitted passenger path exists. Navigation may consume verified network segments and scheduled services when they meet mode-specific quality thresholds. What If? proposals may reference real assets, but unbuilt infrastructure must remain outside operational networks.

The conceptual data schema and entity relationships still require detailed design. The recommended technology baseline is approved for planning and is maintained in [Technology Stack and Frameworks](TECHNOLOGY_STACK_AND_FRAMEWORKS.md). Individual components remain subject to technical validation and architecture decisions. The shared model must not force every mode into a road-shaped graph. Each mode retains its own topology, service model, access rules, operating calendar and authority.

## Data quality
Important records should support source, source licence, publication or capture date, last verification date, confidence status, validation history, reviewer status and known limitations.

[Data Standards](DATA_STANDARDS.md#status-words) owns the status words for every area. It has three separate lists: evidence quality, state in time and project status. A fourth label says how a picture or shape was made.

"Historical" and "hypothetical" are not evidence words. Dates show that something is in the past. The label shows that a design is hypothetical, and hypothetical material is never operational infrastructure.

## Project status
This is a public planning repository. It does not announce that the products are implemented or available. Active project work began on **1 January 2027 at 13:00 WET (Europe/Lisbon)**. The order and conditions of product releases are maintained in `docs/ROADMAP.md`. Product readiness and release acceptance requirements are maintained in `docs/MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md`. They are plans, not deadlines or public launch commitments. Plans, features, technical choices and release targets may change after research and review. Each implementation scope, pilot, beta and stable release remains subject to its own acceptance criteria and explicit project-owner approval.

## Shared foundations, shared subjects and later capabilities

Everything outside the four product areas and Those Old Times belongs to one of three groups:

- **Foundations** are what the first release of any area needs, such as identity, evidence, search and security.
- **Shared subjects** are places, public transport and territorial context.
- **Later capabilities** are everything else that crosses areas. They wait for their own approval.

[Product Requirements](PRODUCT_REQUIREMENTS.md#shared-foundations) lists the members of each group.

## Wider CMR ecosystem

Alongside the four product areas and shared foundations, CMR may develop later capabilities that make the geographical foundation useful to travellers, researchers, developers and public-interest organisations:

- Journey simulation for comparing routes, departure times, modes, vehicles, costs and clearly labelled hypothetical scenarios.
- Infrastructure condition and maintenance records based on authorised inspections, published assessments and traceable observations.
- An optional private travel journal with manual recording and explicit controls for any automatic location-based collection.
- Documented APIs, map embedding components, SDKs and licensed data exports for external developers.
- Research into authorised connected-vehicle and vehicle-to-infrastructure information, without vehicle control or autonomous-driving functionality.
- An aggregated Mobility Observatory for transport connectivity, accessibility and mobility research.

These capabilities complement the shared geographical database, 3D infrastructure mapping, data-quality controls, CMR Journey Intelligence, CMR Maps, CMR Wiki, CMR What If? and CMR Those Old Times. The product and capability concepts described in this document are approved by the project owner at concept and requirements level. This does not approve separate policy proposals, architecture decisions, research conclusions or implementation scopes documented elsewhere. That approval alone does not satisfy the implementation gates in the [Supervised Development Workflow](SUPERVISED_DEVELOPMENT_WORKFLOW.md). Production integrations, background collection, external transactions and public releases retain their separate approval requirements.
## Additional passenger and mobility services

CMR Navigation may grow beyond route planning through an optional transport pass and ticket wallet, authorised travel booking, passenger-rights guidance, rural and island mobility, professional freight routing, mobility hubs, environmental journey comparisons, multi-person journey coordination, parking/charging reservations, cross-border travel intelligence and private journey-companion sharing.

These are capabilities within the existing CMR product portfolio, not new top-level products. They extend existing fare comparison, public transport, shared route planning, parking and disruption intelligence. Detailed boundaries, data requirements and approval gates are defined in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. All are approved concepts at requirements level. Implementation and external integrations require separate review and approval.
## Expanded passenger, specialist and operational mobility capabilities

CMR Navigation may also include airport and port journeys, passenger comfort information, stop/station quality profiles, end-to-end accessibility checks, roadside assistance, specialist private-vehicle routing, advanced EV journey intelligence, kerbside rules, event mobility, emergency support and a verified roadside services directory.

The wider CMR ecosystem may provide a traveller-facing essential-services access explorer, a restricted network-operations workspace for authorised partners, public transport reliability analysis within the Mobility Observatory and infrastructure lifecycle history within Infrastructure Monitor. These are capabilities and views within the four existing product areas and shared platform foundations, not new top-level products.

All reuse the shared road, place, transport, vehicle, parking and disruption data. Detailed boundaries and approval requirements are defined in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. All are approved concepts at requirements level. Implementation, provider access, licensing, privacy, security, safety, operational ownership and cost still require their own reviews and approval.

## Development sequence and map architecture

CMR Wiki and the shared data foundation can progress independently of CMR Maps. CMR Maps will be developed as an independent product using MapLibre for rendering and the CMR Data Foundation for canonical geography. It will not port the Flags Revamp Canvas renderer and will not wait for FR completion.

CMR may reuse selected original FR geographic datasets, administrative boundaries, identifiers or processing techniques after checking source provenance, licence compatibility, positional accuracy, simplification and suitability. FR's presentation geometry is not suitable for precise road routing or topology.

CMR Navigation follows validated CMR map geometry, network topology and operational data. Map implementation remains subject to explicit project-owner approval, approved data sources and licences, platform benchmarks and a validation plan. See the roadmap, Map specification, CMR Data Foundation and Platform Architecture specification.

## Advanced mobility systems

CMR may investigate a network-scale Mobility Digital Twin, evidence-led Network Change Intelligence, a Climate and Network Resilience Atlas, a Road Safety Observatory, a Field Survey and Evidence Studio, an Infrastructure Carbon and Circularity Ledger and a Federated Mobility Data Exchange.

These extend the existing product portfolio and shared data architecture. They are not additional top-level products. Detailed scope and boundaries are defined in the Advanced Mobility Systems specification. All are approved concepts at requirements level. Implementation, live data collection, partner integrations and operational control require separate approval and review.

## Additional planning, legal and data-governance capabilities

CMR may investigate a Mobility Policy Simulator, Public Works Coordination, Road Design Review, Emergency and Evacuation Planner, Legal Road Rules Intelligence, Infrastructure Project Observatory, Community Planning and Public Consultation, Mobility Dependency Analysis, Infrastructure Design Archive and Mobility Data Quality Observatory. These extend Journey Simulator, Mobility Observatory, Network Operations Intelligence, Emergency Mode, What If?, Those Old Times, Infrastructure Lifecycle and CMR Data Foundation. They do not create new top-level products. Detailed scope and strict boundaries are in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. The cross-sector territorial scope is defined in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Concept approval alone does not satisfy implementation gates or authorise external integrations.
