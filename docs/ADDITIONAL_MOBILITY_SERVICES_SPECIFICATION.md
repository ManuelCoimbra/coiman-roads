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
- Flight and ferry status, schedule changes, cancellations, delays, check-in or boarding deadlines, gate/berth changes and boarding status when supplied by authorised sources. Apply the full aviation facility taxonomy, data provenance, access controls and safety boundaries in section 38.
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

Use `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md` as the canonical source for destination categories and cross-sector data boundaries. Extend the explorer beyond transport-only points to public-facing healthcare, education, civic services, social support, shops, workplaces, parks, cultural venues, utilities at safe public levels and other essential destinations. Compare access without inferring personal eligibility, health status or socioeconomic characteristics.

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

## 27. Mobility Policy Simulator

Extend CMR Journey Simulator and Mobility Observatory with evidence-based evaluation of proposed mobility policies. This is a policy-analysis capability, not a separate product or a traffic-control system.

Allow authorised analysts to define and compare scenarios such as:
- Changes to public transport frequency, operating hours, routes or fares.
- Parking tariffs, parking supply, loading rules and kerbside allocation.
- Toll changes, road pricing, low-emission zones and access restrictions.
- Pedestrianisation, cycle infrastructure, crossings, speed environments and junction changes.
- New transport services, service reductions, interchange improvements and mobility-hub proposals.

For each scenario, record the baseline date, geography, affected population and network, policy assumptions, implementation period, data sources, model version and uncertainty. Evaluate relevant outcomes such as journey time and reliability, access to essential services, public transport demand, transfers, traffic redistribution, accessibility, emissions, safety indicators and distributional effects across urban, rural and island communities.

Separate observed baseline data, modelled outputs, policy assumptions and hypothetical outcomes. Provide sensitivity analysis and alternative assumptions. Do not present model outputs as forecasts with certainty, claim causal effects without a defensible method, or publish individual travel histories. Compare scenarios with the same baseline and disclose missing data and model limitations.

This capability extends Journey Simulator, Mobility Observatory, Mobility Digital Twin and Environmental Journey Intelligence. It must reuse their models and avoid creating a parallel simulation engine.

## 28. Public Works Coordination

Extend Network Operations Intelligence, Live Disruption Intelligence and Infrastructure Lifecycle with a coordinated view of planned and active works affecting roads, rail, public transport, utilities and public space.

Where authorised records exist, link each work activity to its location, affected assets and network segments, responsible authority, utility or operator, contractor where documented, planned and actual dates, work windows, permits or notices, traffic-management plan, affected services, dependencies, status and source.

Identify possible clashes and cumulative impacts, including:
- Multiple works on the same corridor or connected detour routes.
- Road works overlapping with railway possessions, bus diversions or major events.
- Utility works that may reopen recently resurfaced streets.
- Conflicting closures, delivery access, emergency access or pedestrian diversions.
- Planned work windows that conflict with high-demand periods or critical public transport connections.

Show detected conflicts as candidates with the evidence and assumptions used. Do not imply that CMR coordinates, approves, schedules or controls contractors or public authorities. Do not expose confidential procurement, security or utility information. Official work schedules and operational notices remain authoritative. This is a coordination and impact-analysis view, not a replacement for authority work-management systems.

## 29. Road Design Review

Provide a structured review workspace for proposed or existing road designs, including junctions, roundabouts, interchanges, crossings, footways, cycleways, bus facilities, public-realm changes and traffic-management schemes.

Review criteria may include geometric continuity, lane transitions, turning movements, vehicle swept paths where valid inputs exist, pedestrian desire lines, crossing distance, cycle continuity, accessibility, visibility, signage, markings, public transport access, emergency access and consistency with applicable design guidance.

Compare design revisions and identify missing information, potential conflicts and questions for qualified reviewers. Every check must identify its source standard or guidance, jurisdiction, edition, applicability, assumptions and whether the result is an automated screening or a professional assessment.

Do not certify a design, declare legal compliance, replace a road-safety audit or provide construction approval. Do not invent sight-distance values, design speeds, vehicle envelopes or engineering thresholds. Access to paid or restricted standards requires appropriate licences. Safety-critical findings require qualified professional review.

This is a review capability linked to What If?, Infrastructure Project Observatory and Infrastructure Design Archive. It is not a new map renderer or an engineering certification service.

## 30. Emergency and Evacuation Planner

Extend Emergency Mode, the Climate and Network Resilience Atlas and Journey Simulator with planning tools for civil protection authorities and other authorised organisations.

