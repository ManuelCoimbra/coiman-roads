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

## 12. Airport and Port Companion

Extend existing travel booking, mobility hubs, indoor maps, journey disruption intelligence and journey-companion sharing with dedicated airport and port journeys. Cover commercial airports, passenger ports, ferry terminals, cruise terminals and other passenger gateways where reliable data is available.

Support:
- Flight and ferry status, schedule changes, cancellations, delays, check-in or boarding deadlines, gate/berth changes and boarding status when supplied by authorised sources.
- Terminal, concourse, check-in zone, security access, boarding gate, baggage reclaim, arrivals and departures maps where licensed and verified.
- Passenger access routes, accessible assistance points, lifts, stairs, toilets, waiting areas, lounges and transport connections.
- Journey planning from home or another origin to the correct terminal entrance, including parking, drop-off, taxi/TVDE, public transport, walking and cycling.
- Arrival pickup coordination using verified meeting points, short-stay areas and terminal-specific access rules.
- Connection planning between flights, ferries, trains, buses and local transport, with separate treatment of protected and self-transfer connections.
- Optional reminders based on user-selected services and deadlines. Do not infer a booking from location or email access.

Do not claim access to live gate, baggage, security-queue or passenger data unless an authorised source provides it. Distinguish published schedule, operational estimate and confirmed status. Do not guarantee minimum connection feasibility without the operator's rules and current conditions. Keep this as a Navigation capability, not a sixth top-level product.

## 13. Passenger Comfort Intelligence

Extend public transport occupancy and boarding-position information with optional passenger comfort information, only where operators or authorised providers publish sufficiently fresh data.

Potential fields include:
- Vehicle and carriage occupancy, crowding level and confidence.
- Available seating or designated accessible seating, where measured or officially supplied.
- Bicycle, pushchair, wheelchair and luggage capacity or restrictions.
- Onboard toilets, air conditioning, heating, power outlets, Wi-Fi and other passenger facilities.
- Vehicle accessibility, low-floor boarding and assistance availability.
- Service-specific restrictions and carriage composition.

Keep vehicle-level facts separate from predictions. Do not infer that a seat is free from a low occupancy estimate. Never promise a specific seat or space unless it is reserved and confirmed. Show source, observation time, freshness, method and uncertainty. Do not collect passenger-level device or camera data for CMR crowd estimates without explicit legal authority, privacy review and project-owner approval.

## 14. Stop and Station Quality Intelligence

Create a transparent, evidence-based quality profile for bus stops, railway stations, metro stations, ferry terminals and other passenger access points.

Record observable attributes separately, including shelter, seating, lighting, weather protection, timetable and real-time information, signage, pedestrian access, crossing safety, surface condition, cleanliness or maintenance observations, accessibility, bicycle facilities and nearby services.

A quality summary may compare completeness and verified conditions, but must:
- Publish its criteria, weights, data coverage, source dates and confidence.
- Separate missing information from a confirmed absence of a facility.
- Distinguish official inspection, operator data, field survey and user report.
- Avoid presenting a single score as an official safety, accessibility or regulatory certification.
- Allow users to inspect individual attributes and report corrections.
- Account for time-of-day and temporary closures where evidence supports it.

This extends the existing stop/station database and Mobility Observatory. It does not create a separate stop database or replace accessibility routing.

## 15. End-to-End Accessibility Journey Assurance

Extend existing accessibility preferences, mapped pedestrian links, station accessibility and mobility-hub transfer guidance into a journey-wide validation capability.

Before presenting a journey as accessible, evaluate every relevant leg and transfer, including origin access, pavement continuity, kerbs, crossings, gradients, steps, lifts, ramps, station entrances, platforms, boarding vehicle, interchange paths, destination entrance and any required assistance.

For each segment, distinguish:
- Confirmed accessible.
- Confirmed inaccessible for the selected requirement.
- Accessibility information incomplete.
- Temporarily unavailable, such as a lift outage.
- User-reported or awaiting verification.

Allow user-selected requirements without inferring disability or medical information. Show the exact broken or uncertain link and a practical alternative where verified. Recalculate when a lift, platform, stop, vehicle or path becomes unavailable. Never label an entire journey accessible based on only one accessible station or vehicle. Do not guarantee accessibility where data is incomplete.

## 16. Roadside Assistance and Recovery

Add an optional roadside assistance workflow for breakdowns, punctures, battery failure, towing, recovery, lockout, fuel delivery and repair support.

Map verified assistance providers, service areas, opening hours, supported vehicle types, service capabilities, contact methods, estimated response times where supplied, prices or quote requirements and coverage conditions. Allow a user to request help through an authorised provider integration or contact the provider directly.

Support safe location sharing for the specific assistance request, vehicle details selected by the user, a reference number and status updates when the provider supplies them. Clearly distinguish a provider listing, an availability estimate and an accepted dispatch. Do not promise a response time or service availability without provider confirmation. Do not delay emergency services when there is immediate danger. Protect location and vehicle information and delete request data under an approved retention policy.

## 17. Specialist Private Vehicle Navigation

