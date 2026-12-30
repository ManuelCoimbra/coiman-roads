# CMR Maps — Map Specification

**Status: Approved product and architecture direction. Map implementation is not authorised by this document.**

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

## Petrol stations and forecourt mapping

Represent petrol stations as structured sites with a public-road connection and, where verified, an internal forecourt network. Do not model a station only as a point when detailed navigation is required.

Map site boundary, public entrance/exit, internal driveways, one-way circulation, lanes, turning areas and vehicle restrictions. Where verified, map pump islands and individual dispenser positions, products and grades per dispenser, nozzle positions, vehicle approach direction and usable sides. Include shop, toilets, air/water, car wash, AdBlue, LPG, EV charging and other facilities. Map accessible paths, pedestrian crossings and restricted/service-only areas.

Keep public-road routing separate from private forecourt circulation. A route may enter a forecourt only through a verified legal entrance and must follow its mapped internal circulation. Do not infer that a visible paved area is publicly accessible or that a pump is reachable from every direction.

Station and pump records require source, licence, positional accuracy, verification date, operational validity, confidence and change history. Unknown pump positions, products, prices and availability must remain explicitly unknown. Do not infer individual pump assignments from aerial imagery alone. Incomplete survey coverage must not be presented as a complete forecourt map.

## Aviation facilities and airport landside mapping

Map publicly documented airports, civil aerodromes, airfields, heliports and other aviation facilities as distinct facility types. Represent public-facing aerodrome boundaries, runways and landing areas, terminals, taxiways, aprons, hangars, passenger facilities and landside access only where source rights and safety review permit. Keep airside, landside, public and restricted areas separate. Connect airport roads, parking, public transport, taxi/TVDE, drop-off, pick-up, pedestrian and accessible routes to the correct public entrance. Do not infer landing permission, runway suitability, aircraft performance, obstacle clearance or public access from mapped geometry. Do not publish sensitive security or restricted military details. See section 38, Aviation, Aerodromes and Air Mobility Intelligence, for aerodrome infrastructure, passenger flight information, aviation data sources, ground access and strict aviation safety boundaries.

## Territorial context layers

CMR Maps may include administrative boundaries, settlement footprints, addresses, public buildings, essential destinations, land-use zones, public spaces, environmental context, terrain, water features, protected areas, hazard layers and public-facing utility service coverage where source rights and data quality permit. Keep thematic context layers distinct from routable networks. A hospital symbol does not prove an entrance or emergency access route; a utility coverage polygon does not prove an individual connection; a hazard zone is not a live warning. Generalise or restrict sensitive utility, emergency and private-property information. Use the canonical scope and layer rules in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Whole-network map layers and mode boundaries

CMR Maps should represent the full transport environment, including road, rail, public transport, aviation, maritime, pedestrian, cycling, micromobility, parking, logistics and intermodal facilities. Each layer must use the geometry and connectivity rules appropriate to its mode. Airports and aerodromes connect to landside roads and passenger paths through verified entrances and transfer links. Flight services and ferry services are time-dependent connections, not surface-network edges. Preserve public, private, restricted, airside and landside access states. Do not infer a legal connection from a two-dimensional crossing or proximity. The aviation facility inventory is in `docs/AVIATION_COVERAGE_PLAN.md`.

## Environmental, roadside and time-dependent street features

The shared map model should support the following feature families as extensions of existing geometry and temporal entities:

- **Drainage assets:** mapped drains, gullies, channels, culverts, retention or infiltration features and other publicly documentable drainage infrastructure. Link assets to responsible operators and road segments only where verified. Keep asset geometry distinct from flood-risk and observed-flood polygons.
- **Roadside vegetation:** trees, managed vegetation zones and relevant roadside ecological features. Store source, species or class where known, survey date and responsible authority. Do not treat vegetation presence as a visibility hazard without evidence.
- **Cycling infrastructure quality:** retain infrastructure type, direction, width, surface, separation, gradient and continuity where sourced. Junction and crossing characteristics must be represented explicitly where the geometry supports them. Derived stress or quality classifications must reference a published methodology and input version.
- **School streets and timed access:** represent boundaries, access points, affected links, permitted modes, calendars, days, time windows, exemptions and effective dates. Support temporary and recurring restrictions without overwriting the underlying permanent street geometry.
- **Environmental exposure layers:** support separately versioned air-quality observations, noise-map editions, heat and shade models. Store the source resolution and temporal reference. Do not imply that raster or regional estimates are precise measurements at every point.