Potential scenarios include wildfire, flood, coastal inundation, landslide, severe weather, infrastructure failure and loss of critical transport links. Analyse affected settlements, road and pedestrian access, bridges, tunnels, rail and ferry dependencies, hospitals, shelters, assembly points, evacuation zones, route capacity assumptions, accessibility needs and potential isolation.

Support authority-defined scenarios, phased evacuation assumptions, alternative routes, transport-resource assumptions, shelter capacity records and time-dependent network closures where reliable inputs exist. Identify communities with limited evacuation options and critical dependencies. Preserve scenario versions, assumptions, source timestamps, uncertainty and responsible authority.

This capability is for preparedness and analytical planning. It must not issue public evacuation orders, replace official civil-protection instructions, dispatch emergency services, promise route safety or direct people into an active hazard. During an incident, official instructions and emergency-service information take precedence. Do not publish sensitive facility vulnerabilities, protected assembly details or security-sensitive operational plans.

## 31. Legal Road Rules Intelligence

Create a versioned, source-backed knowledge layer for road rules, traffic regulations and vehicle restrictions. It supports Navigation, Commercial and Freight Navigation, Cross-Border Travel Intelligence, What If? and the Wiki.

Represent each rule with:
- Issuing jurisdiction and competent authority.
- Legal instrument, article or official notice and exact source.
- Rule type, affected road or geographic area and spatial scope.
- Applicable road users, vehicle classes, dimensions, weights, emissions classes or passenger categories.
- Direction, time, date range, weekdays, seasonal conditions and exceptions.
- Publication, adoption, effective, expiry and supersession dates.
- Enforcement or operational status where officially documented.
- Interpretation status, reviewer, last legal verification and known ambiguity.

Distinguish binding legislation, official traffic orders, authority notices, operator conditions, advisory guidance and CMR interpretation. Preserve the exact version that applied on a journey date. Model temporary restrictions and local exceptions without allowing a national default to override a more specific valid rule.

Navigation may use only rules whose source, scope, effective date and applicability are sufficiently verified. Unknown legal applicability must remain unknown and must not be silently treated as permission. Do not present legal interpretation as legal advice. Require qualified legal review for ambiguous or high-impact rules. Research each country and jurisdiction independently. Do not assume Portuguese rules apply in Spain or elsewhere.

Use applicable European data standards and National Access Point datasets where available, including DATEX II and TN-ITS for relevant road status, infrastructure, regulations and restrictions. Standards improve exchange; they do not replace the underlying legal source.

## 32. Infrastructure Project Observatory

Extend CMR What If?, Infrastructure Lifecycle and Mobility Observatory with a public, evidence-led record of transport infrastructure projects and their documented progress.

Where public and licensed records exist, capture project identity, location, scope, sponsoring authority, responsible entities, public consultation, environmental assessment, approval decisions, funding and budget figures, procurement notices, contract awards, planned milestones, actual milestones, construction progress, delays, modifications, cancellation, commissioning and opening.

Keep announced estimates, approved budgets, tender values, awarded contract values, revised costs and final expenditure distinct. Record currency, price base, VAT treatment where known, source date and whether a figure is planned, awarded, revised or final. Do not infer expenditure, completion percentage, reasons for delay or contractor performance from sparse reporting.

Link each project to What If? alternatives and dated infrastructure states. Only verified completed and operational assets may enter CMR Maps and active routing through the normal validation process. Preserve source conflicts and project status history. Do not publish confidential bids, personal data or unsupported allegations.

This is a research and transparency view, not an authority procurement platform or a replacement for official project reporting.

## 33. Community Planning and Public Consultation

Extend existing community corrections, What If? feedback and shared mobility contributions with a structured participation workflow for proposed local changes.

Potential subjects include junction redesigns, crossings, pavements, cycle routes, bus stops, parking, public transport changes, accessibility barriers and public-space projects.

Support clearly labelled proposals, map-based comments, optional evidence, consultation opening and closing dates, responsible authority, official consultation documents, submission channels, response status and links to published decisions. Distinguish individual opinion, community-submitted evidence, CMR moderation, official consultation submissions, authority responses and final decisions.

Do not imply that a CMR comment is an official submission unless an authorised process confirms receipt. Do not claim to represent a community or measure public consensus from voluntary platform users. Provide moderation, abuse reporting, accessibility and privacy controls. Minimise personal data and avoid publishing sensitive home or routine locations. Keep authority decisions authoritative and preserve the consultation record and applicable dates.

This capability extends existing community features and What If? rather than creating a separate social network.