Extend passenger-car profiles and commercial/freight routing to specialist private and recreational vehicles, including motorcycles, caravans, motorhomes, cars towing trailers, campervans and other approved vehicle classes.

Capture only relevant, user-confirmed attributes, such as total height, width, length, gross and axle weight, trailer dimensions, number of axles, fuel/energy, turning characteristics where known, emissions class and restrictions applicable to the vehicle.

Routing and destination guidance should consider verified:
- Height, width, length, weight and axle restrictions.
- Trailer and combination-vehicle restrictions.
- Road gradients, sharp bends, narrow roads, passing opportunities and turning space.
- Low-emission and access zones, toll classification and time restrictions.
- Suitable parking, campsites, motorhome service points, waste disposal, water, charging and overnight restrictions.
- Motorcycle-specific road restrictions, parking and surface hazards where authoritative data exists.

Do not infer a vehicle's dimensions or legal category from its model name alone. Do not mark a route suitable when a critical restriction or vehicle attribute is unknown. Keep this distinct from professional freight compliance and require jurisdiction-specific legal research.

## 18. Advanced Electric Vehicle Journey Intelligence

Extend current EV cost estimates, charging discovery, vehicle profiles and charging reservations with a vehicle-specific energy and charging model.

Where reliable data exists, support:
- Predicted battery state of charge at arrival and after each charging stop.
- Charging duration estimates using vehicle charging curves, battery temperature and charger power limits.
- Connector, power, payment, access and vehicle compatibility.
- Charging-network reliability, live connector state, queue or occupancy estimates and recent failure reports.
- Charging stop selection based on detour, total journey time, price, reliability, amenities and backup options.
- Battery preconditioning guidance only for vehicles and integrations that officially support it.
- Arrival reserve preferences set by the user, with uncertainty ranges.

Separate manufacturer specifications, independent measurements, user-calibrated data and modelled estimates. Do not assume a charger is operational from a static listing. Do not promise a battery percentage or charging duration as certain. Unknown charger status, price or queue must remain unknown. Do not remotely control a vehicle or charger without a separately approved and authorised integration.

## 19. Kerbside and Curbside Management Intelligence

Extend parking, loading, drop-off and pickup mapping to the full kerbside environment. Represent regulated kerb segments and individual bays where supported, including loading zones, short-stay parking, resident and permit areas, taxi ranks, TVDE pickup/drop-off, accessible bays, bus stops, cycle lanes, delivery areas, school drop-off zones and temporary restrictions.

For each rule, capture geometry, side of road, permitted user or vehicle category, days, hours, maximum duration, payment or permit requirement, enforcement status where lawfully publishable, effective dates, source and verification. Support temporary event rules, works and emergency restrictions.

Navigation should guide to a legal access point and explain the applicable restriction. Do not infer that an empty kerb is legal parking. Keep a mapped space separate from live availability. Do not provide enforcement evasion advice. Research municipal rules individually and do not assume one municipality's kerbside policy applies elsewhere.

## 20. Event Mobility

Provide journey planning for concerts, festivals, sports fixtures, fairs, demonstrations and other major events when reliable event and authority information is available.

Combine event venue entrances, ticket-holder access rules where published, temporary road closures, pedestrian zones, public transport service changes, extra services, crowd-management restrictions, parking, park-and-ride, bicycle access, taxi/TVDE pickup and post-event departure options.

Support event-specific arrival windows, alternative access points and return planning. Show the source and validity of temporary arrangements. Distinguish confirmed authority/operator plans from forecasts and user reports. Do not infer attendance, crowd density or access entitlement. Do not route through restricted event zones or encourage entry into closed areas. Keep event data linked to existing maps, disruption intelligence and journey planning.

## 21. Network Operations Intelligence

Define an optional professional workspace for participating road authorities, infrastructure operators, public transport operators and mobility service providers.

Potential functions include a shared operational map, incident and work-zone overview, affected-network analysis, service disruption correlation, planned maintenance coordination, asset status, incoming public reports, response ownership, update history and authorised public-information publication.

Apply organisation-specific roles, least-privilege access, audit logs, data ownership, approval workflows and separation between public and restricted operational information. Show provenance and confidence for every incoming report. AI may classify, correlate and draft summaries, but a responsible operator must approve operational decisions and public notices.

Do not imply that CMR controls traffic signals, barriers, vehicles, infrastructure or emergency dispatch. Do not expose sensitive infrastructure, security or personal information. This capability requires partner agreements, security assessment, operational liability review and project-owner approval.

## 22. Urban Mobility and Essential-Services Explorer

Extend the Mobility Observatory's aggregate analysis with a traveller-facing explorer for access to essential destinations.

Allow users and planners to compare how areas connect to hospitals, health centres, schools, universities, workplaces, shops, public services, parks and other selected destinations by walking, cycling, public transport, driving and multimodal journeys.

Show travel-time bands, service frequency, transfer requirements, walking access, accessibility limitations, time-of-day differences and data confidence. Allow comparison between neighbourhoods, municipalities and rural/island areas. Make clear whether results are modelled, timetable-based or live.

