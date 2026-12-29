# Additional Mobility Services Specification: Part 5

## Additional mobility services and passenger tools

This specification consolidates new capabilities that were checked against the existing repository. It extends current journey costing, public transport, disruption intelligence, shared journey planning and parking requirements. It does not create additional top-level CMR products.

### Existing capability boundaries

The repository already requires:
- Fare comparison across single tickets, return tickets, passes, multi-operator products, 24-hour tickets, fare caps and integrated fares where supported.
- Student fare discounts only when eligibility is verified.
- Saved multi-stop journeys, conditional variants and shared routes or collaborative trip planning.
- Parking and charging locations, access details and tariffs.
- Public transport operator, route, timetable, station, stop, platform, disruption and accessibility data.
- Cross-border continuity as a future consideration.

The additions below must extend these capabilities rather than duplicate them. Shared journey coordination adds multi-person coordination from different origins; it does not replace saved routes or community route sharing. Parking and charging reservations add transactional booking, which is not implied by mapping availability or tariffs.

### 1. Transport Pass, Card and Ticket Wallet

CMR Navigation should provide an optional passenger wallet for transport cards, passes, subscriptions, stored-value products, prepaid journeys, single tickets, return tickets, day tickets, reservations and supplements.

The wallet must distinguish:
- The physical or digital support, such as a contactless card, smart card, app account, barcode, QR code or paper ticket.
- The fare product stored on or associated with that support.
- The passenger profile or eligibility category attached to the product.
- The operator, network, zones, routes, modes, dates and times for which the product is valid.
- The validation method and any required check-in/check-out action.

Users should be able to add products manually, scan or import supported ticket files, and connect official operator accounts only where an authorised integration exists. Do not claim that CMR can read, write, top up, emulate or validate a physical smart card unless the operator and card technology explicitly permit it.

Support Navegante as an initial researched example, including personalised and occasional cards, municipal and metropolitan passes, prepaid/zapping balances, stored tickets and multiple products on one card. Extend the data model to other Portuguese and international schemes, including Andante, CP cards and passes, regional and island passes, operator-specific cards, ferry products and future interoperable systems. Do not assume that these products are technically interchangeable.

For each stored product, record its issuer, product identifier, support identifier where appropriate, passenger category, coverage area, valid operators and modes, zones, validity start/end, calendar or rolling validity, remaining journeys or balance where officially accessible, transfer rules, supplements, restrictions, activation state, validation requirements, source and last verification.

Show users whether a product covers a proposed journey, which segments are covered, where an extra ticket or supplement is required, and whether a different fare product would be cheaper. Account for the user's existing passes before recommending new purchases. Do not count an expired, inactive, unverified or incompatible product as valid coverage.

Where official data and permissions allow, provide purchase, renewal, top-up, ticket retrieval or account linking through the operator's own authorised integration. Otherwise provide clear external purchase instructions and links, without pretending to complete a transaction. Preserve operator terms, payment security and consumer protections.

Ticket display must work offline after secure retrieval where the issuer permits it. Protect QR codes, barcodes, account identifiers and personal data. Prevent screenshots or cached copies from being presented as valid if the issuer uses dynamic credentials. Do not promise offline validity unless the issuer confirms it. Provide expiry reminders and low-balance alerts only when the relevant data is reliable and the user enables them.

Personalised cards and concession products are personal and non-transferable where their rules say so. Never encourage sharing or misuse. Do not infer age, disability, student status, residency or discount eligibility. Store only the minimum identity or eligibility information required, preferably as a user-confirmed eligibility state rather than copies of identity documents.

### 2. Travel Booking and Ticketing

Research authorised booking integrations for rail, bus, coach, ferry, flight and other passenger services. Support itinerary search, fare and availability comparison, booking hand-off or in-app booking where contracted, reservation references, tickets, changes, cancellations, refunds and disruption handling.

