# Station and Passenger Wayfinding Specification

**Status: Concept-stage requirements.** This documentation does not authorise map or navigation implementation.

This file owns station and stop wayfinding, line and platform assignments, passenger interchange, rural and island services, mobility hubs, accessibility and passenger-facing aviation connections.

## 11. Station platforms, line assignments and passenger wayfinding

Stations and major interchanges require a much more detailed model than a single station point. CMR must help passengers identify the correct platform, boarding area, entrance, exit, transfer route and destination inside the station.

### Line and platform assignment

For each station, model the physical platforms and boarding areas separately from the lines and services that use them. Record, where verified:
- Platform identifier and the exact platform designation displayed by the operator.
- Platform side, track, direction and boarding area.
- Lines, routes, branches and service patterns that call at the platform.
- Direction of travel and destination names shown to passengers.
- Operator, service identifiers and applicable time periods.
- Exceptions by time of day, weekday, weekend, public holiday, disruption or engineering work.
- Whether the assignment is permanent, typical, timetable-dependent or dynamically changed.
- Source, validity period, last verification and confidence.

Do not assume that one line always uses one platform. A platform may serve several lines or routes, and a line may use different platforms depending on direction, time or operational conditions. Preserve these relationships as time-dependent assignments rather than hard-coding one platform per line.

For rail, metro, tram and other systems with distinct platforms or boarding areas, platform-level assignments are expected wherever reliable data exists. Ordinary single-position bus stops do not need an artificial platform model. Where a bus station or interchange has multiple numbered bays, separate boarding positions, or complex route assignments, model each bay and its served routes.

Show the passenger the platform currently assigned to the specific trip, not merely the usual platform for the line. If the operator has not published an assignment, show it as unavailable or unconfirmed. A historical or typical assignment must never be presented as a confirmed live assignment.

### Station maps and indoor/outdoor connectivity

Major stations and interchanges should have detailed, orientation-aware maps. Depending on the site and available evidence, map:
- Entrances and exits, including street names and nearby landmarks.
- Ticket offices, ticket machines, gates, validators and ticket-control boundaries.
- Platforms, tracks, platform access points and boarding zones.
- Stairs, escalators, lifts, ramps, corridors, underpasses, bridges and concourses.
- Interchange routes between lines, platforms, operators and modes.
- Bus terminals, numbered bays, taxi ranks, ride-hailing pick-up areas, cycle parking and car parks.
- Toilets, accessible toilets, waiting areas, information desks, shops, food services and other passenger facilities.
- Accessible routes, step-free paths, lift locations and known access restrictions.
- Exits to streets, public spaces, neighbouring buildings and pedestrian crossings.

Represent floors, underground levels, mezzanines and elevated concourses explicitly. A station map must preserve vertical relationships and the actual path a passenger must walk. Do not connect two platforms with a straight-line shortcut through walls, tracks or restricted areas.

Station maps should support a route from a passenger's current or selected location to a specific platform, line, exit, bus bay or nearby destination. Give turn-by-turn indoor guidance where the geometry and access permissions support it. Otherwise provide a clear map route and identify uncertain or unmapped sections.

### Transfer guidance

For a transfer, calculate or estimate:
- Walking distance and expected walking time along valid paths.
- Vertical changes, stairs, escalators and lifts.
- Accessibility constraints and step-free alternatives.
- Ticket gates, re-entry requirements and operator boundaries where known.
- Expected platform-to-platform transfer time.
- Whether the connection is feasible against the next service's departure time.
- Current closures, lift outages, crowding or disruption when reliable information exists.

Keep minimum interchange time published by an operator separate from CMR's estimated walking time. Do not guarantee a connection based only on straight-line distance. If accessibility data or station geometry is incomplete, disclose that limitation and avoid claiming a route is step-free.

### Live platform changes and passenger information