## 34. Mobility Dependency Analysis

Extend Mobility Observatory, Urban Mobility and Essential-Services Explorer and the Climate and Network Resilience Atlas with network-dependency analysis.

Identify places and services that rely on a single bridge, road, ferry, rail connection, interchange or access path. Evaluate consequences of losing a link, including isolation, detour distance, additional travel time, reduced access to hospitals, schools, employment, shops and public services, and loss of accessible alternatives.

Analyse redundancy, alternative paths, service frequency, time-of-day coverage, seasonal dependencies and island or rural connectivity. Where suitable data exists, compare ordinary conditions with defined closure, disruption or hazard scenarios.

Publish the network model, service assumptions, population reference date, geographic resolution, source coverage and uncertainty. Distinguish a graph-theoretic single connection from a verified real-world service dependency. Do not infer that a community is completely isolated when unrecorded private or informal alternatives may exist. Avoid exposing individual household movements or vulnerable-site security details.

This is a specialised analytical view, not a duplicate routing engine or a new top-level product.

## 35. Infrastructure Design Archive

Extend CMR Those Old Times, Infrastructure Lifecycle and the source archive with a structured collection of historical and current design evidence.

Where lawful and available, catalogue engineering drawings, original plans, tender designs, as-built plans, junction revisions, bridge and tunnel drawings, signage plans, construction photographs, technical reports and later modification records.

Record creator, authority, project and asset identifiers, document date, revision, scale, coordinate reference, geographic coverage, document status, source, licence, access restrictions, digitisation method and known gaps. Link each document to the relevant infrastructure entity and dated project or asset state.

Allow comparison between original proposal, approved design, as-built evidence and later modifications. Distinguish a design drawing from proof that the design was constructed. Do not publish restricted security plans, personal information or copyrighted documents without permission. Do not derive precise operational geometry from a drawing until scale, coordinate reference, revision and construction status have been checked.

This is an evidence and archival capability. It does not replace Those Old Times or create a separate historical map.

## 36. Mobility Data Quality Observatory

Extend CMR Data Foundation and Network Change Intelligence with continuous, measurable assessment of CMR's own datasets and approved external feeds.

Evaluate separate dimensions, including geographic coverage, feature completeness, attribute completeness, positional accuracy, topology and connectivity, temporal freshness, source reliability, licence status, verification state, conflicting values, schema validity and update latency.

Examples include missing road links, disconnected pedestrian paths, implausible junction connections, absent accessibility attributes, stale public transport timetables, contradictory platform information, expired restrictions, unverified speed limits, incomplete station facilities and feeds that stop updating.

Generate prioritised review tasks based on user impact, safety relevance, uncertainty, geographic coverage and source age. Track issue creation, assignment, investigation, resolution and regression. Preserve the evidence and exact dataset version that triggered each finding.

A quality score must never hide its component measures or imply that an unreviewed dataset is reliable. Missing data must not be scored as confirmed absence. Do not automatically rewrite authoritative or verified records to satisfy validation rules. External data quality must be assessed within its licence and permitted-use conditions.

This is a governance and quality-control capability within the shared data foundation, not a public rating of authorities or operators.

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
- Mobility Policy Simulator extends Journey Simulator and Mobility Observatory.\n- Public Works Coordination extends Network Operations Intelligence, Live Disruption Intelligence and Infrastructure Lifecycle.\n- Road Design Review links What If? proposals with qualified design review and archived evidence.\n- Emergency and Evacuation Planner extends Emergency Mode, Climate and Network Resilience Atlas and Journey Simulator.\n- Legal Road Rules Intelligence provides versioned legal evidence for routing and cross-border rules.\n- Infrastructure Project Observatory extends What If?, Infrastructure Lifecycle and Mobility Observatory.\n- Community Planning extends existing community contributions and What If? feedback.\n- Mobility Dependency Analysis is a specialised Mobility Observatory and resilience analysis.\n- Infrastructure Design Archive extends Those Old Times and Infrastructure Lifecycle.\n- Mobility Data Quality Observatory operationalises the quality dimensions in CMR Data Foundation.

All capabilities remain concept-stage. Data access, partner agreements, safety, privacy, accessibility, legal duties, licences, costs and operating responsibilities require review and project-owner approval before implementation.

## 37. Mobility Accounts, Credentials, Permits and Vehicle Access

CMR should provide a unified way to understand and manage the external accounts, cards, tags, subscriptions, payment products, permits and authorisations that people use to travel, park, charge vehicles and access restricted areas. This capability extends the Transport Pass, Card and Ticket Wallet, vehicle profiles, journey costing, parking, charging, cross-border travel and legal road-rule intelligence. It is not a new top-level CMR product.

