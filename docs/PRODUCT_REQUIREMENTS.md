# Product Requirements

**Status: Concept-stage requirements, not proof of implementation.**

## Product model
CMR consists of four product areas: CMR Wiki, CMR Maps, CMR Navigation and CMR What If?. They share common geographical and mobility foundations with stable entity identifiers while retaining distinct purposes. CMR Those Old Times is a dedicated historical experience within the CMR ecosystem, not a fifth standalone product. The scope is multimodal: road, rail, public transport, aviation, maritime and ferry connections, walking, cycling, micromobility, freight, parking and connected places. Each mode keeps its own operational rules, geometry, access restrictions and data sources.

## CMR Wiki scope
CMR Wiki covers transport infrastructure and mobility services, including roads, railways, airports, aerodromes, heliports, ports, ferry terminals, walking and cycling networks, logistics facilities, parking and mobility hubs. It also covers regions, municipalities, parishes, cities, towns, villages, settlements, boundaries, population, area, history, operators, networks, routes, stations, stops and access conditions. Its wider territorial context includes public-facing buildings and addresses, healthcare, education, civic services, utilities, environment, hazards, land use, planning, employment, industry, agriculture, tourism, culture and recreation. These records must remain source-backed, privacy-preserving and linked to mobility only through explicit relationships. Closed, abandoned and superseded infrastructure must remain documented as historical records.

## Public transport and navigation data
Separate scheduled timetables, real-time predictions, observed operations and service alerts. Prioritise current official operator and authority sources. Display source and update timestamps. Never infer that a service is on time from missing or stale data. Verify each operator's actual feed coverage and do not assume CP or Fertagus exposes a public real-time API.

## Journey costs, vehicle profiles and travel alerts

CMR Navigation must compare total journey cost as well as time and reliability. Cost calculations should include tolls, fuel, electric charging, public transport fares, parking, taxi/TVDE fares and other applicable charges. Every cost must show its source, effective date, update time, assumptions and whether it is exact, quoted or estimated.

Users may create vehicle profiles with manufacturer, model, model year, exact engine or motor variant, fuel/energy type and optional measured consumption. Do not infer an exact variant from model/year alone or require a VIN. With separate opt-in, CMR may learn typical speeds and energy/fuel consumption by road segment to improve ETA and cost estimates. Historical speeding must never become a recommended speed. Efficiency advice must remain within legal limits and safe conditions.

Support car, public transport, walking, running, cycling, taxi/TVDE and future modes, with car and public transport as initial priorities. Include route comparisons by total cost, time, transfers and reliability. Build a configurable alert catalogue for speed limits, average-speed enforcement, hazards, closures, temporary cameras where lawful, public transport incidents, price changes and user reports. A Waze-style reporting flow requires corroboration, moderation, provenance and expiry. Never recommend evading speed enforcement or manipulating average-speed measurements.

Personal driving profiles and learned travel patterns require separate consent, privacy review, data minimisation and user controls. See docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md. No production integrations or background collection are authorised by this requirement.

## Live disruption intelligence and personal journey alerts

CMR Navigation must account for the current operational state of roads and public transport. A dedicated intelligence system should monitor authorised official sources, operator feeds, relevant news sources and voluntary user reports. AI may classify, correlate, summarise and estimate impact, but must preserve evidence, timestamps and uncertainty. It must never present an unverified claim as confirmed.

Coverage includes road closures, accidents, roadworks, hazards, congestion, strikes, cancellations, delays, signalling failures, diversions, replacement services and planned disruptions. The system should connect incidents to affected road segments, directions, routes, trips, stations and stops, then recalculate feasible alternatives using validated operational data.

Users may submit reports. A single report can trigger a clearly labelled provisional warning when relevant, but must not silently become a confirmed incident or block all routing. Duplicate detection, corroboration, moderation, source attribution and expiry/recheck rules are required.

Optional recurring-journey alerts may warn users the day before a disruption affects a usual route. This requires explicit opt-in, disabled-by-default settings, separate consent for automatic journey detection, user control to review/edit/pause/delete profiles, minimal retention, privacy impact assessment and GDPR review. Prefer local processing. Never collect continuous location history by default or sell/share individual journey histories.