Distinguish itinerary planning from confirmed inventory. A route result is not a reservation. A fare estimate is not a quote. A booking is confirmed only after the provider confirms it. Display provider, fare conditions, baggage/bicycle rules, seat or berth assignment, change/refund restrictions, fees, payment currency and ticket delivery method.

Support through-ticketing and combined itineraries only where operators or authorised distributors recognise the combination and specify connection protection. Never imply that separate tickets form a protected connection. Preserve operator-specific terms and passenger rights.

Do not store payment card details directly unless a separately approved compliant payment architecture exists. Prefer tokenised payment providers and operator-hosted checkout. Booking, payment, refunds and account integrations require legal, security, privacy, licensing and operational approval.

### 3. Passenger Rights Assistant

Provide source-backed guidance for passenger rights and disruption remedies across public transport modes and relevant jurisdictions. Help users identify potentially applicable rights, deadlines, refund or compensation routes, required evidence and the responsible operator or authority.

Allow users to save relevant ticket or booking references, disruption notices, receipts and correspondence voluntarily. Generate a draft claim or complaint using verified journey facts and the applicable rules. Clearly distinguish confirmed legal provisions, operator policy, potential eligibility and unresolved interpretation.

Never guarantee compensation, submit a claim without user approval, invent a delay or cause, or present legal advice as a binding determination. Record the jurisdiction, mode, operator, date of travel, applicable rule version, source and last verification. Escalate ambiguous or disputed cases to the operator or an appropriate qualified source.

### 4. Rural, Remote and Island Mobility

Extend public transport coverage beyond conventional fixed-route services. Research demand-responsive transport, community and municipal services, rural taxis, school transport where public information is available, community shuttles, seasonal services, inter-island ferries, island flights and mainland connections.

Represent booking requirements, reservation windows, service areas, operating days, seasonal calendars, minimum notice, eligibility, accessibility, luggage rules, fares, capacity limitations and service reliability. Distinguish public services from private or community services and show whether booking is mandatory.

Highlight places with limited service, long gaps, no evening return, seasonal suspension or weak first/last-mile connections. Suggest realistic alternatives without inventing a service or assuming a taxi is available. Include ferry and flight timetable changes, weather-related disruption and missed-connection implications where reliable sources exist.

Prioritise the Azores, Madeira and Porto Santo in the initial Portuguese research because island connectivity is part of the first geographical scope. Include rural mainland Portugal and remote settlements. Each operator and municipality requires separate source and service-coverage research.

### 5. Commercial and Freight Navigation

Research a separate professional routing profile for vans, delivery vehicles, buses and heavy goods vehicles. Capture vehicle dimensions, gross and axle weights, height, width, length, hazardous-goods classification where relevant, emissions class and other legally required vehicle attributes.

Routing must account for verified weight, height, width, length, axle, bridge, tunnel, dangerous-goods, environmental-zone, time-of-day, delivery-window and access restrictions. Include loading bays, delivery entrances, unloading rules, truck parking, rest facilities and legally required driver-rest planning where authoritative data and applicable law permit.

Do not assume that a road suitable for a passenger car is suitable for a lorry. Do not infer restriction exemptions. If a required vehicle attribute or restriction is unknown, identify the uncertainty and avoid presenting the route as confirmed suitable. Keep professional routing separate from ordinary passenger-car defaults. Obtain legal and industry review before operational use.

### 6. Mobility Hubs

Create structured records for interchanges and mobility hubs that combine multiple transport modes or services. A hub may include rail, metro, bus, coach, ferry, taxi/TVDE, car sharing, bike sharing, micromobility, parking, EV charging and pedestrian/cycle connections.

Map the hub's entrances, exits, boarding areas, transfer paths, facilities, accessibility, operating hours, service operators and internal levels. Link every service to its actual stop, platform, bay or pickup point. Show transfer time using mapped paths, not straight-line distance.

