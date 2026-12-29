# Places, Settlements and Public Transport Specification

**Status: Concept-stage requirements. This document does not authorise map or navigation implementation.**

## 1. Scope

CMR Wiki must document the geography, public-facing destinations and transport systems of Portugal, not only its roads. It should connect settlements to healthcare, education, civic services, commerce, public spaces, tourism, utilities and environmental context where reliable, reusable information exists. The detailed cross-sector scope is defined in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Initial coverage includes mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Spain is the next planned country after the first Portugal update. Other countries require separate research and approval.

## 2. Administrative geography and settlements

Cover regions, statistical regions, districts, autonomous regions, municipalities (concelhos), parishes (freguesias), cities (cidades), towns (vilas), villages (aldeias), localities, neighbourhoods and other useful named settlements.

Keep legal administrative units, statistical regions and settlement footprints distinct. A city is not automatically equivalent to its parish or municipality. Settlements can cross administrative boundaries.

Each place article should include, where available:
- Official name, aliases, historical names and entity type.
- Administrative hierarchy and stable official identifiers.
- Map, boundary or settlement footprint, representative point and neighbouring places.
- Area in km², source and boundary version.
- Population, census/reference year, source and statistical definition.
- Population density only when the population and area use compatible geographic units.
- History, boundary changes, notable places and infrastructure.
- Roads, railways, stations, stops, routes and other public transport.
- Sources, licences, verification status and last reviewed date.

Never present municipal population as city population or use municipal area as the area of a settlement. Preserve historical boundary versions and explain changes in names, hierarchy and legal status.

## 3. Maps and boundaries

Use official boundary datasets where available. Record publisher, version, effective date, coordinate reference system, licence, scale and accuracy. Support current and historical boundaries, parent/child relationships, neighbouring-area queries and boundary changes such as mergers or splits. Keep settlement footprints separate from administrative polygons.

## 4. Public transport as a first-class Wiki subject

Document rail, suburban rail, metro, light rail, trams, buses, coaches, ferries, river services, funiculars, cable cars and other passenger services where present.

Create linked records for:
- Operators and transport authorities.
- Networks, lines, routes, trips and service calendars.
- Stations, stops, platforms, entrances, terminals and interchanges.
- Timetables, fares, accessibility, service alerts and data feeds.

Every station and stop should have a structured record and map location. Give it a full Wiki article when it is popular, a major interchange, historically significant, architecturally notable, unusually designed or operationally complex.

Record official names and identifiers, operator, coordinates, entrances/platforms, served routes, directions, timetable links, accessibility, facilities, interchanges, history, operational status and sources. Do not merge nearby or opposite-direction stops just because their names are similar.

Operator articles should cover service area, network, history, official passenger information, accessibility, fares where verified, data feeds and known limitations.

## 5. Timetable and real-time information

Keep four data types separate:
1. **Scheduled service:** published timetable for a specific service date.
2. **Real-time prediction:** current estimated arrival/departure from an operator or authorised feed.
3. **Observed operation:** timestamped actual arrival, departure or passage.
4. **Service alert:** cancellation, disruption, diversion, closure or other notice.

Never display a scheduled time as live. Never display an estimate as an observed event. Every passenger-facing status must show its source and last update time.

### Source hierarchy

Prioritise:
1. Current official operator or competent transport authority source.
2. Official operator feeds and APIs, such as GTFS, GTFS Realtime, NeTEx or SIRI.
3. Official National Access Point or authority datasets, after checking publication and validity dates.
4. Authorised aggregators with known provenance and update behaviour.
5. Community reports as supplementary evidence only.

A third-party journey planner must not override a newer official operator update. If official sources conflict, record the conflict and timestamps. Do not silently choose a convenient result.

For CP and Fertagus, link to official journey-planning and live-information pages where available. Do not assume an interactive website can be scraped. Obtain an authorised feed, API, licence or permission before automated extraction where required.

### Standards and timetable validation