### 37.1 Credential categories

Keep these concepts separate in the data model:

- **Account:** a relationship with an operator, issuer, municipality, authority or service provider.
- **Physical or digital credential:** a card, transponder, RFID token, QR code, app credential, vehicle registration or other recognised identifier.
- **Fare or service product:** a pass, subscription, prepaid balance, ticket, discount plan or service bundle.
- **Permit or authorisation:** a legal or contractual permission for a person, vehicle or operator to use a defined place, facility, service or restricted area.
- **Payment method:** a bank card, direct debit, prepaid account, wallet or other payment instrument.
- **Vehicle association:** the vehicle, registration plate, vehicle class or fleet to which a credential or permit applies.

A credential does not automatically grant every service offered by its issuer. A vehicle registration does not itself prove a permit. A payment method does not prove access eligibility.

### 37.2 Toll products and electronic toll credentials

Research and support the distinct Portuguese toll products and systems, including:

- **Via Verde:** electronic toll identifier and subscription products. Service coverage depends on the selected plan and current terms. Services may include motorway tolls, participating car parks, street parking through the relevant app, fuel payment at participating Galp stations, public charging, the Setúbal–Tróia ferry and other listed services. Via Verde Cidade and Via Verde Mobilidade Pessoal have separate public-transport or urban-mobility scope. Never assume every Via Verde subscription includes every service.
- **ViaCard:** a separate prepaid Lusoponte bridge product for discounts on the 25 de Abril and Vasco da Gama bridges. It is not a national motorway toll transponder and is not interchangeable with Via Verde. A user may hold both. Support account balance, top-ups, eligible crossings, discount conditions, registration-plate recognition and manual-lane card presentation where the issuer confirms them.
- **CTT prepaid Via Verde identifier:** a prepaid toll product associated with a Portuguese registration plate. Its supported scope is motorway tolls; do not imply that it also pays for Via Verde parking or fuel services.
- **TollCard:** prepaid toll balance associated with a foreign registration plate. Record activation, validity, balance, eligible electronic toll roads and exclusions. The current CTT description excludes the Lusoponte 25 de Abril and Vasco da Gama crossings.
- **EasyToll:** registration-plate and bank-card association for eligible foreign-registered vehicles, with defined validity, fees and road coverage. The current PortugalTolls information excludes Lusoponte crossings.
- **Via Verde Go Toll and Go Toll & Beyond:** visitor-oriented products with different device, plate and service conditions. Record the current plan and applicable country/service coverage.
- **Other interoperable electronic toll devices and EETS services:** support only issuers and devices whose acceptance in the relevant country and toll network is confirmed.

For every toll product, capture issuer, account reference, credential type, associated registration plate, vehicle class, countries, road network, facilities, eligible lanes, validity dates, activation state, payment model, fees, balance where authorised, exclusions, roaming conditions, source and last verification. Keep the product's current terms versioned. Do not route a vehicle into an exclusive electronic lane unless its credential is confirmed as valid for that system, or the applicable payment alternative is clearly explained.

Compare products for a planned journey without assuming that one product covers every toll operator. Distinguish bridge concessions from national motorway networks. Show where a separate product or payment method is needed.

### 37.3 Parking permits and controlled-area access

Support municipal and private parking credentials as jurisdiction-specific products. Initial Portuguese research must include:

- **EMEL Dístico de Residente:** resident parking entitlement for eligible residents whose home is within a regulated limited-duration parking area. Record the assigned zone, neighbouring-zone permissions, associated vehicle, validity, eligibility evidence and current municipal rules. Do not imply that every Lisbon resident qualifies.
- **EMEL Dístico Verde:** Lisbon parking entitlement for qualifying fully electric vehicles. Treat it as a parking product, not a general circulation permit and not a ZER exemption. Verify the current tariff, eligible spaces, vehicle conditions and renewal rules before describing the benefit.
- **EMEL Dísticos de Acesso a Bairros Históricos and ZAAC access credentials:** distinguish resident, company, garage-holder, loading/unloading, visitor and exceptional social/humanitarian categories. Record the specific controlled area, access windows, maximum stay, parking entitlement, associated vehicle, access card or authorised Via Verde identifier, validity and conditions. An access authorisation is not necessarily a right to park without restriction.
- **Accessible parking card:** represent the nationally recognised parking card for persons with disabilities, including its person-centred nature and the vehicles in which the holder is travelling. Do not assume the credential belongs permanently to one vehicle or infer eligibility.
- **Other municipal resident, company, visitor, loading, unloading, school-street, taxi, TVDE, delivery, construction, event and restricted-street permits.** Research each municipality and competent authority independently.
- **Private car park subscriptions, season tickets, reserved spaces, workplace and campus parking permits, park-and-ride subscriptions and residential garage access.**

