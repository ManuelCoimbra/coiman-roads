# CMR Maps Core Geography and Transport Specification

This document owns map architecture, geographic geometry, transport objects, topology and shared Wiki map components. Use the [Map Specification index](MAP_SPECIFICATION.md) to select related map requirements.

## Implementation gate
CMR Maps will be developed as an independent CMR mapping system using MapLibre for rendering and the CMR Data Foundation for canonical geography. Do not port the Flags Revamp Canvas renderer or wait for the FR map to be completed. Do not begin production map implementation until the project owner explicitly authorises the scope, data sources, licences, architecture and validation plan.

## Rendering and geographic architecture

Use MapLibre GL JS for the web and React-based desktop clients, and evaluate MapLibre Native for Android and iOS. Use PostgreSQL/PostGIS as the canonical spatial store. CMR owns the geographic data model, source and licence records, road and path topology, tile-generation and publication pipeline, styles, feature interactions, editing workflows, validation and offline packaging.

MapLibre supplies map rendering. It does not supply CMR's road network, verified geographic inventory, routing graph, source governance or complete map product. CMR should build these capabilities on top of the renderer rather than write a low-level renderer from scratch.

The Flags Revamp project remains independent. CMR may reuse selected original geographic datasets, administrative boundaries, identifiers or processing techniques after checking source provenance, licences, positional accuracy, simplification and suitability. FR's generated flag-map geometry is simplified for visual presentation and must not be used for precise routing or topology. Completion of FR is not a CMR Maps dependency.

## Road geometry
Represent individual carriageways where physically separate, directional roads, ramps, slip roads, roundabouts, service roads and connectors. Preserve correct topology and direction. Represent bridges, viaducts, tunnels, underpasses and elevated sections. Record elevation and vertical relationships where relevant.

## Lane geometry
Where reliable evidence exists, model lane count, direction, lane destinations, mandatory turns, restrictions, merging and diverging lanes, lane transitions and road markings. Do not infer lane geometry from weak evidence. Record unknowns explicitly.

## Junctions
Represent actual connections between road segments. Distinguish grade-separated crossings from at-grade intersections. A visual crossing does not imply a connection. Complex multi-level junctions require human review.

## 3D infrastructure
Potential features include individual bridge decks, viaducts, tunnel portals, underpasses, retaining structures, terrain and relevant buildings or landmarks. Models must align with geographic coordinates, elevation and road connectivity. A visually accurate model connected to the wrong carriageway is invalid.

## Roadside information
Signs and markings should support geographic position, orientation, direction of travel, applicable road segment and the manoeuvre or destination they describe. Include advance direction signs, exit panels, chevrons, speed limits, distance markers and lane-specific information where documented.

## Quality and scope
Every feature should retain source, licence, source date, last verification date, confidence, validation history, reviewer status and known limitations. Complex junctions, bridges, tunnels and lane configurations require human review.

The first coverage target is mainland Portugal, the Azores and Madeira including Porto Santo. Municipality and parish coverage should be planned using suitable licensed administrative data. High-detail mapping comparable to leading consumer map platforms is a long-term ambition, not a delivery commitment.


## Street-level transport and road infrastructure

CMR Maps must support a detailed, object-level representation of the public realm and transport infrastructure surrounding roads. The map is not limited to road centre lines, carriageways and major landmarks. The target is a navigable inventory of relevant features along, across, above, below and beside the transport network.

### Road and pedestrian features

Where present and supported by evidence, model:
- Pedestrian crossings, including zebra crossings, signal-controlled crossings, refuge islands, raised crossings, school crossings and other marked crossing types.
- Traffic signals, pedestrian signals, cycle signals, dedicated turn signals, lane-control signals and railway level-crossing signals.
- Signal poles, signal heads, pedestrian request buttons, audible/tactile equipment and visible countdown displays where documented.
- Fixed red-light enforcement cameras and other traffic enforcement equipment, as distinct from ordinary traffic-monitoring cameras. Record enforcement type only when confirmed by an authoritative or sufficiently reliable source.
- Railway level crossings, barriers, half barriers, warning lights, bells, road markings, approach signs and pedestrian/cycle crossing arrangements.
- Railway tracks, track alignments, track count, crossings, bridges, tunnels, stations, yards and other relevant rail infrastructure. Preserve the separation between road and rail networks and represent their actual grade-level relationship.
- Road markings: lane lines, edge lines, stop lines, give-way markings, arrows, hatched areas, bus and cycle lanes, parking markings, pedestrian markings, speed cushions and other relevant painted or physical markings.
- Footways, pavements, pedestrian paths, kerbs, dropped kerbs, tactile paving, ramps, steps, pedestrian islands, cycleways, shared paths, stairs, lifts and accessible links.
- Bus stops, shelters, stop poles, bays, terminals and interchange areas. Bus stops should be individually mapped, but do not require a separate platform/line assignment unless the location has multiple distinct boarding positions or another operational reason to distinguish them.
- Roadside signs, bollards, barriers, guardrails, retaining walls, lighting, speed humps, chicanes, drainage features and other navigation-relevant street furniture.
- Public and private access points, service roads, loading areas, taxi ranks, drop-off areas, entrances and exits.
- Relevant nearby destinations and site circulation, including shopping-centre access roads, car parks, parking entrances/exits, pedestrian routes through parking areas, petrol stations, charging areas, hospitals, schools, public buildings and other major trip generators.