No production integrations, background tracking, news collection or automated extraction are authorised by this requirement. Source permissions, privacy design, confidence rules and operational ownership require project-owner approval. See docs/LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md.

## Historical experience: CMR Those Old Times
CMR Those Old Times is a dedicated historical road-infrastructure experience. It combines historical Wiki articles, a map with a draggable timeline and manual date selection, and curated historical events. It must distinguish documented facts, reconstructions and uncertain interpretations. Historical road states must never be silently presented as current infrastructure or used for active navigation. Its initial research focus is Portugal, with carefully scoped historical coverage of territories connected to Portuguese history. Spain and other countries may be considered as separate geographic expansions.

## Delivery order
1. Establish the project foundation and CMR Wiki.
2. Build and validate Portuguese road documentation and source records.
3. Develop supervised signage and infrastructure reference workflows.
4. Develop CMR What If? research and presentation.
5. Define and research the CMR Those Old Times historical experience, including historical sources, chronology and map-state requirements.
6. Assess map readiness and obtain explicit owner approval.
7. Develop detailed mapping only after approval.
8. Develop navigation only after adequate road coverage, connectivity and data quality exist.

This is a proposed sequence, not a schedule.

## Initial geography
The first planned release is limited to mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Coverage planning must account for municipalities and parishes. International expansion is a later decision.

## Cross-product requirements
- Road, junction, bridge, tunnel and other infrastructure entities need stable identifiers.
- Wiki articles should link to map entities when mapping is authorised.
- Map entities should link back to relevant Wiki articles.
- Navigation may consume only current operational network data and scheduled services that meet explicit, mode-specific quality, freshness, access and safety thresholds. Flight and ferry legs must remain time-dependent service connections, not traversable road segments.
- What If? entities must remain outside operational routing.
- Source, licence, dates, verification state and change history must be traceable.

The project owner retains final authority over scope, branding, architecture, licensing, reference designs and implementation gates. Claude may investigate and recommend, but must not silently turn proposals into approved decisions.


## Detailed station wayfinding and street-level mapping

CMR Maps must represent important infrastructure at street level, including pedestrian crossings, traffic signals, confirmed red-light enforcement equipment, railway level crossings, railway tracks, road markings, footways, cycleways, bus stops, station access, parking areas, parking entrances and relevant nearby destinations. Model object geometry, level, direction, connectivity, operational state, evidence and positional accuracy. Distinguish at-grade crossings from grade-separated infrastructure and never infer network connectivity from a two-dimensional geometry intersection.

CMR Navigation must guide passengers to the correct station entrance, platform, line, boarding bay, exit and interchange path. Store time-dependent relationships between specific trips, lines, routes and platforms. A line may use different platforms by direction, timetable or operational conditions. Use the exact platform assignment for the passenger's trip when an authoritative current source provides it. Mark unknown or unconfirmed assignments clearly. Do not impose platform complexity on ordinary single-position bus stops, but model separate bays at bus stations and multi-bay interchanges.

Major and complex stations should have detailed indoor/outdoor maps with levels, platforms, tracks, entrances, exits, concourses, corridors, stairs, escalators, lifts, ticket gates, facilities and connections to bus bays, taxi ranks, parking and nearby streets. Transfer guidance must use valid pedestrian paths, account for vertical movement and accessibility, and estimate transfer time from route geometry rather than straight-line distance. Live platform changes, lift outages and access closures must retain source and timestamps.

Traffic signal waiting times may be estimated only from reliable timing plans, authorised live data or documented observations. Show estimates as ranges with confidence and freshness. Never invent a fixed signal cycle or a live countdown. See docs/MAP_SPECIFICATION.md and docs/PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md for detailed requirements.


## Navigation experience, traffic signal intelligence and distribution

CMR Navigation requires dedicated, owner-reviewed experiences for phones, tablets and vehicle displays. The interfaces must adapt to each form factor and driving-safety constraints. Concept designs must show active navigation, route preview, lane guidance, speed limits, verified speed-triggered signal warnings, signal waiting estimates, disruptions, journey costs, detailed infrastructure, night mode and degraded/offline states.

