# Additional Mobility Services Specification: Part 5

## 38. Aviation, Aerodromes and Air Mobility Intelligence

### 38.1 Scope and entity coverage

Treat aviation as a first-class transport and infrastructure domain within the existing CMR portfolio. Cover public commercial airports, regional and domestic airports, civil aerodromes, general-aviation airfields, ultralight landing strips, heliports, hospital and emergency-service helipads where publication is appropriate, seaplane facilities, glider and parachuting sites, and other legally recognised aviation facilities. Record military, private, restricted, temporarily unavailable, closed and historical facilities only at a level permitted by authoritative public sources and applicable security restrictions. Do not imply that a mapped facility is open to the public, accepts a particular aircraft, or is available for landing.

Distinguish airport, aerodrome, airfield, heliport, helipad, seaplane base, runway, landing strip, terminal, operator, owner, air navigation service provider and aviation service provider. Preserve each authority's legal classification and certification status rather than normalising different categories into an inaccurate generic airport label. Include facilities in mainland Portugal, the Azores, Madeira and Porto Santo from the first geographic scope.

### 38.2 Aerodrome and aviation infrastructure mapping

CMR Maps and the shared data foundation should support, where licensed and verified:
- Aerodrome reference point, official name, identifiers, location, elevation, operator, owner, operational status, opening hours and published access conditions.
- Runways and landing areas, including published designation, geometry, orientation, dimensions, surface, declared distances, lighting, operational status and effective dates.
- Taxiways, aprons, stands, hangars, terminals, parking areas, passenger and cargo facilities, fuel facilities, maintenance facilities and other publicly documented infrastructure.
- Passenger terminal areas, check-in, security, gates, baggage reclaim, arrivals, departures, public entrances, accessible routes and public facilities.
- Landside road access, public transport, pedestrian and cycle links, taxi/TVDE ranks, car rental, parking, drop-off and pick-up zones, charging, shuttle services and freight access.
- Heliport landing areas and published access facilities, with the same strict status, access and source controls.
- Publicly documented aviation-related land-use restrictions and safeguarding zones only where legally reusable and suitable for public display.

Keep airside, landside, restricted and public-access geometries separate. Preserve indoor levels, gates and terminal paths without implying access through security boundaries. Do not publish sensitive security layouts, access-control weaknesses, restricted operational procedures or non-public military infrastructure. Do not infer runway suitability, aircraft performance limits, obstacle clearance or landing permission from map geometry.

### 38.3 Passenger flight and airport information

Extend Airport and Port Companion, Travel Booking and Ticketing, Mobility Hubs, Journey Companion and disruption intelligence to support:
- Scheduled passenger and cargo services where relevant, route endpoints, operating calendars, carrier and service identifiers.
- Flight status, schedule changes, cancellations, delays, diversions, check-in and boarding deadlines, terminal and gate changes, baggage information and arrival status only when supplied by authorised, sufficiently fresh sources.
- Connections between flights and rail, coach, bus, ferry, taxi/TVDE, rental vehicles, walking and cycling.
- Protected connections versus self-transfers, separate tickets, minimum connection rules, baggage re-check requirements and terminal changes where authoritative information exists.
- Passenger assistance, accessibility services, special assistance meeting points and airline or airport contact channels.
- Airport-specific booking, parking, drop-off, pick-up, lounge, baggage and other services where the provider permits display or integration.

A timetable is not a confirmed booking. A predicted arrival is not an observed arrival. A gate, stand, baggage belt or boarding status must remain unknown when no authorised current source supplies it. Do not infer a user's flight or booking from location, messages or email. Never promise that a connection is feasible without current operator rules and conditions.

### 38.4 Aviation operations, airspace and safety boundaries

Store links and metadata for official aeronautical information, including AIP/eAIP, AIP amendments, AIP supplements, AIC, eVFR publications, NOTAM and pre-flight information bulletins, only under the applicable access and reuse terms. Use these sources to explain public-facing airport status or published restrictions where suitable. Preserve publication, effective, expiry, retrieval and supersession times.

CMR's consumer road and multimodal navigation is not a pilot navigation, flight-planning, dispatch, air traffic control or aircraft performance system. Do not generate flight paths, recommend altitudes, provide approach/departure instructions, assess obstacle clearance, replace an official briefing, interpret NOTAM as operational authorisation or imply that a route is safe to fly. Link users to the responsible aviation authority or provider for operational decisions. Do not expose live aircraft positions or sensitive operational data without explicit legal authority, provider permission and a reviewed safety case.

### 38.5 Aviation disruption and weather