### Feature geometry and attributes

Use the geometry that matches the real object: point for a pole or signal head, line for a track or road marking, polygon for a crossing area, platform, parking area or pedestrian island, and a connected network for paths and internal circulation. Do not reduce a spatially meaningful area to a point when its shape affects navigation.

Where relevant, each feature should carry:
- Stable CMR identifier and feature type/subtype.
- Geometry, coordinate reference system, positional accuracy and elevation/level.
- Direction, orientation, side of road, applicable carriageway, lanes or approach direction.
- Physical dimensions or capacity only when supported by a source.
- Operational state, effective dates and temporary/permanent status.
- Accessibility attributes, surface, steps, gradient, kerb and crossing characteristics where verified.
- Connections to roads, paths, tracks, stations, platforms, entrances, stops and destinations.
- Source, licence, capture/publication date, last verification, confidence, evidence class and review history.

Features at different heights must remain topologically separate. A railway bridge over a road, a road passing below a railway, and an at-grade level crossing are different relationships. Do not connect their networks merely because their geometries intersect in two dimensions.

### Traffic signal timing and crossing estimates

Where reliable signal-controller data or published timing plans are available and reuse is permitted, CMR may record signal phases, cycle length, pedestrian clearance intervals, time-of-day plans and their effective periods. Never assume that a signal has a fixed cycle or infer a live countdown from a static map feature.

Navigation may estimate a waiting-time range using verified timing plans, time of day, live signal data where legally and technically available, and observed samples with a documented method. Label estimates as estimates, show confidence and freshness, and avoid false precision. If no reliable timing data exists, use a conservative generic crossing-time model or mark signal waiting time unknown. Pedestrian crossing guidance must always follow the displayed signal and applicable road rules.

### Parking lots and complex sites

Map large and navigation-relevant car parks as structured sites, including entrances, exits, internal drive aisles, ramps, levels, pedestrian routes, accessible spaces, payment points, restrictions and links to nearby roads and destinations where data permits. Distinguish public, private, customer-only, resident, staff-only and restricted parking. Do not imply public access from the mere existence of a mapped parking area.

For shopping centres, hospitals, airports, campuses, stations and similar sites, model the practical approach and internal pedestrian connections. Include indoor mapping only where suitable plans, permissions and verification are available. Keep indoor levels and entrances connected to the correct outdoor paths and transport facilities.

### Detail levels and prioritisation

The long-term target is comprehensive coverage of important road and surrounding infrastructure. Delivery must be staged by feature type, geography, evidence quality and user impact. Prioritise high-risk and high-use features such as crossings, traffic signals, railway crossings, track alignments, station access, pedestrian links, major parking entrances and complex junctions.

A feature may be absent because no suitable data is available. The map must not imply that an area has been exhaustively surveyed when it has not. Track coverage completeness and verification separately from visual map density.

### Safety, enforcement and privacy

Represent confirmed fixed red-light enforcement locations only when lawful sources support the classification. Do not label ordinary CCTV or traffic sensors as enforcement cameras. Do not expose private camera feeds, personal data or sensitive security details. Map data must support safe, lawful navigation and must never provide instructions to evade enforcement.

### Integration boundaries

Street-level objects should connect to the shared road, pedestrian, cycle, rail and place databases through stable identifiers. CMR Navigation may use verified objects for routing, crossing decisions, transfer guidance and access instructions. Historical, proposed and hypothetical objects remain separately classified and must not silently enter the current operational network.

### Wiki embedding and shared map components

CMR Maps must be reusable inside CMR Wiki as a shared map capability. Wiki articles may embed compact or full map views for places, roads, stations, junctions, historical subjects and infrastructure. Embeds reuse the same map component, styles, data sources and stable entity IDs. Open at the relevant location, extent, layer and selected feature; link map features and Wiki articles in both directions; preserve attribution, licensing, quality labels and the separation between operational, historical, proposed and hypothetical layers. Users must be able to open the full Maps experience without losing context. Do not create a second map database or a Wiki-specific renderer.
