# CMR Maps Specialist and Territorial Layers Specification

This document owns specialist map layers for forecourts, aviation, territorial context, whole-network modes and environmental or time-dependent street features. Use the [Map Specification index](MAP_SPECIFICATION.md) to select related map requirements.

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