CMR must distinguish ordinary traffic signals, adaptive signals, vehicle-detection signals, verified speed-triggered red-light signals, red-light enforcement cameras, conventional speed cameras and average-speed enforcement. Record thresholds, direction, detection behaviour and timing only when reliable evidence supports them. Do not infer a 50 km/h trigger from a posted 50 km/h limit. Signal wait estimates must show method, confidence and freshness. Never invent live phases or countdowns, and never advise drivers to evade enforcement or manipulate signal behaviour.

Android Auto, Android Automotive OS and Apple CarPlay are separate platform targets. Their current technical, distraction-safety, template, entitlement and store-review requirements must be researched and tested independently. Store approval is not guaranteed by concept art.

Before public store release, Android APKs may be distributed through the official GitHub repository after approval of signing, package identity, checksums, provenance, update and rollback policies. Planned editions include one all-five-products build, individual product builds and a limited set of curated combinations. Do not generate every possible combination without evidence of user need. For Google Play and the Apple App Store, prefer one modular CMR application because repetitive or near-identical listings may violate store policies. iOS does not use APK distribution.

CMR Maps must be reusable inside CMR Wiki as an embedded map capability. Wiki embeds should reuse the shared map component, styles, data sources and stable entity IDs, with compact and full-map modes, contextual deep links and clear separation of operational, historical, proposed and hypothetical layers. See docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md.

## Intent-aware navigation and detailed refuelling

CMR Navigation must support saved, conditional multi-stop journey plans. Drivers may have different stop sequences for the same final destination depending on passengers, day, purpose or schedule. Support manual selection and confirmation of journey variants, ordered stops, stop purposes, arrival windows and dwell times. Optional recurring-pattern suggestions require separate explicit consent. Never silently infer passenger identity or alter mandatory stops. Recalculate ETA, tolls, fuel/energy, parking and disruption impact across the complete journey.

Petrol stations must be detailed navigation destinations. Map station entrances, exits, fuel products and grades, prices, opening status, payment methods, facilities and access restrictions. Where verified, map individual pump islands and dispensers, fuel/nozzle compatibility, approach direction and internal forecourt circulation. Use the vehicle profile to recommend compatible stations based on price, detour, route direction, opening status and verified availability. Guide drivers to a specific pump area only when pump geometry and product assignments are verified. Never invent pump availability or current prices. See docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md, docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md and docs/MAP_SPECIFICATION.md.

## Multilingual navigation voice guidance

CMR Navigation should initially plan voice guidance for European Portuguese, English, Italian, Spanish, Brazilian Portuguese, Catalan, French and Indonesian. The project owner can record original voice-over assets for all eight languages. Treat each language and regional variant as a separate versioned voice pack with approved scripts, pronunciation guidance, terminology, audio metadata, licence and review history.

Allow voice language to be selected independently from interface language. Use recordings for stable guidance phrases and alerts. Use a controlled dynamic speech system for changing street names, distances, ETAs, prices, platform numbers and live information. Never silently switch language or dialect mid-instruction. Support preview, mute, volume and offline packs where permitted. Each language requires translation, pronunciation, naturalness and in-vehicle intelligibility review. Keep European and Brazilian Portuguese terminology separate. See docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md.

## Navigation voice personalities and local content

CMR Navigation must allow users to choose the delivery personality independently of voice language, recorded speaker and interface language. Planned modes include professional, casual, playful, friendly, minimal, enthusiastic, local and custom. Final names and controls require project-owner approval.

Playful delivery may include jokes, wordplay and cultural references. Use multiple approved variants, cooldowns and repetition limits. Always provide straightforward non-joke alternatives. Humour must never alter or obscure navigation instructions, interrupt safety-critical guidance, distract during complex manoeuvres or encourage unsafe driving. Users control humour frequency and can disable it.

Optionally welcome users to cities and localities and share one or two short local facts. Source and review every fact. Distinguish established history from folklore or disputed interpretations. Avoid repeating greetings and facts, and defer optional content when driving conditions require attention.

Keep navigation instructions structured and factual. Personality changes wording and delivery only. See docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md for phrase rotation, local-content selection, safety suppression, privacy and approval requirements.

## Expanded CMR Navigation capabilities