Where authorised live feeds exist, show shared vehicle availability, bicycle/scooter availability, car-share availability, parking occupancy, charging availability and service disruptions with timestamps. Distinguish a listed service from a currently available vehicle or space. Recommend hubs based on the complete journey, transfer reliability, accessibility, cost and walking distance.

### 7. Environmental Journey Intelligence

Offer optional estimates of journey emissions and energy use. Compare modes and route alternatives using transparent assumptions for vehicle type, fuel or electricity source, occupancy, distance, operating conditions and passenger count.

Distinguish direct vehicle emissions, electricity-related emissions and broader lifecycle estimates. Do not combine incompatible accounting boundaries. Show whether values are measured, operator-published, modelled or estimated from generic factors. Publish methodology, factor source, reference year, uncertainty and data coverage.

Allow per-journey, per-person and return-trip comparisons where supported. Do not label an option as environmentally best when key inputs are missing. Environmental estimates must not override safety, accessibility or legal restrictions.

### 8. Shared Journey Coordination

Extend existing saved journeys and collaborative route planning with a private multi-person coordination workspace. Participants may contribute different origins, destinations, arrival deadlines, transport modes, pickup points and optional stops. CMR may compare meeting points, shared legs, staggered departures and pickup sequences.

Support invitations and access controls, participant approval, itinerary versions, agreed changes, shared ETA and optional expense splitting. Clearly identify who can see each location, destination and journey detail. A participant must be able to leave or revoke access.

Do not expose a participant's live location by default. Use manually shared locations or short-lived live sharing with explicit consent and expiry. Do not infer relationships or passenger identity. Keep group coordination separate from public community posts and public route reviews.

### 9. Parking and Charging Reservations

Extend existing parking and charging maps with reservations only where the operator provides an authorised booking service. Support search, availability, compatible vehicle/connector, access restrictions, price, booking window, duration, payment, confirmation, cancellation, refunds and entry instructions.

For charging, distinguish a reservable charging session from a live connector status and from an estimated availability prediction. For parking, distinguish a guaranteed reserved space from general occupancy information. Show the operator's cancellation and no-show rules.

Do not claim a space or charger is reserved until the operator confirms the transaction. Route users to the correct entrance and, where supplied by the operator, the reserved area or bay. Do not invent bay-level availability. Payment and reservation integrations require separate approval.

### 10. Cross-Border Travel Intelligence

When international coverage is approved, provide jurisdiction-specific travel requirements for each country and each mode. Research speed limits, road rules, toll systems, electronic toll registration, environmental zones, vehicle equipment, winter requirements, vehicle restrictions, public transport fares and passes, ticketing, emergency numbers, ferry and rail connections, currencies and relevant border or customs requirements.

Show the country and jurisdiction to which each rule applies, its effective date, official source and last verification. Distinguish national rules from regional or municipal rules. Do not assume Portuguese rules apply in Spain or any later country. Highlight cross-border toll and ticket compatibility, roaming or payment constraints where verified. Legal requirements must be checked against current official sources before being shown as current.

### 11. Journey Companion and Pickup Coordination

Provide an optional companion view for people travelling together or waiting for a passenger. The traveller can share a selected journey, ETA, arrival status, pickup point and relevant disruption information with chosen recipients.

Support one-time links or authenticated invitations with clear permissions, expiry and revocation. Allow the traveller to share ETA without sharing continuous location. Provide pickup coordination for stations, airports, campuses, hospitals and other mapped destinations, using verified entrances and pickup zones.

Do not make journey sharing public by default. Do not expose a full journey history or passenger details on shared vehicle displays. Live location sharing requires a separate explicit action, a visible active state and automatic expiry.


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

All capabilities currently documented in CMR are approved by the project owner at concept and requirements level. This approval does not authorise implementation, production integrations, ticket purchases, payments, reservations, identity verification, background tracking, personal data collection, legal claim submission or public releases.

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