Do not turn aggregate access analysis into a personal risk or socioeconomic score. Do not infer a user's sensitive characteristics. Avoid ranking communities without published methodology and context. This is a new view over shared CMR geography, routing and transport data, not a new independent map database.

## 23. Emergency Mode

Provide a low-distraction emergency interface for a user who reports or encounters a breakdown, collision, medical emergency, fire, dangerous obstruction or other urgent situation.

Offer the correct emergency contact for the jurisdiction, a concise location description and coordinates where available, nearby verified emergency access points, relevant road access information and a structured summary the user may choose to communicate. Support emergency roadside assistance separately from emergency services.

Research authorised eCall integration and applicable EU and national requirements. CMR must not replace emergency call centres, dispatch systems or professional emergency advice. Never delay a call while collecting information. Do not automatically contact emergency services, share location or transmit personal/vehicle data without a legally authorised mechanism or explicit user action. Keep the interface accessible, simple and usable without reading long text while driving.

## 24. Roadside Services Directory

Create a consistent discovery view over verified roadside and journey services already represented in CMR Maps and Wiki. Include motorway service areas, rest areas, toilets, accessible toilets, restaurants, cafés, hotels, repair shops, tyre centres, pharmacies, drinking water, showers, picnic areas, waste disposal, motorhome services, fuel and charging.

Record service entrance and exit, direction of access, opening hours, facilities, vehicle restrictions, accessibility, prices where available, operator, source, last verification and confidence. Distinguish a facility listed in a directory from a service currently open or available. Allow filtering by vehicle, journey mode and user-selected needs. Link every listing to its underlying map entity and relevant Wiki article. Do not create duplicate POI records or claim real-time availability without a current authorised source.

## 25. Public Transport Reliability Observatory

Extend the general Mobility Observatory with a dedicated, auditable analysis of public transport service reliability.

Where timestamped and sufficiently complete data exists, calculate and compare:
- Scheduled versus observed and predicted arrival/departure performance.
- Cancellation, short-running and skipped-stop rates.
- Delay distributions and recovery patterns.
- Missed-connection risk using actual transfer paths and applicable connection rules.
- Reliability by operator, route, line, trip, station, stop, municipality, time of day and reporting period.
- Service coverage, first/last service gaps and disruption frequency.
- Data completeness, feed freshness and observation coverage.

Use each operator's published punctuality definition where available. Otherwise label CMR's calculation as an independent methodology and publish its thresholds. Do not compare operators using incompatible definitions or incomplete samples without qualification. Separate scheduled, predicted and observed events. Publish methodology, source, sample size, period, uncertainty and known bias. Do not expose passenger-level travel histories or present an analytical indicator as an official operator performance rating.

## 26. Extensions to Existing Infrastructure Monitor

Infrastructure Lifecycle is an extension of the existing CMR Infrastructure Monitor, not a separate product or duplicate database. Where public, licensed or partner-authorised records exist, link an asset's lifecycle stages:
- Planning and project proposal.
- Environmental and statutory assessment.
- Procurement and contract milestones.
- Construction start, progress and completion.
- Commissioning and opening to traffic/passengers.
- Inspection, maintenance, rehabilitation and major modification.
- Temporary closure, permanent closure and decommissioning.

Record responsible authority, contractor or operator only where documented, project and asset identifiers, milestone dates, source, status, scope and confidence. Keep proposed and unbuilt works in CMR What If? until the normal operational verification process confirms completion and opening. Do not infer structural condition, compliance, project cost or contractor performance from incomplete public records. Preserve historical asset states and link them to CMR Those Old Times where relevant.

## Cross-feature overlap and data boundaries

These additions reuse existing CMR capabilities:
- Airport and Port Companion extends booking, mobility hubs, indoor maps, disruption intelligence and journey sharing.
- Passenger Comfort Intelligence extends authorised occupancy and vehicle information.
- Stop Quality Intelligence extends the existing stop/station records and Mobility Observatory.
- Accessibility Journey Assurance extends existing accessibility mapping and routing.
- Specialist Private Vehicle Navigation extends vehicle profiles and professional freight routing without replacing either.
- Advanced EV Intelligence extends vehicle energy modelling and charging reservations.
- Kerbside Intelligence extends parking and curb access mapping.
- Event Mobility extends disruption intelligence, temporary restrictions and destination access.
- Infrastructure Lifecycle extends Infrastructure Monitor and What If? with a controlled transition to verified operational assets.
- Roadside Services Directory reuses existing map entities and Wiki articles.
- Public Transport Reliability Observatory is a domain-specific analytical view within the Mobility Observatory.

All capabilities remain concept-stage. Data access, partner agreements, safety, privacy, accessibility, legal duties, licences, costs and operating responsibilities require review and project-owner approval before implementation.

### Approval and implementation boundaries

All capabilities in this document remain concept-stage proposals. This document does not authorise production integrations, ticket purchases, payments, reservations, identity verification, background tracking, personal data collection or legal claim submission.

Before implementation, the project owner must approve feature scope, data providers, licences, operator agreements, payment architecture, privacy design, security controls, legal review, accessibility, support responsibilities and operating costs. Research official sources and technical interfaces first. Do not scrape protected services or bypass access controls.