CMR Navigation's planned scope includes intelligent lane guidance, roundabout guidance, 3D previews of complex junctions and interchanges, road-sign matching, merging guidance, road-width/height/weight restrictions, gradients, bends, surface conditions and tunnel restrictions. All geometry and restrictions require verified sources and confidence metadata.

Journey planning should support fastest, cheapest, simplest, scenic, least stressful, most reliable and fewest-transfer preferences, plus motorway/toll/ferry/unpaved-road avoidance, optional-stop optimisation, weather-aware alternatives and departure-time comparison. Destination guidance should identify correct entrances, drop-off/pick-up points, accessible access, delivery access, indoor maps and parking-to-destination pedestrian paths where mapped and authorised.

Driving awareness should include verified hazard, visibility, weather, school-zone, wildlife, work-zone and vehicle-restriction warnings. A pre-departure journey risk overview must explain its inputs and uncertainty rather than imply a safety guarantee. Multimodal navigation should protect connections, handle platform/bay changes, estimate mapped interchange times and show occupancy or boarding-position details only from authorised fresh data.

Provide user-configured accessibility preferences and separate travel profiles for driving, cycling, walking, running and public transport. Community reports, shared routes and collaborative trip planning require moderation, provenance, privacy controls, expiry and verification. Planned travel experiences include Road Trip, Tourist, Historical, Discovery, Local, Night Mode Plus, Relaxed, Driving Practice and Offline Explorer. Historical Mode must link to CMR Those Old Times without allowing historical roads into active routing.

### CMR Journey Intelligence

Plan a unified capability that evaluates the complete journey before departure and monitors relevant changes during travel. It combines route, traffic, restrictions, weather, public transport, stops, vehicle, costs, accessibility and disruption information. Explain route changes and meaningful time/cost trade-offs. Keep assumptions, freshness and confidence visible. Never invent certainty, guarantee safety or silently alter mandatory stops.

### Student Mode

Student Mode is a dedicated profile with two configurations:

- **School:** public transport is the default. Car routing is available when realistic and appropriate, such as confirmed parent/guardian drop-off or collection. Do not assume the student drives or has vehicle access.
- **University:** public transport and car are both first-class options. Provide fuller car planning, including confirmed vehicle profile, fuel/energy, tolls, campus parking and permits, campus entrances, drop-off points and walking routes to buildings. Do not assume car ownership.

Both configurations support recurring weekday schedules, term dates, holidays, variable timetables, arrival deadlines, departure buffers, journey variants, intermediate stops, walking connections, fares and verified student discounts. Support official school/university calendars and transport data only where available and authorised; distinguish official information from user-entered schedules. Recalculate missed or disrupted connections and compare modes by total time, cost, reliability, accessibility and walking distance.

Student Mode must not infer age, enrolment, vehicle ownership, passenger identity or discount eligibility. Provide manual setup, explicit controls to edit/pause/delete schedules, and no continuous background tracking by default. Automatic recurring-pattern detection requires separate opt-in. Protect school locations, student routines and live location, especially for minors. Keep School and University configurations distinct.

All expanded navigation capabilities remain concept-stage requirements. Create feature-level specifications and obtain project-owner approval before implementation, production integrations, background processing or personal profiling. See docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md.

## Additional cross-product capabilities

The following capabilities extend existing CMR systems. They must reuse the shared geographical foundation and must not duplicate existing products or weaken data separation.

- **CMR Journey Simulator:** a pre-travel simulation and comparison environment for departure times, modes, routes, vehicles, optional stops, costs, timetable scenarios and clearly labelled hypothetical disruptions. Show assumptions, freshness and uncertainty. Never confuse scenarios with live conditions.
- **CMR Infrastructure Monitor:** a cross-product record of sourced infrastructure inspections, published condition assessments, maintenance, repairs and provisional observations. Community reports are not official engineering assessments. Never invent structural safety or condition ratings.
- **CMR Travel Memory:** an optional private travel journal for saved journeys, roads, places, stations, photographs and personal summaries. Manual logging works without background tracking. Automatic recording requires separate opt-in, retention controls and privacy review. Private records never become public map contributions automatically.
- **CMR Open Ecosystem:** documented, versioned APIs, map embedding components, SDKs and data exports for approved CMR information. Access, licensing, attribution, security, quotas, support and operational costs require explicit policy.
- **CMR Cooperative Mobility:** research into authorised connected-vehicle and vehicle-to-infrastructure data, such as signal phase information and road hazard messages. No vehicle or infrastructure control, autonomous-driving function or assumed public feed.
- **CMR Mobility Observatory:** public-interest analysis of aggregated mobility, accessibility, connectivity and transport coverage. Publish methodology, resolution, source, reference period and uncertainty. Prevent re-identification and never expose individual movement histories.

