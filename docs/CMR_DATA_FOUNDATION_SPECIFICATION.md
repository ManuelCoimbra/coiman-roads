# CMR Data Foundation Specification

**Status: Approved concept-stage requirements** (DEC-028 in the [decision log](planning/decision-log.md)). The canonical schema and data workflows remain under design. The selected storage and application baseline is defined in [Technology Stack and Frameworks](TECHNOLOGY_STACK_AND_FRAMEWORKS.md). This document does not authorise implementation. Whether Maps may show historical or hypothetical layers is still open (PB8 in the [product boundaries](planning/27-02-product-boundaries.md)).

The [first data slice](planning/27-07-data-slice.md) gives exact rules for the first Wiki work. They move here after the test in 27-15.

## 1. Purpose

CMR Wiki, CMR Maps, CMR Navigation, CMR What If? and CMR Those Old Times must use one coherent information foundation. Shared records need stable identities, explicit relationships, traceable evidence and time-aware states.

The foundation must support road infrastructure, administrative geography, settlements, buildings, addresses, public services, land use, utility service context, environment, hazards, railways, public transport, aviation, maritime, pedestrian and cycling networks, parking, charging, logistics, places, historical infrastructure, proposed projects and operational events. Use typed entities and relationships rather than forcing every domain into a transport graph.

The map renderer must consume this foundation. It must not become the owner of the only copy of geographic facts. Wiki articles must remain useful without a map renderer.

## 2. Core architecture principles

