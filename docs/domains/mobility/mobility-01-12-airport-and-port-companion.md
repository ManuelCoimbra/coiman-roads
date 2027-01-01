# Additional Mobility Services Specification: Part 1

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

Do not claim access to live gate, baggage, security-queue or passenger data unless an authorised source provides it. Distinguish published schedule, operational estimate and confirmed status. Do not guarantee minimum connection feasibility without the operator's rules and current conditions. Keep this as a Navigation capability, not a separate top-level product.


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