Prefer GTFS Schedule for routes, stops, trips, calendars and stop times. Use GTFS Realtime for Trip Updates, Vehicle Positions and Service Alerts where supplied. Evaluate NeTEx and SIRI where operators publish them.

Validate feed publisher, version, licence, service dates, timezone, identifiers, calendar exceptions, stop references and geometry. Evaluate schedules against the requested service date, including weekdays, weekends, public holidays, exceptional calendars and overnight services. Respect GTFS service times beyond 24:00 and the Europe/Lisbon timezone, including daylight-saving transitions.

A static GTFS feed provides scheduled data. It does not prove that live vehicle positions or delay predictions are available.

### Freshness and failure handling

Store separately:
- Scheduled time.
- Predicted time and prediction timestamp.
- Actual observed time and observation timestamp.
- Feed publication timestamp.
- Retrieval timestamp.
- Vehicle timestamp, where supplied.
- Source, identifier, feed age and validation state.

Follow current GTFS Realtime best practices. Baseline guidance recommends feed refresh at least every 30 seconds; Trip Updates and Vehicle Positions should generally be no older than 90 seconds, and Service Alerts no older than 10 minutes. These are recommended feed freshness targets, not a promise that every Portuguese operator supplies data at those intervals.

When a feed is stale, malformed, contradictory or unavailable, stop presenting it as live. Fall back to the last valid scheduled timetable, show that live data is unavailable or stale, and display the last successful update. Never extrapolate a delay indefinitely or interpret missing data as on time.

### Early, on-time and late status

Use the operator's published punctuality definition and tolerance when available. Do not assume an alert threshold is the same as an official punctuality definition. CP, for example, documents different delay-alert thresholds for urban and long-distance services.

For a predicted or observed stop event:
- **Early:** earlier than schedule beyond the operator's stated tolerance.
- **On time:** within the operator's stated tolerance.
- **Late:** later than schedule beyond that tolerance.
- **Cancelled:** cancellation confirmed by an authoritative update.
- **Unknown:** no sufficiently fresh and reliable operational information.

If the operator publishes no tolerance, do not claim the service is officially on time. Show a numerical difference such as "2 min earlier than scheduled" or "6 min later than scheduled". If CMR introduces a category, label it as a CMR estimate and document its threshold.

For future stops, show predictions. For past stops, show actual time only when supplied or reliably observed. A vehicle position alone does not prove that it served a stop.

Passenger displays should show scheduled and predicted times separately, delay/early difference, cancellation or disruption, platform/stop bay only when sourced, operator, source type and last update. Never imply precision beyond the feed's actual update rate.

## 6. Service alerts and live disruption intelligence

Public transport records must connect to a wider CMR live disruption system. Track strikes, minimum-service plans, cancellations, delays, signalling and infrastructure failures, diversions, replacement services, station/stop closures, engineering works and timetable changes. Link each alert to the affected operator, line, route, trip, station, stop and service date wherever possible.

Keep these information types distinct:
- Published timetable for the relevant service date.
- Real-time prediction from an operator or authorised feed.
- Observed arrival/departure or vehicle movement.
- Official operator/authority service alert.
- News report.
- User-submitted report.
- AI-generated assessment based on cited evidence.

An alert must include source, publication time, retrieval time, event time where known, last verification, validity period, affected services, confidence and status. A single user report can produce a provisional, clearly labelled warning, but must not be presented as confirmed. Corroborate reports, detect duplicates, preserve conflicting evidence and recheck incidents before marking them resolved.

AI may extract and correlate incidents from authorised sources, identify affected services and explain likely journey impact. It must not invent a delay, cancellation, cause, reopening time or affected route. Do not scrape operator websites or news content without permission. Use official feeds, APIs, open data or licensed sources.

Navigation must use current service alerts and sufficiently fresh predictions when checking transfer feasibility. If live information is stale or unavailable, state that clearly and fall back to the published timetable without implying that the service is on time.

See docs/LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md for source hierarchy, user reports, incident lifecycle, route impact, recurring journeys, privacy and consent requirements.

## 6. Portugal operator research matrix