All features must follow the common source-provenance, licence, geometry-quality, temporal-validity and unknown-state requirements. Temporary restrictions and operational conditions must remain separate from permanent physical network topology.


## Map colour themes, AMOLED presentation and visual hierarchy

CMR Maps must provide a coherent light and dark map colour system. The same map data, geometry, feature hierarchy and interaction semantics must remain available in both themes. Theme changes affect presentation, not geographic meaning or data availability.

### Default theme palettes

**Dark map theme**
- Use pitch black as the base terrain and map canvas colour: `#000000`.
- Use carefully selected dark neutral surfaces for secondary panels and map controls.
- Lift road colours sufficiently above black to preserve road hierarchy, junction geometry and visual separation. Do not render important roads as indistinguishable near-black lines.
- Keep labels, road shields, traffic states, closures, hazards, public transport features and the active route readable.
- Avoid large, permanently bright control surfaces over the map.

**Light map theme**
- Use a toasted-white, warm off-white base rather than a pure white map canvas.
- Use `#F2E8D5` as an initial design candidate, subject to contrast, colour-vision and outdoor readability testing. It is not a final locked token until validated.
- Use neutral, clearly differentiated road colours and darker text and symbols.
- Keep the same semantic hierarchy and route/alert meaning as the dark theme.

The visual reference is the custom map treatment associated with Waze Chuppito, particularly its black night background, light greyish-orange daytime background and less visually dominant translucent grey reporting control. CMR must create its own original palette and assets. This reference informs the design direction and does not authorise copying proprietary assets or modifying Waze.

### AMOLED-aware controls and overlays

- Prefer transparent or translucent neutral backgrounds for floating map controls when the underlying map remains legible.
- Avoid large solid, high-luminance controls that remain fixed in one screen position for long periods.
- Use restrained outlines, shadows or scrims only where required for reliable contrast.
- Keep the current-location indicator, report controls, compass, recenter control, zoom controls and other overlays visually distinct without unnecessary filled shapes.
- Provide adequate touch targets and accessible focus/pressed/disabled states. Reducing visual fill must not make controls difficult to find or operate.
- Do not use a permanently bright status element as the only indication of an important state.

Pure-black pixels can reduce display power use on OLED/AMOLED panels. This design does not guarantee prevention of image retention or burn-in. Static elements, brightness, display settings and usage duration remain relevant. CMR must not make a burn-in prevention guarantee.

### Theme selection and synchronisation

Support:
- Follow system appearance.
- Automatic light/dark switching based on system preference or a user-configured schedule.
- Manual light or dark selection.
- An optional map-specific appearance preference, independent of the surrounding application theme.

When the map-specific preference is set to follow the application, map and application themes should change together. If the user chooses a separate map theme, preserve that choice across sessions and supported devices according to account-sync settings. Theme preference must work locally without requiring an account.

### Cartographic consistency and accessibility

- Maintain consistent feature meaning, layer ordering, road classification and interaction behaviour across themes.
- Do not encode road class, traffic severity, closure, hazard or accessibility solely through colour. Combine colour with shape, line pattern, icon, label or text where appropriate.
- Test contrast for labels, road shields, route lines, selected features, traffic overlays, disabled controls and map attribution in both themes.
- Test in bright daylight, low-light conditions, high screen brightness and representative OLED/AMOLED and LCD displays.
- Ensure route, vehicle position and next-manoeuvre context remain prominent without obscuring nearby roads or junction geometry.
- Allow future map-style variants without changing canonical geographic data or requiring separate feature databases.

### Validation and approval

Treat the palette values as initial design tokens. Validate them with representative map scenes, including dense urban streets, motorways, complex interchanges, rural roads, terrain, water, traffic, closures, public transport and accessibility layers. Record contrast results and usability findings for both themes. Final visual tokens and implementation remain subject to the relevant project-owner design and implementation approvals.

References:
- Waze Chuppito custom map skin description: https://apkmagic.com.ar/waze-navigation-live-traffic-v5-21-0-0-mod/
- Waze Chuppito map skin and translucent report control description: https://www.yourlifeupdated.net/android/prova-subito-questa-versione-mod-di-waze-per-android/