A permit record must state exactly what it authorises: access, stopping, loading, parking, reduced tariff, exemption, use of a reserved bay or another defined right. These rights must never be conflated.

### 37.4 Low-emission zones and vehicle circulation permissions

Build a jurisdiction-specific restriction and authorisation service that checks a confirmed vehicle profile against the exact legal rules for the route and travel time.

For Lisbon, research and model the Zona de Emissões Reduzidas (ZER) separately from parking permits:

- The municipality's published current third-phase description specifies restrictions on working days from 07:00 to 21:00.
- Zone 1, the Avenida da Liberdade/Baixa axis, is described as requiring Euro 3 or later for ordinary circulation.
- Zone 2 is described as requiring Euro 2 or later.
- The municipality lists special exceptions and special authorisations, including certain emergency and reduced-mobility vehicles, certified historic vehicles, qualifying resident vehicles, natural-gas and LPG vehicles, motorcycles and other specified categories.
- Separate authorisation routes exist for vehicles with approved emissions-reduction equipment and for temporary health-related access.
- Vehicle manufacture year and petrol/diesel fuel type are not sufficient to determine the exact Euro emissions class. Prefer the vehicle registration document or authoritative vehicle record.

These rules and exceptions must be rechecked against current municipal decisions and legal instruments before use. Store the applicable legal version, zone geometry, operating hours, vehicle category, emissions standard, exceptions, authorisation process, effective dates and source. Do not tell a driver that a permit is needed merely because the vehicle uses petrol. Do not treat an exemption as automatic when the municipality requires an application or supporting evidence.

Extend this system to other Portuguese restricted-access areas and, later, country-specific low-emission zones, environmental badges, urban access permits, congestion charges, road-use vignettes and cross-border vehicle restrictions. Never transfer one jurisdiction's rule to another.

### 37.5 Charging, fuel, parking and mobility service accounts

Support service credentials and subscriptions beyond tolls:

- Electric-vehicle charging cards and apps from CEME, PSME, charging operators and roaming providers. Record the networks, charging points, connectors, authentication method, contract, tariff, roaming partners and restrictions. Distinguish a card that grants access from the charging operator that owns the physical station.
- Mobi.E-connected and non-connected charging networks, including contract-based access and ad-hoc bank-card or QR payment where supported. Reflect regulatory transitions and service changes with effective dates. Do not imply that Mobi.E itself issues every charging card.
- Fuel-station accounts, fleet fuel cards, brand loyalty schemes, discounts, payment methods and vehicle/fuel restrictions.
- Parking applications and accounts, including Via Verde Estacionar, EMEL ePark and other municipal or private providers. Record supported municipalities, parking zones, payment rules, vehicle registration, session status and account restrictions.
- Ferry, bridge, tunnel, car park, airport, port, shared-mobility, bicycle and scooter subscriptions or access credentials.
- Public-transport operator accounts, fare cards, passes, subscriptions and stored-value products, including products that may be linked to Via Verde Cidade or other mobility bundles.

Never assume that a card or app works across all operators, even when a national network or roaming arrangement exists. Record the exact network and current contractual scope.

### 37.6 Vehicle and operator legal documents

Allow users to maintain a private, optional vehicle and mobility document register:

- Registration certificate and vehicle identity details.
- Mandatory motor insurance and policy validity.
- Periodic roadworthiness inspection and next inspection date.
- Vehicle tax and other recurring obligations where applicable.
- Road-use permits, exceptional transport authorisations and cross-border documents.
- Taxi, TVDE, commercial, freight and professional operator licences where relevant.
- Vehicle-specific environmental labels or access registrations in countries that require them.
- Rental, leasing, fleet and shared-vehicle agreements.
- Relevant manufacturer recalls and official safety notices.

CMR may provide reminders and links to competent authorities or insurers. It must not issue, renew, certify or legally validate documents unless an authorised integration and explicit project-owner approval exist. Do not store unnecessary identity, payment or document data. Protect sensitive files and provide export and deletion controls.

### 37.7 Journey eligibility and credential checking

Before presenting a route as usable, CMR should check the known vehicle and user credentials against relevant restrictions, where reliable data exists:

- Toll road and bridge payment compatibility.
- Vehicle class, dimensions, weight and axle restrictions.
- Low-emission zones and environmental labels.
- Resident, visitor, company and controlled-area access.
- Parking zone, permit, duration and payment eligibility.
- Charging network access and connector compatibility.
- Ferry and tunnel vehicle conditions.
- Professional vehicle and operator permissions.
- Cross-border toll, vignette and urban access requirements.

Show three distinct outcomes: confirmed compatible, confirmed incompatible, and unknown or unverified. Never convert missing credential information into assumed permission. Offer the official application or purchase channel when no authorised CMR integration exists.

### 37.8 Credential lifecycle and account security

Support manual entry first. Add document import, barcode/QR parsing, official account linking and live balance retrieval only where technically and legally authorised.

For each credential, support:
- Issuer and official product name.
- Credential and product identifiers, with sensitive values masked.
- Account owner and authorised users.
- Associated vehicle or registration plate, where applicable.
- Geographic, operator, service and facility coverage.
- Eligibility category and required evidence.
- Activation, validation and renewal conditions.
- Validity period, expiry and cancellation.
- Balance, remaining journeys or usage history only where authorised.
- Fees, payment model, discounts and exclusions.
- Source, terms version, last verification and confidence.

Provide expiry reminders, renewal links, account status, transaction imports and spending summaries where supported. Do not collect passwords, payment credentials, transponder secrets or dynamic ticket tokens in plain text. Use provider-authorised account linking and secure credential storage. Never emulate, clone, write to or bypass a physical card, transponder or access-control system.

### 37.9 Initial Portuguese research register

The first research register should include, at minimum:

- Via Verde and its current subscription variants.
- ViaCard and Lusoponte bridge discounts.
- CTT prepaid Via Verde identifiers.
- TollCard and EasyToll for foreign-registered vehicles.
- Other recognised EETS and interoperable toll issuers.
- EMEL resident, company, green and historic-area access permits.
- Lisbon ZER permissions and exemptions.
- National accessible parking cards.
- Municipal parking applications and permits.
- Mobi.E charging access, CEME/PSME contracts and ad-hoc payment.
- Navegante, Andante, CP and regional transport cards and passes.
- Ferry, bridge, tunnel, airport and port access products.
- Fuel-station and fleet payment products.
- Taxi, TVDE, freight, exceptional transport and professional permits.

This is a research scope, not a claim that every provider offers an API or permits account integration. Verify current products, terms, geographic scope, legal basis, technical access and data licences individually.

### 37.10 Ownership and overlap boundaries

- The Transport Pass, Card and Ticket Wallet remains canonical for passenger fares, travel cards, passes and tickets.
- This section is canonical for cross-domain accounts, vehicle credentials, toll products, parking permits, restricted-area access and vehicle-related authorisations.
- Journey Costs consumes verified toll tariffs, fees, subscriptions and payment coverage. It does not own credential issuance or legal eligibility.
- Parking Specification owns parking geometry, tariffs, restrictions and occupancy. This section owns the permit or account that grants a user a defined parking entitlement.
- Legal Road Rules Intelligence owns the authoritative legal-rule model. This section links a vehicle or user credential to those rules and does not replace legal interpretation.
- Vehicle Profiles own technical vehicle characteristics. This section links the vehicle to its external accounts, documents and authorisations.
- Do not duplicate account, vehicle, permit or legal-rule databases across products.

All account linking, payment, purchases, renewals, document storage, identity verification, live balance retrieval and external transactions require explicit project-owner approval, authorised provider access, security review, privacy review, legal review and a documented support model.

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

## 40. Roadside asset and access-environment extensions

Extend Infrastructure Monitor and the shared map model to support roadside drainage and vegetation assets where authoritative inventories exist.

Drainage records may include asset type, location, catchment or connected road segment, responsible maintainer, inspection and maintenance dates, reported blockage, condition evidence and source. Link drainage assets to flood-prone locations and verified road impacts without treating a mapped flood-risk area as a current road closure. Separate observed flooding, official warnings, historical flood extent and modelled risk.

Vegetation records may include tree or vegetation type where known, roadside location, responsible authority, inspection or pruning history, maintenance status and verified effects on signs, sight lines, crossings, lighting or road access. A tree inventory does not establish that visibility is obstructed. Obstruction claims require dated evidence and a suitable review process.

Both domains must preserve asset ownership, source licence, inspection provenance, temporal history and confidence. Do not publish sensitive infrastructure details or infer structural condition from incomplete records. These extensions do not replace road-authority asset-management systems.
## 41. Portuguese toll exemptions, professional reductions and temporary suspensions