Research each operator individually. Initial candidates include CP, Fertagus, Carris Metropolitana/TML, Carris, Metropolitano de Lisboa, Metro do Porto, STCP, UNIR, Transtejo Soflusa, Transportes Colectivos do Barreiro, Metro Transportes do Sul, regional and island operators in the Azores and Madeira, and other municipal, intermunicipal and private operators.

For each, record whether CMR can access:
- Official scheduled timetable.
- Static GTFS, NeTEx or equivalent.
- GTFS Realtime Trip Updates.
- Vehicle Positions.
- Service Alerts.
- SIRI or another real-time API.
- Official live website/app information only.
- No reliable current source.

Also record current URLs, licence, permitted use, geographic and route coverage, update cadence, last verified date, known gaps and contact/permission status. Do not claim real-time availability without verifying the actual current feed.

Research leads already identified:
- CP has an official real-time information service on its website and app, including service status, delay alerts and platform information.
- Carris Metropolitana publishes GTFS and an open API with network, planned schedules, service alerts and equipment data. Its public coverage page lists Service Alerts and Vehicle Positions, but does not list Trip Updates as available in that snapshot.
- Metropolitano de Lisboa publishes GTFS and an API for waiting times, stations and line status.
- The Portuguese NAP describes STePP as a source of public transport stops and routes, with planned timetable availability evolving.
- A public TML coverage page lists scheduled GTFS for CP and several operators, while showing real-time availability as TBD for many.
- Fertagus publishes an official timetable and journey-planning page. A public real-time API has not yet been verified.

These findings are research snapshots, not permanent guarantees. Recheck sources before integration.

## 7. Closed, abandoned and superseded places

Preserve records for former roads, abandoned facilities, closed stations/stops, disused bridges/tunnels, demolished structures, former settlements and replaced infrastructure.

Examples for research include the ex-IP5 and abandoned service stations near Guarda. Verify the exact segment/facility, historical name, location, dates, ownership and current condition before creating factual records.

Use distinct states: operational, temporarily closed, permanently closed, abandoned, demolished, converted, replaced and historical. Record effective dates and sources. An abandoned facility must never appear as an available service or open business in navigation.

Do not assume every former IP5 segment has the same current classification. Link historical road identity to current successor roads where evidence supports it.

## 8. CMR Maps and Navigation integration

Use stable IDs for places, boundaries, stations, stops, operators, routes and infrastructure. Wiki articles and map features should link to each other when mapping is authorised.

Future multimodal navigation may combine verified pedestrian access, current schedules, fresh operator predictions and alerts, transfer times, accessibility constraints, and road/pedestrian connectivity. It must expose source freshness and uncertainty. It must not route passengers to closed or abandoned facilities as operational destinations.

## 9. Spain and future countries

Portugal is the first-release scope. Spain is the next planned country after the first Portugal update, subject to a separate research and approval gate.

Before Spanish coverage begins, research its administrative hierarchy, municipalities and settlement categories, official boundaries, population/area statistics, road classifications, authorities, signage rules, transport operators, timetable and real-time feeds, languages, historical geography and licences.

Other countries follow the same process with country-specific terminology and law. Do not force Portuguese administrative or transport categories onto another country.

## 10. Approval gates

The project owner must approve the first pilot areas and operators, source hierarchy, punctuality categories and thresholds, boundary and statistical datasets, automated access to operator websites/APIs, and any transition from research to map or navigation implementation.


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