Extend Live Disruption Intelligence to authorised passenger-facing aviation information: cancellations, delays, diversions, airport closure, runway or terminal closure where publicly confirmed, ground access disruption, strikes, severe weather impacts, volcanic ash notices where relevant, and transport connection failures. Distinguish airport/operator confirmation, airline updates, authority notices, news and user reports. A road closure near an airport must affect ground access routing, while an airport or flight disruption must affect the passenger's full itinerary.

Do not convert aviation weather, NOTAM or operational notices into pilot safety advice. Do not predict a flight cancellation as a fact. Keep forecast impact, operator-confirmed status and actual observed status separate.

### 38.6 Aviation within the CMR product portfolio

- CMR Wiki: sourced articles for airports, aerodromes, heliports, operators, airlines, regional air links, facilities, history and public access rules.
- CMR Maps: aerodrome footprints and approved public-facing infrastructure layers, plus connected landside access and terminal maps.
- CMR Navigation: ground journeys to the correct terminal, entrance, parking, check-in area, pickup point or public transport connection. Flight legs may appear as scheduled intermodal services, not as road-network edges or pilot flight paths.
- CMR What If?: proposed, cancelled, delayed, modified or never-built airports, runways, terminals, heliports and air links, kept separate from operational infrastructure.
- CMR Those Old Times: dated historical airports, airfields, runways, airlines, routes, terminal changes and abandoned aviation infrastructure. Historical facilities never enter current routing.
- Journey Simulator: compare airport access modes, departure times, transfer buffers, fares, parking and hypothetical flight or ground disruption scenarios. Clearly label assumptions.
- Mobility Observatory: aggregate regional air connectivity, island access, airport ground connectivity, accessibility and service frequency, with methodology and uncertainty.
- Infrastructure Monitor: authorised condition, maintenance and lifecycle records for aviation assets, without implying certification or airworthiness.
- Accessibility Journey Assurance: assess the complete path from public transport or parking through terminal entrances and passenger facilities, marking unknown or unverified links.
- Student Mode, Travel Memory, Shared Journey Coordination and Journey Companion: support relevant airport trips, schedules, personal records and pickup coordination using existing consent and privacy controls.
- Transport Wallet, Mobility Accounts and Travel Booking: link supported airline, airport, parking, lounge, access and ticket products only through authorised providers. Keep airline ticketing separate from airport access credentials and ground transport passes.
- Emergency Mode and Emergency and Evacuation Planner: use public airport access and official public emergency information only. Never expose restricted response layouts or replace airport emergency procedures.
- Open Ecosystem: expose aviation records and APIs only where the underlying source licence, security classification and provider terms allow it.

### 38.7 Data sources and Portugal research priorities

For Portugal, start with the facility register and research workflow in `docs/AVIATION_COVERAGE_PLAN.md`, then verify every record against current authority and operator data.
- ANAC for aerodrome and heliport certification, approvals, ultralight strips, regulated operators and published aviation requirements.
- NAV Portugal AIS for eAIP, amendments, supplements, AIC, eVFR, NOTAM-related services, aeronautical charts and official aerodrome information.
- ANA Aeroportos de Portugal and the relevant regional or local airport operators for passenger terminals, facilities, access, parking and airport services.
- Airlines and authorised flight-information providers for schedules, live flight status, check-in, gate and baggage information.
- Municipalities, regional governments, hospital entities and other facility operators for public aerodromes and helipads, subject to publication and access restrictions.
- EASA and EUROCONTROL for applicable European aerodrome rules, data standards and aeronautical information frameworks.

NAV Portugal's eAIP/eVFR publications are authoritative research sources, but the eAIP states that copying or redistribution requires prior agreement. Do not reproduce protected facility tables, aeronautical charts, airport plans or detailed entries in CMR's public repository without written permission or an applicable licence. Use `docs/AVIATION_COVERAGE_PLAN.md` for the facility research workflow. Do not assume that public web access grants permission to bulk-copy, redistribute or commercially reuse AIP charts, airport plans, flight feeds or other protected datasets. Assess each source's licence, terms, update cycle, API availability, attribution and permitted use. Maintain a source register by dataset and facility type.

### 38.8 Ownership, validation and implementation boundaries

The shared data foundation owns canonical aviation facility and infrastructure identities. CMR Maps owns public-facing spatial representation. CMR Wiki owns explanatory articles. Airport and Port Companion owns passenger airport journeys and terminal experience. Travel Booking owns booking workflows. Live Disruption Intelligence owns incident lifecycle and provenance. Those Old Times and What If? own historical and hypothetical states respectively.

Do not create a separate aviation map, duplicate airport companion, duplicate flight status engine or separate passenger booking system. Connect aviation to existing systems through stable identifiers and explicit relationships. Keep flight services distinct from road, rail, ferry and walking network edges.