These documented capabilities are approved by the project owner at concept and requirements level. Implementation scope, data sources, licences, privacy, security, safety, costs and operational ownership require their own review and approval. They complement existing 3D mapping, data-quality provenance, Journey Intelligence, accessibility routing, community contributions, CMR Those Old Times, vehicle energy calculations and CMR What If? rather than replacing them.
## Additional mobility services and passenger tools

See `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md` for the detailed concept-stage requirements. This extends existing fare comparison, public transport, shared journey, parking and disruption capabilities with a transport pass/card/ticket wallet, authorised booking and ticketing, passenger-rights guidance, rural and island mobility, commercial/freight routing, mobility hubs, environmental journey comparisons, multi-person journey coordination, parking/charging reservations, cross-border travel intelligence and private journey-companion sharing.

The transport wallet must distinguish the physical or digital card from the fare product stored on it. It should support Navegante and other regional/operator schemes, including passes, stored-value products, subscriptions, prepaid journeys, single tickets, reservations and supplements. It must account for existing valid products before recommending another purchase. Reading, topping up, emulating or validating physical cards requires explicit technical permission and authorised integrations.

These documented additions are approved at concept and requirements level. No booking, payment, reservation, account connection, claim submission, production integration or personal-data collection is authorised without a separately approved implementation scope and the required provider, legal, privacy and security reviews.
## Additional mobility and passenger capabilities

Extend the current CMR Navigation and shared data requirements with airport/port journeys, passenger comfort information, stop/station quality attributes, end-to-end accessibility validation, roadside assistance, specialist private vehicle profiles, advanced EV energy and charging estimates, kerbside restrictions, event mobility, emergency support, roadside services discovery, urban access exploration and authorised network-operations tools.

Add public transport reliability analysis as a dedicated view within the existing Mobility Observatory. Add infrastructure lifecycle records as an extension of Infrastructure Monitor, with proposed/unbuilt assets remaining in What If? until verified operational. Reuse shared map, place, vehicle, disruption, parking and timetable entities. Do not create duplicate databases or new top-level CMR products.

Detailed scope, data boundaries, safety and approval requirements are in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. These concepts are approved at concept and requirements level. Do not implement emergency dispatch, vehicle/infrastructure control, live occupancy, bookings, payments, location sharing or partner operations without authorised integrations and explicit project-owner approval.

## Development dependencies and map architecture

CMR Wiki and CMR Data Foundation can progress independently of CMR Maps. Wiki articles, structured records, source research and administrative geography must not depend on the map renderer.

CMR Maps will be developed independently using MapLibre and the CMR Data Foundation. It will not port the Flags Revamp renderer and does not depend on FR completion. Selected FR source datasets, administrative boundaries or processing techniques may be reused only after provenance, licence, accuracy and suitability checks.

CMR Navigation depends on validated CMR map topology and suitable operational data. CMR Maps implementation requires separate project-owner approval, source and licence review, platform benchmarks and a CMR-specific validation plan.

See the Map specification, Platform Architecture and API Contracts, roadmap and CMR Data Foundation specification.

## Advanced mobility systems

The proposed Mobility Digital Twin, Network Change Intelligence, Climate and Network Resilience Atlas, Road Safety Observatory, Field Survey and Evidence Studio, Infrastructure Carbon and Circularity Ledger and Federated Mobility Data Exchange are documented in the Advanced Mobility Systems specification. They extend existing products and capabilities. They remain concept-stage and require separate research, validation and approval.

## Additional planning, legal and quality capabilities