Where official live data provides platform changes, connect the update to the exact trip, station, platform and validity time. Preserve the originally scheduled platform and the latest confirmed platform as separate values with timestamps and sources. Notify affected passengers only when the change is sufficiently reliable and relevant. If the platform is unknown, do not infer it from the previous train or usual line assignment.

### Station article and map links

Each station record should link to its Wiki article, operator, lines, routes, platforms, entrances, facilities and detailed station map when available. Each platform and boarding bay should link back to its station and the services that use it. Popular, major, historic or complex stations should receive full Wiki articles and dedicated wayfinding coverage.

## 12. Public transport and street-level map integration

The shared map must include public transport access infrastructure and the surrounding pedestrian network. This includes bus stops, station entrances, pedestrian crossings, traffic signals, railway tracks and level crossings, footways, cycle paths, taxi ranks, parking areas and access roads. Bus stops are individually mapped; a distinct bay/platform assignment is required when a bus station or stop location has multiple boarding positions or complex route allocation.

Station access and transfers must use the same verified pedestrian, road and public transport entities as CMR Maps. Do not create isolated station diagrams whose entrances, exits and paths disagree with the surrounding geographic map. See docs/MAP_SPECIFICATION.md for the full street-level feature inventory and geometry requirements.

## Rural, remote and island passenger services

Extend the operator and service inventory to demand-responsive transport, community and municipal services, rural taxis, public school transport where published, seasonal routes, inter-island ferries and island flights. Record service areas, booking requirements, reservation windows, operating days, seasonal validity, eligibility, accessibility, fares and source freshness. Highlight service gaps and last-return limitations without inventing alternatives. Prioritise the Azores, Madeira and Porto Santo within the initial Portuguese scope. See [Mobility domain index](domains/mobility/README.md).

## Mobility hubs and passenger ticket products

Model intermodal hubs and their actual entrances, platforms, bays, pickup points and accessible transfer paths. Link each service to the correct boarding location. The passenger wallet may store cards, passes and tickets, but card support and fare products must remain separate records. Verify product validity and operator coverage from official rules. Do not imply that separate tickets create a protected connection.

## Stop quality and journey-wide accessibility

Extend existing stop and station records with individually verifiable passenger facilities and conditions, including shelter, seating, lighting, weather protection, passenger information, signage, pedestrian access, accessibility, maintenance observations and bicycle facilities. Keep each attribute, source, survey date, confidence and verification status separate. A quality summary must publish its methodology and coverage, distinguish unknown from absent and must not imply official safety or accessibility certification.

Journey planning should validate accessibility across the complete chain, including origin access, footways, kerbs, crossings, station entrances, lifts, platforms, boarding vehicles, transfer paths and destination entrances. Identify each inaccessible, unavailable or unknown segment. Recalculate when a lift, path, platform, stop or vehicle becomes unavailable. Never label a complete journey accessible based on only one accessible component.

See [Mobility domain index](domains/mobility/README.md) for Stop and Station Quality Intelligence, End-to-End Accessibility Journey Assurance, Passenger Comfort Intelligence and Public Transport Reliability Observatory. Keep reliability calculations separate from official operator punctuality claims. Publish sample size, source freshness, methodology and uncertainty.

## Aviation facilities and regional air connectivity

Treat airports, aerodromes, regional airfields, heliports and other recognised aviation facilities as structured places, not merely points on a road map. Record authoritative identifiers, facility type, operator, ownership, certification or approval status, public access conditions, operating status, passenger facilities and landside connections. Include scheduled regional and inter-island air services in the multimodal service inventory where reliable operator data exists. Connect terminals to road, rail, bus, taxi/TVDE, ferry, walking, cycling, parking and accessible paths. Distinguish a passenger flight leg from a ground transport route. Prioritise mainland Portugal, the Azores, Madeira and Porto Santo. See [Mobility Part 5, Aviation, Aerodrome and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md), for aerodrome infrastructure, passenger flight information, aviation data sources, ground access and strict aviation safety boundaries.