CMR must represent Portuguese toll benefits as separate legal rule types connected to the existing toll credential, vehicle, organisation, road-segment and journey-cost models.

### 41.1 Alentejo resident and company exemption

Under Article 203 of Law 73-A/2025 and Ordinance 131/2026/1, eligible natural persons must reside in the statutory area and eligible legal persons must have their registered office there. Working in Alentejo alone does not qualify.

- A6, from the A2/A6/A13 junction to Caia: eligible territory is Alto Alentejo and Alentejo Central (NUTS III).
- A2, from the A2/A6/A13 junction to Almodôvar: eligible territory is Baixo Alentejo and Alentejo Litoral (NUTS III).
- The applicant must have an electronic toll-service contract and request association of the on-board device with the exemption.
- The application requires vehicle registration evidence, or the prescribed leasing documentation.
- Approval takes effect on the application date and remains valid for one year. Evidence must be resubmitted annually before expiry.
- The vehicle must use electronic toll lanes on the affected sections.

The exemption is tied to qualifying residence or registered office, the vehicle and its enrolled electronic device. It is not a general discount for employees, visitors or all vehicles travelling in Alentejo.

Official legal sources:
- https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096
- https://diariodarepublica.pt/dr/detalhe/portaria/131-2026-1078137066

### 41.2 General toll-free sections

Law 37/2024, amended by Law 73-A/2025 from 1 January 2026, abolishes tolls on legally designated sections of A4, A13, A13-1, A22, A23, A24 and A28. The A25 is toll-free across its entire length from 1 January 2026. A28 coverage is limited to Esposende–Antas and Neiva–Darque.

CMR must use the legal segment scope, not a motorway-wide label where the law only names selected sections. These exemptions apply to road users generally and do not require a resident credential.

Legal sources:
- https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2024-875716621
- https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096

### 41.3 Temporary heavy-vehicle suspensions on A19 and A8

Article 204 of Law 73-A/2025, clarified by Law 6/2026, suspends toll collection for heavy vehicles in toll classes 3 and 4 on:
- A19 between São Jorge and Leiria Sul.
- A8 between Leiria Sul and Pousos.

The suspension remains conditional on completion of the study concerning traffic effects around the Batalha Monastery. It is not a general exemption for light vehicles or all sections of either motorway. Preserve the exact segment geometry, statutory vehicle classes, study status and conditional end event.

Legal sources:
- https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096
- https://diariodarepublica.pt/dr/detalhe/lei/6-2026-1058701611

### 41.4 A41/CREP heavy-vehicle toll exemption

Decree-Law 155-A/2026 establishes a toll exemption on all sub-sections of the A41/IC24 CREP in the Freixieiro (A28/A41) to Ermida (A41/A42) and Ermida (A41/A42) to Picoto (IC2) sections.

It applies to heavy vehicles with at least three axles and a height, measured vertically at the first axle, of at least 1.1 metres. It entered into force on 15 September 2026.

This regime replaced the temporary A41 suspension under Article 204 of Law 73-A/2025. The earlier suspension ceased when Decree-Law 155-A/2026 entered into force. Keep the current exemption distinct from the former temporary suspension and from the separate VCI heavy-goods-vehicle circulation restriction.

Legal source: https://diariodarepublica.pt/dr/detalhe/decreto-lei/155-a-2026-1153967375

### 41.5 Motorcycle toll discount

Via Verde class 5 motorcycles receive a 30% discount against the class 1 tariff on toll concessions across Portugal, except the Vasco da Gama Bridge. The discount requires a Via Verde identifier and applies only in automatic toll lanes, not manual lanes. Lusoponte confirms the 30% class 5 discount on automatic lanes at the 25 de Abril Bridge.

Sources:
- https://www.viaverde.pt/particulares/apoio-ao-cliente/perguntas-frequentes/perguntas-frequentes?faqId=111&themeId=224
- https://www.viaverde.pt/particulares/apoio-ao-cliente/perguntas-frequentes/perguntas-frequentes?faqId=305&themeId=224
- https://www.lusoponte.pt/25-de-abril/informacoes-gerais

### 41.6 Lusoponte bridge frequency and payment discounts

Treat Lusoponte discounts as payment-product and crossing-frequency rules, not as residence-based exemptions.