Extend the operator and service inventory to demand-responsive transport, community and municipal services, rural taxis, public school transport where published, seasonal routes, inter-island ferries and island flights. Record service areas, booking requirements, reservation windows, operating days, seasonal validity, eligibility, accessibility, fares and source freshness. Highlight service gaps and last-return limitations without inventing alternatives. Prioritise the Azores, Madeira and Porto Santo within the initial Portuguese scope. See `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.

## Mobility hubs and passenger ticket products

Model intermodal hubs and their actual entrances, platforms, bays, pickup points and accessible transfer paths. Link each service to the correct boarding location. The passenger wallet may store cards, passes and tickets, but card support and fare products must remain separate records. Verify product validity and operator coverage from official rules. Do not imply that separate tickets create a protected connection.
## Stop quality and journey-wide accessibility

Extend existing stop and station records with individually verifiable passenger facilities and conditions, including shelter, seating, lighting, weather protection, passenger information, signage, pedestrian access, accessibility, maintenance observations and bicycle facilities. Keep each attribute, source, survey date, confidence and verification status separate. A quality summary must publish its methodology and coverage, distinguish unknown from absent and must not imply official safety or accessibility certification.

Journey planning should validate accessibility across the complete chain, including origin access, footways, kerbs, crossings, station entrances, lifts, platforms, boarding vehicles, transfer paths and destination entrances. Identify each inaccessible, unavailable or unknown segment. Recalculate when a lift, path, platform, stop or vehicle becomes unavailable. Never label a complete journey accessible based on only one accessible component.

See `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md` for Stop and Station Quality Intelligence, End-to-End Accessibility Journey Assurance, Passenger Comfort Intelligence and Public Transport Reliability Observatory. Keep reliability calculations separate from official operator punctuality claims. Publish sample size, source freshness, methodology and uncertainty.

## Aviation facilities and regional air connectivity

Treat airports, aerodromes, regional airfields, heliports and other recognised aviation facilities as structured places, not merely points on a road map. Record authoritative identifiers, facility type, operator, ownership, certification or approval status, public access conditions, operating status, passenger facilities and landside connections. Include scheduled regional and inter-island air services in the multimodal service inventory where reliable operator data exists. Connect terminals to road, rail, bus, taxi/TVDE, ferry, walking, cycling, parking and accessible paths. Distinguish a passenger flight leg from a ground transport route. Prioritise mainland Portugal, the Azores, Madeira and Porto Santo. See section 38, Aviation, Aerodromes and Air Mobility Intelligence, for aerodrome infrastructure, passenger flight information, aviation data sources, ground access and strict aviation safety boundaries.

## Essential destinations and territorial context

Place records should connect to public-facing healthcare, education, social support, emergency-service locations, municipal services, libraries, markets, parks, beaches, heritage sites, employment areas and other useful destinations. Record official service identity, public entrance, opening hours, service conditions, accessibility, source and verification date where available. Keep service availability separate from building existence. Do not publish protected shelter details, personal service-user data or sensitive emergency operations. Utilities, environment, land use, hazards and aggregate demographic context follow the canonical territorial specification.

## Whole-network place and interchange coverage

Treat transport facilities as connected places within the geography they serve. Link airports, aerodromes, heliports, ports, ferry terminals, railway stations, bus and coach terminals, metro stations, mobility hubs, parking facilities and shared-mobility sites to their surrounding settlements and administrative areas. Record the pedestrian and accessible paths between modes, not only the facility's representative point.

Passenger aviation and maritime services should appear in the wider transport directory when reliable operator schedules exist. Keep flight and ferry services distinct from surface routes. Document cargo and logistics facilities where they have a public or regional mobility role, while keeping restricted operational areas separate. Compare the availability of services across mainland, rural, remote and island communities. The Portuguese aviation facility inventory is in `docs/AVIATION_COVERAGE_PLAN.md`.


## Entertainment venues and event relationships

Represent entertainment venues and temporary event locations as canonical places linked to event records, public entrances and transport access. Support concert halls, theatres, cinemas, museums, galleries, cultural centres, sports venues, festival grounds, nightlife areas and community activity locations. Link events to scheduled public-transport services, temporary service changes, road closures, pedestrian access, parking, cycling and accessible routes where authoritative data exists.

Preserve organiser, event source, licence, event dates, timezone, status, last verification and accessibility attributes. Treat event feeds as time-sensitive. Distinguish announced, scheduled, updated, postponed, cancelled, completed and unverified states when supported by evidence. Do not infer ticket availability, admission rights or live attendance from an event record.