- One canonical identity for each real-world entity, regardless of which CMR product displays it.
- Separate entities from names, geometries, observations, source documents and rendered representations.
- Preserve historical states and effective dates. Do not overwrite the past when an asset changes.
- Keep state in time, project status and the label for reconstructed or hypothetical material separate. Use the words in [Data Standards](DATA_STANDARDS.md#status-words), and give every state its dates.
- Keep source evidence and derived values inspectable.
- Allow a feature to have multiple geometries for different purposes, such as a road centreline, carriageway, lane, boundary or entrance.
- Preserve uncertainty and conflicting evidence.
- Support partial coverage without implying that unmapped features do not exist.
- Keep product interfaces replaceable. No product should depend on private internal structures of another product.

## 3. Canonical entity identity

Every persistent entity must receive a stable, opaque CMR identifier that does not encode mutable facts such as name, road number, municipality, coordinates or administrative hierarchy.

Identifiers must remain stable when an entity is renamed, reclassified or moved. They must never be recycled for a different real-world entity. Support aliases, former identifiers and external authority identifiers. Allow a source record to refer to multiple CMR entities when a source feature is split or merged. Preserve redirects and successor/predecessor relationships when entities are retired or consolidated.

Keep the CMR identifier separate from external identifiers such as official road codes, station codes, GTFS stop IDs, administrative codes and source dataset IDs. External identifiers may change or be reused by publishers.

## 4. Entity families

The initial conceptual model should cover:
- Administrative areas, regions, municipalities, parishes and settlements.
- Roads, road sections, carriageways, lanes, junctions, ramps, roundabouts and access points.
- Bridges, tunnels, retaining structures, level crossings and other assets.
- Signs, markings, signals, crossings, barriers and street furniture.
- Railways, tracks, stations, platforms, stops, bays, routes, lines, trips and operators.
- Footways, paths, cycleways, crossings, stairs, ramps, lifts and accessible links.
- Parking facilities, regulated kerbside areas, individual spaces, fuel stations, pumps and charging points.
- Places, buildings, entrances, service areas and mobility hubs.
- Vehicles, restrictions, fares, tickets, passes, reservations and journey plans.
- Incidents, works, observations, inspections, maintenance records and asset lifecycle events.
- Historical entities and dated states.
- Proposed, cancelled, modified and hypothetical infrastructure projects.

These are conceptual entity families, not a final relational schema. Model genuine relationships explicitly rather than storing everything as an untyped point or generic text field.

## 5. Relationship and network model

Represent relationships such as road sections belonging to routes, carriageways carrying directed traffic flows, junctions connecting specific road segments through validated movements, lanes belonging to carriageways, stations containing platforms and facilities, services calling at stops, pedestrian paths connecting entrances and destinations, assets belonging to authorities or operators where documented, historical or proposed assets succeeding or modifying operational assets, incidents affecting defined assets and observations supporting or disputing claims.

Do not infer physical or network connectivity from proximity or two-dimensional geometry intersection. Preserve direction, grade separation, level, access permissions and mode restrictions.

## 6. Geometry and spatial reference

Support appropriate point, line, polygon and multi-part geometries, plus vertical level and indoor floor references where needed.

Each geometry must carry its purpose and type, coordinate reference system, positional accuracy or known tolerance, source and capture method, observation or effective date, verification status, reviewer history and validity period where it changes over time.

Do not treat display simplification as authoritative geometry. Rendering generalisation must not change routing topology or measured infrastructure dimensions. Store 3D or elevation information only where supported by reliable sources and a defined vertical reference.

## 7. Temporal model and version history

Support valid time, when a fact applied in the real world; transaction time, when CMR learned or recorded it; publication time, when the source published it; observation time, when a survey or sensor observed it; retrieval time, when CMR obtained it; and verification time, when a reviewer checked it.

A record may have multiple claims with overlapping or uncertain validity. Preserve the evidence and explain conflicts rather than silently selecting one. Support historical queries such as what infrastructure existed on a selected date and what CMR knew at a previous point in time.

## 8. Evidence, provenance and confidence

Evidence records must be separate from the entities they support. Record publisher, source identifier, URL or document reference, licence, publication date, capture date, retrieval date, geographic scope, transformation history, limitations and permitted uses.

Claims should be traceable to one or more evidence records. Confidence must not replace source quality or human review. Keep official data, direct survey, licensed imagery, community reports, news references, AI-assisted extraction and modelled estimates distinguishable.

An AI-generated claim must retain its source evidence and review state. AI output must never become verified solely because a model produced it.

## 9. Product boundaries and data layers

- CMR Wiki presents sourced knowledge and links to canonical entities.
- CMR Maps renders approved current geography and selectable historical or hypothetical layers.
- CMR Navigation consumes only operational entities and network relationships that meet routing-quality thresholds.
- CMR What If? stores proposed, cancelled, delayed, modified and never-built infrastructure separately from the operational graph.
- CMR Those Old Times presents dated historical states and sources.
- Infrastructure Monitor stores authorised asset condition, inspection and maintenance evidence.
- Journey Simulator and Mobility Observatory consume versioned data and expose assumptions.

A map layer is a presentation or analytical view, not a separate source of truth. Historical and hypothetical records must never enter live navigation by default.

## 10. Data quality and coverage

Track geographic coverage, feature completeness, attribute completeness, positional accuracy, topological correctness, source freshness, verification status and legal reuse status separately.

A municipality may have complete administrative boundaries but incomplete road features. A road may be mapped but have unknown lane count or restrictions. Display these distinctions clearly.

Define acceptance tests for geometry, connectivity, entity relationships, source traceability, temporal validity and mode-specific routing. Critical junctions, restrictions, station access and accessible paths require suitable human review.

## 11. Interfaces and portability

Define versioned internal contracts for entity lookup and stable links, spatial queries and geometry retrieval, network graphs and valid mode-specific connections, historical and effective-date queries, evidence and source attribution, change feeds and review status, search, aliases and external identifier matching.

Keep renderer, database and routing engine replaceable. Do not expose private database implementation details as public API guarantees. Public APIs and SDKs belong to the separate Open Ecosystem approval process.

## 12. Map-independent development

CMR Wiki must be able to launch and operate before CMR Maps is available. It should use canonical entity identifiers, text, tables, sourced facts and optional basic locator maps. Every map of a real place needs the Maps approval first (PB7, DEC-031). Do not build a temporary detailed map that must later be discarded.

CMR Maps is an independent implementation built on this canonical data foundation. It is not a port of the FR map renderer and does not depend on FR completion. Reuse selected FR source datasets or administrative geography only after reviewing original provenance, licence compatibility, positional accuracy, simplification and fitness for the intended CMR use. Do not use FR's simplified presentation geometry for routing, measurement or network topology.

## 13. Implementation gates

Before implementation, approve the conceptual entity model, identifier strategy, temporal model, geometry standards, evidence model, licensing policy, migration plan, backups, security and maintenance responsibilities. The selected technology baseline is documented in [Technology Stack and Frameworks](TECHNOLOGY_STACK_AND_FRAMEWORKS.md): PostgreSQL/PostGIS, MapLibre, TypeScript, React, Node.js/NestJS, Kotlin, Swift, Python and selective Rust. Component-level choices still require validation and architecture decision records.

## Territorial context entity families

Extend the entity model to include public buildings, addresses, service locations, healthcare and education facilities, civic destinations, public spaces, land-use zones, planning areas, utility service territories, environmental observations, hazard zones, protected areas, economic and logistics sites, tourism and heritage destinations, public events and public works. Keep an organisation separate from each facility it operates, a service separate from the building that hosts it, and a legal boundary separate from a statistical or functional area. Sensitive utility and emergency infrastructure must use access classifications and generalised geometry where appropriate. See `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Aviation entity family

Add aviation facilities to the shared entity model, including airports, aerodromes, airfields, heliports, helipads, seaplane facilities, runways, landing areas, terminals, taxiways, aprons, stands, operators, airlines and scheduled flight services. Use stable identifiers and typed relationships. A flight service is a scheduled multimodal connection between facilities, not a road-network edge or a geometric flight path. Preserve facility classification, access restrictions, certification status, operational periods and source provenance. Separate current, historical and proposed aviation assets. See [Aviation, Aerodromes and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## Multimodal services, transfers and network semantics

The shared data foundation must model more than physically connected road segments. Support distinct network types for roads, rail, pedestrian paths, cycling, public transport, maritime routes, ferry services and scheduled passenger flights. Represent scheduled services as time-dependent connections between facilities, not as geometric road edges. A flight leg links an origin and destination aerodrome through a service record; it does not create a navigable surface path or public right of access.

Use explicit transfer relationships between terminals, stations, stops, ferry berths, parking, pickup zones and public entrances. Transfer records need mode, direction, accessible path, minimum interchange time when officially published, CMR walking estimate, access restrictions, opening periods and source freshness. Preserve the difference between physical connectivity, scheduled service connectivity, ticket protection and a passenger's confirmed booking. Support freight and emergency-service relationships without exposing restricted operational details.

The shared model must also connect transport facilities to administrative geography, settlements, hospitals, schools, employment areas, tourism destinations, logistics sites and essential services. Keep legal access, public access, operator permission and operational availability as separate properties.

## Health observation entity family

The shared foundation may represent private, permission-controlled health observations, medical-device sources, device status events, user-defined medication schedules, appointments, care relationships and consent records. Keep these records in a protected health-data domain, separate from public geographic entities, Wiki facts, map layers and public contributions.

Health observations must retain source identity, original value and unit, measurement time, publication time where supplied, reception time, method, status, freshness, permission scope and transformation history. Do not treat health observations as public evidence for geographic claims. Do not expose them through public entity search or map APIs.

The conceptual data model and integration boundary are defined in `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`. This addition does not authorise collection, synchronisation or production storage of health data.