Extend the existing CMR ecosystem with the Mobility Policy Simulator, Public Works Coordination, Road Design Review, Emergency and Evacuation Planner, Legal Road Rules Intelligence, Infrastructure Project Observatory, Community Planning and Public Consultation, Mobility Dependency Analysis, Infrastructure Design Archive and Mobility Data Quality Observatory. Reuse existing Journey Simulator, Mobility Observatory, Network Operations Intelligence, Emergency Mode, What If?, Those Old Times, Infrastructure Lifecycle and CMR Data Foundation. Do not create duplicate products or engines. Detailed requirements and safeguards are in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. The cross-sector territorial model is in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. All documented concepts are approved at concept and requirements level. Implementation, data access, licensing, integrations and operations require separate approval and review.
## Mobility accounts, credentials and vehicle access

CMR must recognise the external products and authorisations that determine whether a person or vehicle can pay for, enter or use a transport service, toll road, bridge, car park, charging network or restricted urban area. This includes Via Verde, ViaCard, CTT prepaid toll products, TollCard, EasyToll, interoperable toll devices, public-transport cards, charging cards, parking apps, municipal permits, accessible parking cards, low-emission-zone authorisations and professional vehicle permits.

Via Verde and ViaCard must be modelled as separate products. ViaCard provides prepaid discounts for the Lusoponte 25 de Abril and Vasco da Gama bridges; it is not a general motorway toll device. Via Verde service coverage depends on the current subscription. CTT prepaid identifiers, TollCard, EasyToll and visitor products have different registration-plate, country, road-network, activation and service restrictions.

Lisbon requirements must distinguish the ZER emissions-based circulation restrictions from EMEL parking products. Dístico de Residente, Dístico Verde and historic-area/ZAAC access permits grant different rights. Dístico Verde is an electric-vehicle parking entitlement, not a petrol-car permit or a ZER exemption. Check the exact Euro emissions class, zone, operating hours, exceptions and any required municipal authorisation. Never infer eligibility from fuel type or vehicle age alone.

Use one shared credential and permit model across vehicle profiles, journey costs, parking, charging, transport wallets, cross-border travel and legal road-rule intelligence. Show confirmed compatibility, confirmed incompatibility or unknown status. Never interpret missing credential data as permission. Detailed requirements, initial Portuguese provider register and approval gates are in docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md section 37.

## Aviation and aerodrome coverage

CMR must support aviation as a cross-cutting transport and infrastructure domain. Cover public airports, regional aerodromes, civil airfields, heliports and other recognised facilities with distinct legal classifications, access status and operational periods. Link airport and aerodrome records to maps, Wiki articles, ground navigation, public transport, parking, booking, flight disruption, accessibility, historical records and What If? proposals. Include flight legs as scheduled multimodal services, never as road-network edges or pilot flight paths. Use authorised aviation sources and preserve licences, effective dates and confidence. CMR is not a pilot navigation, flight-planning, air traffic control or aircraft safety system. See section 38 of the Additional Mobility Services specification and the Portugal Aviation Coverage Plan.


## Entertainment and audio experience

CMR's product scope includes an optional entertainment layer connected to mobility and territorial discovery. It covers external music-service hand-off and separately authorised provider integrations, podcasts and audiobooks, Portuguese and international radio directories, original or licensed location-based audio guides, and discovery of cultural, sporting, family and leisure events.

The experience must work across relevant CMR clients while respecting each platform's media and vehicle-interface rules. Navigation and safety guidance take priority over entertainment audio. Detailed browsing and configuration must not be exposed for driver interaction while moving. Content rights, provider terms, user authorisation, territorial availability, accessibility, offline permissions and source freshness must be explicit.

CMR does not automatically become a music streaming service, podcast host, audiobook distributor, radio broadcaster or ticket marketplace. Any such role requires a separate business, rights, legal, technical and project-owner decision. See `docs/ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md`.

## Journey wellbeing and health integration

CMR Navigation may provide a Journey Wellbeing experience covering configurable rest reminders, suitable stop discovery, passenger comfort, sensory preferences, low-stress route choices, media continuity and driving-safe interaction. It may also connect to the separately specified Health and Medical Device Integration capability to present user-authorised health observations and source-originated alerts through supported, low-distraction channels.

Health data must retain source, units, measurement and reception timestamps, freshness, permission and status. CMR must not replace a medical device's primary display, diagnose conditions, recommend treatment or change device settings. Detailed requirements and approval gates are maintained in `docs/JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md` and `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`.