At the time of this review, the 25 de Abril Bridge schedule included ViaCard discounts of 10% for crossings 1–12, 70% for crossings 13–70 and 100% from crossing 71 in the same calendar month. ViaCard ECO offered 15%, 80% and 100% respectively. Via Verde offered 0%, 70% and 100% for the same crossing bands.

At the time of this review, the Vasco da Gama Bridge ViaCard schedule offered 5% on weekdays from 07:00 to 10:00, 10% on weekdays from 10:00 to 07:00, and 10% at weekends and on public holidays. ViaCard ECO offered 10%, 20% and 20% respectively. The motorcycle 30% Via Verde discount does not apply on this bridge.

Retrieve and version the current concession schedule, vehicle class, payment product, crossing count and time band for each estimate. Do not assume that ViaCard, Via Verde or their discount rules are interchangeable.

Sources:
- https://www.lusoponte.pt/25-de-abril/informacoes-gerais
- https://www.lusoponte.pt/vasco-da-gama/informacoes-gerais
- https://www.lusoponte.pt/viacard

### 41.7 Professional transport reductions: historical tariff regime

Ordinance 418/2023 defined reductions for qualifying class 2, 3 and 4 vehicles assigned to professional goods transport or public/contracted passenger transport on specified motorway sections. It provided an underlying 65% reduction and an additional 40% discount on the resulting toll amount during weekday nights (20:00–07:59), Saturdays, Sundays and national public holidays. It required an electronic toll device and prescribed proof of the qualifying transport activity.

The Ordinance's listed sections are covered by subsequent toll abolition measures under Law 37/2024 and its 2026 amendment. Do not present this as a current saving or calculate a discount on a section where toll collection has been abolished. Retain the regime for historical journey reconstruction and recheck its scope if toll collection is reintroduced or the regulation is amended.

Legal source: https://diariodarepublica.pt/dr/detalhe/portaria/418-2023-229857694

### 41.8 Shared rule and credential requirements

Each benefit record must include:
- Legal basis and current consolidated version.
- Benefit type and whether it is permanent, time-limited or conditional.
- Eligible person, organisation, vehicle category and professional activity.
- Geographic eligibility boundary and exact road-segment geometry.
- Required electronic toll provider, device and enrolment state.
- Supporting evidence and renewal interval.
- Effective dates, time windows, public holidays and conditional termination events.
- Normal tariff, reduction formula, residual charge and exclusions.
- Source publication date, last verification and confidence.

The toll credential model must distinguish device ownership from benefit eligibility. A valid electronic toll device does not itself establish entitlement to a regional or professional exemption. CMR may store a user's declared eligibility and verification status, but must not claim official approval unless the provider or competent authority confirms it.

The Journey Costs specification owns calculation and price presentation. The Routing and Journey Engine applies verified rules to candidate routes. The Portugal Territorial Data Inventory maintains the legal and geographic source register. Do not create duplicate toll-account or eligibility databases.
### 41.9 Scheduled 2027 correction for Moura and Barrancos

The approved OE2027 amendment 2140C moves Moura and Barrancos from the A2 exemption area to the A6 exemption area, with the change scheduled for 1 January 2027. Until the final budget law and consolidated Article 203 are available in the Diário da República, CMR must mark this as approved and scheduled, not as an already active eligibility rule. Preserve the former boundary version for journeys before the effective date.

Parliamentary amendment: https://app.parlamento.pt/webutils/docs/doc.pdf?Fich=92029537-54fd-48b9-8e5a-67e61385dcfe.pdf&Inline=true&path=6148523063484d364c793942556b356c6443397a6158526c63793959566b6c4a544556484c3039464c7a49774d6a63794d4449324d5441774f433951515338354d6a41794f54557a4e7930314e475a6c4c545134596a6b744f475531595330324e3255324d544d344e57526a5a6d55756347526d


## Entertainment, media and audio experiences

CMR may provide an integrated discovery and listening experience connected to journeys, places, culture and local events. The canonical requirements are in `docs/ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md`.

This domain includes authorised music-service hand-off or integrations, podcast and audiobook discovery, local radio directories, original or licensed location-based audio guides, and discovery of concerts, festivals, cinema, theatre, exhibitions, sport and other public leisure events. Reuse the shared place, event, account, notification, map, journey and data-provenance models. Do not create a separate event-location or user-identity database.

Media providers, event publishers and rights holders remain authoritative for catalogue availability, playback entitlement, ticket inventory, event changes and commercial terms. A CMR listing or outbound link does not imply a booking, ticket reservation, playback entitlement or licence. Provider integration, paid access, public performance, hosting, caching and offline distribution require separate legal and project-owner approval.