All aviation data requires source, licence, authority, publication time, effective period, last verification, confidence, access classification and review history. Unknown or stale data must remain unknown or stale. Implementation, flight-feed integration, airport indoor mapping, licensed chart use, account linking and live data collection require separate project-owner approval, provider permission, legal, privacy, security and safety review.

### Approval and implementation boundaries

The aviation capabilities described in this section are approved by the project owner at concept and requirements level. This approval does not authorise implementation, production integrations, ticket purchases, payments, reservations, identity verification, background tracking, personal data collection, legal claim submission or public releases.

Implementation requires its own approved scope and review of data providers, licences, operator agreements, payment architecture, privacy design, security controls, legal requirements, accessibility, support responsibilities and operating costs. Research official sources and technical interfaces first. Do not scrape protected services or bypass access controls.

### 38.9 Whole-system aviation integration

Aviation must connect to the wider mobility ecosystem rather than operate as an isolated airport directory. Link facilities and passenger services to regional geography, roads, public transport, rail, ferries, ports, parking, walking, cycling, taxis, rental vehicles, logistics, healthcare, education, tourism, employment and emergency-service access. Support door-to-door comparisons that account for access time, check-in and boarding deadlines, transfer time, baggage collection, ticket protection, accessibility, fare conditions and disruption risk where authoritative information exists.

Cover passenger aviation, general aviation, air cargo, medical and emergency aviation, firefighting and other specialist services at the appropriate public-information level. Keep service availability, facility permission and operational status distinct. Air cargo records may connect airports to freight terminals, logistics parks, ports, rail freight and road corridors. Emergency and specialist facilities must not expose sensitive readiness, deployment patterns or restricted operational detail.

Treat uncrewed aircraft systems as a separate related domain. CMR may document official UAS geographical zones, public restrictions, designated facilities and links to competent authorities. It must not provide drone flight planning, operational clearance calculations or routes through controlled airspace.

The Portuguese facility baseline is maintained in `docs/AVIATION_COVERAGE_PLAN.md`. Its published eAIP index is a starting point for reconciliation, not proof that every listed facility is public, operational or available for landing.


## 39. Environmental exposure and active-travel extensions

Extend Environmental Journey Intelligence and existing mode-specific navigation with optional air-quality, environmental-noise and pedestrian-thermal-comfort information. Use the canonical environmental definitions and evidence rules in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Keep measured observations, official forecasts, modelled exposure and generic estimates distinct. Environmental preferences must not override legal access, accessibility or safety constraints.

For cycling, extend Cycling Navigation and the shared network model with a transparent network-quality assessment. Relevant attributes may include physical separation, lane or path width, surface, gradient, traffic speed and volume where reliable, junction complexity, crossing provision, continuity, lighting and verified hazards. Publish the scoring method, input coverage, date and uncertainty. A modelled traffic-stress or quality score is not an official safety certification. Missing attributes must remain unknown rather than being scored as confirmed poor or good.

For school travel, represent school-street boundaries, access points, operating calendars, restricted modes, authorised exemptions, drop-off and pickup arrangements, temporary closures and active-travel approaches. Every restriction must carry its legal or authority source, effective dates, days, time windows, exceptions, last verification and responsible authority. Do not infer that a school street operates whenever a school is open. Do not expose student identities, individual travel patterns or inferred attendance.

Extend Mobility Hubs and Shared Journey Coordination with shared-micromobility operator and feed intelligence. Research GBFS feeds for current vehicle and station availability, service areas, vehicle types, pricing and operator status. Track feed freshness, schema/version, geographic coverage and feed-health history. GBFS availability is a current-state snapshot, not a historical trip or maintenance record. Use MDS or other restricted operational data only under explicit authority and agreement. A publicly reachable feed does not automatically grant unrestricted reuse rights.

Extend Commercial and Freight Navigation with urban consolidation and last-mile transfer information. Where verified, represent consolidation centres, urban logistics facilities, parcel hubs, cargo-bike transfer points, delivery catchments, loading facilities and their operating restrictions. Distinguish an operating facility from a proposed, pilot, closed or historical project. Do not infer current capacity, public access or service availability from a project announcement. Reuse Mobility Hubs, Kerbside Management and the territorial facility model.

Extend the Public Transport Reliability Observatory to ferry and maritime passenger services. Apply the same schedule, prediction, observation, cancellation, punctuality and reliability definitions used for other modes. Record operator, route, terminal, sailing/trip identifier, service date, scheduled and actual departure/arrival, cancellation reason where officially supplied, source and verification state. Compare seasonal and route-level performance only when historical samples are adequate. A published GTFS timetable is scheduled service information, not proof of live vessel position or current operation. Research mainland, Azores and Madeira operators separately.

