# CMR Territorial Context and Essential Services Specification

## 1. Purpose

CMR is a mobility, infrastructure and territorial information platform. It must explain not only how people and goods move, but also the places they move through, the services they need, the infrastructure those services depend on and the conditions that affect access.

A place is more than a road network with a name. A municipality, neighbourhood, island, rural settlement, industrial area or coastal community has geography, buildings, public services, economic activity, natural systems, infrastructure dependencies and a changing history.

This is a cross-cutting specification, not a sixth top-level product. It complements transport-specific requirements and connects CMR Wiki, Maps, Navigation, What If? and Those Old Times.

### Intended audiences

CMR should support residents, commuters, students, workers, families, caregivers, visitors, tourists, people with accessibility needs, professional drivers, freight and delivery operators, local businesses, researchers, journalists, planners, municipalities, public authorities and infrastructure operators. The same shared facts can serve different tasks: finding a service, reaching an appointment, understanding a neighbourhood, planning deliveries, researching a project, assessing regional access or reviewing infrastructure history. Interfaces should adapt to the task and the user's authorised role. A single shared platform does not mean every user needs every tool or access to every dataset. Do not infer a user's age, health, employment, disability, family status or professional authority.

## 2. Scope and limits

CMR may document public, reusable and appropriately licensed information about:
- Administrative geography, settlements, neighbourhoods, land use and planning.
- Buildings, addresses, public spaces and public-facing destinations.
- Healthcare, education, social support, public administration and emergency-service destinations.
- Publicly documented utility and digital-connectivity services.
- Terrain, hydrography, coastlines, land cover, protected areas and environmental conditions.
- Natural hazards, climate exposure and public civil-protection information.
- Commerce, employment, industry, agriculture, logistics and tourism.
- Culture, heritage, recreation, beaches, trails, parks and visitor facilities.
- Population, housing and socioeconomic indicators at safe aggregate geographic levels.
- Construction, public works, development projects and changing places.
- Public events and temporary conditions affecting access and mobility.

CMR remains focused on public-interest territorial information and the movement, access, infrastructure and services connected to it. It is not a cadastral authority, utility control system, emergency dispatch platform, clinical service, property valuation service, social-benefit eligibility engine or replacement for official planning and legal records.

Do not collect private records or map every private asset merely because it relates to a place.

## 3. Territory, land use and settlements

Use authoritative, versioned geographic units: countries, autonomous regions, statistical regions, districts, municipalities, parishes, cities, towns, villages, localities, neighbourhoods, functional urban areas, metropolitan areas and recognised rural or island communities.

Keep legal administrative boundaries, statistical units, settlement footprints, functional regions and colloquial place names distinct. Record official identifiers, issuing authority, geometry version, effective date, scale, coordinate reference system, licence and known limitations. Preserve historical boundary versions.

Link places to land-use classifications, municipal master plans, zoning, protected areas, development plans and public consultations where reuse is permitted. A planning zone is not automatically a property boundary, construction permission or navigation restriction.

## 4. Buildings, addresses and public destinations

Potential records include official addresses, address points, street names, building footprints, public entrances, civic facilities, schools, universities, healthcare facilities, cultural institutions, commercial centres, markets, workplaces, industrial estates, parks, beaches, viewpoints, sports facilities, trails and heritage sites.

Distinguish a building footprint, postal address, public entrance, service location, parcel, site boundary and transport access point. A building may contain multiple organisations or entrances. Do not infer public access from the existence of a mapped building. Respect private property, opening hours, accessibility evidence and restricted areas.

## 5. Essential services and everyday access

Document public-facing locations and service information for:
- Hospitals, health centres, clinics, pharmacies and urgent-care facilities.
- Schools, vocational institutions, universities, libraries and childcare facilities.
- Fire stations, police stations, civil-protection facilities and publicly designated emergency resources.
- Social support centres, shelters and other officially listed support services.
- Municipal offices, citizen service centres, courts, postal services and public administration.
- Food shops, markets, fuel, charging, repair and other everyday services where relevant.

Record responsible organisation, service type, public entrance, service area where published, opening hours, appointment or access conditions, official contact details, source, last verification and accessibility information. Distinguish a facility's physical existence from current service availability.

Do not publish protected shelter locations, confidential service-user information, security-sensitive details or private contact information. Never infer an individual's medical, financial, educational or social circumstances.

## 6. Utilities and digital connectivity

CMR may document public-facing information about electricity, drinking water, wastewater, stormwater drainage, gas, public energy networks, district heating or cooling, fixed broadband, fibre, mobile coverage, public lighting and public charging.

Keep service territories, customer availability, network geometry, individual assets and operational telemetry distinct. Prefer published coverage maps, service availability checkers, public outage notices and high-level infrastructure records.

Do not publish sensitive utility layouts, control systems, vulnerabilities, access points or operational telemetry that could facilitate sabotage. Do not imply that a street has service merely because a trunk network passes nearby. Coverage must be tied to the relevant address or geographic resolution and source date. Utility providers retain authority over connection eligibility, outage status and engineering decisions.

Digital connectivity is a territorial and mobility factor. Record public coverage gaps at lawful, privacy-preserving resolution. Do not collect identifiable device traces or infer individual movement from mobile-network data.

## 7. Environment and physical geography

Connect places and mobility to authoritative information about terrain, elevation, slope, rivers, streams, lakes, reservoirs, wetlands, drainage basins, coastlines, land cover, forests, agricultural land, urban areas, ecological corridors, protected areas, habitats, air quality, noise, heat, shade, surface water and public recreation areas.

Record measurement location, spatial and temporal resolution, method, reference period, publisher, licence and uncertainty. Distinguish direct measurement, official classification, remote-sensing interpretation and modelled estimates. Do not present environmental layers as real-time conditions unless the source provides current observations.

## 8. Hazards, climate and civil protection

Connect public hazard and climate information to affected places, infrastructure and services:
- River, surface-water, coastal and groundwater flooding.
- Wildfire, smoke, drought and extreme heat.
- Landslides, rockfalls, erosion, subsidence and coastal change.
- Severe wind, rainfall, snow, ice, lightning and storms.
- Earthquake, tsunami and volcanic hazards where relevant.
- Industrial or technological incidents where competent authorities publish suitable public information.

Keep historical events, current official warnings, observed conditions, susceptibility maps, climate projections and hypothetical scenarios separate. Store source, model, resolution, scenario, reference period, issue time, effective time, expiry, uncertainty and update cadence.

CMR may show official public warnings, affected transport links and general preparedness information. It must not issue evacuation orders, replace civil-protection instructions, predict exact events or expose sensitive emergency plans.

## 9. Economy, employment, agriculture and logistics

Represent the territorial role of economic activity where reliable public data exists: industrial zones, business parks, ports, airports, logistics terminals, freight corridors, distribution centres, warehouses, agricultural areas, forestry, fisheries, food production, employment centres, markets, construction and energy production.

Link economic places to transport access, freight restrictions, workforce access, public transport availability and environmental context. Use aggregate employment and economic statistics with reference dates and statistical definitions. Do not infer company performance, private supply-chain details, worker identities or confidential operational capacity.

## 10. Tourism, culture and recreation

Document natural parks, beaches, trails, viewpoints, gardens, outdoor recreation, museums, monuments, heritage areas, cultural venues, sporting venues, festivals, tourist information and visitor facilities.

Link destinations to public transport, walking, cycling, parking, accessible entrances and relevant services. Distinguish permanent attractions from seasonal facilities and temporary events. Record opening periods, booking requirements, access restrictions, seasonal hazards and source freshness. Do not promote entry to restricted, fragile or dangerous locations.

## 11. Housing, demographics and social context

Use aggregate, properly defined statistics to explain how populations and places relate to mobility and essential services: population, age bands, household statistics, housing stock, density, vacancy, development trends, access to employment, education, healthcare, shops and public services, transport affordability and service availability.

Preserve statistical unit, reference year, methodology, confidence and suppression rules. Do not infer sensitive traits for individuals, generate personal socioeconomic scores, expose small groups or rank neighbourhoods without transparent methodology. Do not present correlation as causation.

## 12. Planning, construction and changing places

Link municipal master plans, land-use plans, urban rehabilitation, development proposals, environmental assessments, public consultations, construction permits, procurement, contracts and public works where records are public and reusable.

Distinguish announcements, proposals, consultations, assessments, legal decisions, planning permissions, funding approvals, tenders, contract awards, construction, suspension, completion, commissioning and operational opening. Keep planned, approved, contracted, under-construction, completed and operational states distinct. Link relevant records to What If?, Infrastructure Project Observatory, Public Works Coordination, Infrastructure Design Archive and Those Old Times.

## 13. Public events and temporary changes

Represent public events and temporary conditions that materially affect access: concerts, festivals, sports, fairs, markets, temporary pedestrian zones, road closures, transit changes, parking restrictions, shuttle routes and seasonal access changes.

Record organiser or authority, location, dates, operating hours, affected modes, source and update time. Distinguish confirmed arrangements from predictions and user reports. Do not publish personal attendance or infer an individual's participation.

## 14. Cross-sector relationships

Use the shared CMR Data Foundation to connect territorial entities without forcing unrelated systems into a single graph.

Examples:
- A school links to its building, public entrance, published catchment, crossings, walking routes, bus stops and service timetable.
- A hospital links to public entrances, appropriate public emergency access information, accessible paths, public transport, parking and nearby support services.
- A rural settlement links to its population reference, roads, bus services, healthcare access, mobile coverage and published utility-service context.
- An industrial estate links to freight routes, public transport for workers, loading access, environmental constraints and planning status.
- An island community links to ferry and air services, port and airport access, essential services, weather exposure and alternative connections.
- A public event links to its venue, public transport, temporary closures, accessible entrances and parking.

Relationships must state type, direction, effective dates, source and confidence. Proximity does not prove service, access, ownership, dependency or legal connection.

## 15. Cross-product responsibilities

- CMR Wiki owns explanatory articles about places, services, geography, environment, infrastructure, history and public planning records.
- CMR Maps owns appropriate geographic layers, public entrances, destinations, paths, boundaries and public-facing infrastructure.
- CMR Navigation owns journeys to places and services, with opening hours, access rules, disruptions and mode availability where verified.
- CMR What If? owns proposed, cancelled, modified and hypothetical changes, kept separate from current reality.
- CMR Those Old Times owns dated historical geography, land use, services, settlements and infrastructure.
- CMR Data Foundation owns stable identities, typed relationships, provenance, licences, temporal states and quality controls.
- Mobility Observatory and advanced systems own aggregate access, resilience, dependency, environmental and policy analysis.

Do not create a separate map database, independent address system, duplicate routing engine or parallel incident lifecycle for each domain.

## 16. Portugal source strategy

Begin with official, reusable national and local sources:
- DGT, CAOP, SNIG and municipalities for territory, boundaries, land use, planning and spatial datasets.
- INE and Eurostat for population, housing, employment, economic activity and regional statistics.
- APA, SNIRH, IPMA, ICNF and civil-protection authorities for water, environment, weather, protected areas, wildfire and hazard information.
- ERSAR and water or sanitation operators for public service territories, quality reports and service notices.
- ERSE, DGEG, REN, E-REDES and energy operators for public energy information and service context.
- ANACOM and telecommunications operators for public connectivity coverage and service information.
- SNS, health authorities, education authorities, municipalities and official directories for essential destinations and public services.
- Municipalities, intermunicipal communities, CCDRs and regional governments for local plans, projects and consultations.
- Turismo de Portugal, regional tourism bodies and cultural heritage authorities for tourism, recreation and heritage.
- Port authorities, logistics operators, agricultural and forestry authorities for relevant economic and freight context.

These are research starting points, not blanket permission to reuse every dataset. Check the actual publisher, licence, API terms, update cadence, geographic coverage, personal-data content and restrictions. Publicly viewable information is not automatically open data.

## 17. Quality, privacy and safety

Every dataset must record publisher, authoritative role, source URL or identifier, licence, attribution, permitted reuse, geographic and temporal coverage, publication and retrieval times, effective dates, resolution, methodology, transformations, completeness, known gaps, verification state, confidence and responsible review.

Do not infer missing services, opening hours, utility coverage, legal permissions, accessibility or operational status. Keep unknown separate from unavailable and closed. Apply data minimisation, GDPR principles, security review and appropriate aggregation. Do not expose critical-infrastructure vulnerabilities, protected personal information, private property details or sensitive emergency operations.

## 18. Written permissions and institutional cooperation

Use datasets whose licences clearly permit the intended use first. Contact an authority, operator, municipality or rights holder only when a specific gap prevents a defined CMR use, or when an API, detailed dataset, operational feed, permission or clarification is needed.

Potential contact triggers in Portugal include:
- **DGT and municipal GIS/planning departments:** detailed boundary, address, land-use, planning, public-space, building or municipal works data when published services are incomplete or reuse terms are unclear.
- **APA, ARH and SNIRH:** water, flood, coast, environmental monitoring and hydrological data when a current feed, finer resolution or reuse clarification is required.
- **IPMA:** official weather and warning feeds, historical observations or service terms for mobility-impacting conditions.
- **ICNF and ANEPC:** public wildfire, protected-area, civil-protection and hazard information where authoritative data access or interpretation needs clarification.
- **ERSAR and local water/sanitation operators:** public service territories, quality indicators and confirmed service interruptions.
- **ERSE, DGEG, REN, E-REDES and energy operators:** public energy-network context, charging dependencies and service notices. Requests must avoid sensitive network topology or operational data.
- **ANACOM and telecommunications operators:** public broadband/mobile coverage and connectivity-gap information at a permitted geographic resolution.
- **SNS, health authorities, ULS, education authorities and municipalities:** authoritative public-service directories, public entrances, opening information, accessibility and service changes.
- **Turismo de Portugal, regional tourism bodies and cultural-heritage authorities:** visitor information, public access, heritage records and reusable destination data.
- **Airports, ports, railway and transport operators, hospitals, universities and large campuses:** indoor maps, public access paths, live service information and facility-level data where a public dataset is insufficient.
- **NAV Portugal and other aviation rights holders:** written permission where protected AIP/eAIP content, charts, airport plans or derived data are needed beyond permitted use.

For each future contact, identify the organisation and responsible department, exact dataset or permission requested, intended CMR use, affected product, display or redistribution needs, update frequency, attribution, technical format and required licence or written authorisation.

The operational correspondence register, status vocabulary, contact priorities and draft-approval sequence are maintained only in section 15 of `docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md`. This specification defines the policy and contact triggers; it must not maintain a duplicate register.

Do not send requests or represent CMR to third parties without the project owner's explicit instruction. No outreach is needed merely to keep researching public open datasets. When a specific gap makes contact necessary, prepare a concise explanation, contact route, specific questions and ready-to-send draft for the project owner to review and send. The owner may explicitly authorise another sender. No message is sent automatically.

## 19. Portugal coverage and international expansion

Initial scope remains mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Audit coverage by domain and geography, including urban, peri-urban, rural, remote, coastal, mountain and island contexts. Do not claim national completeness because a national dataset exists. Spain is the next planned country after the first Portugal update; other countries require separate source, legal, language, licence and quality research.

## 20. Relationship to other CMR documents

This document owns the cross-sector territorial-context model and institutional-cooperation policy. Dataset-by-dataset findings and correspondence operations are owned by the Portugal Territorial Data Inventory. The research index links to those records and must not duplicate them. Domain-specific requirements remain in:
- PORTUGAL_TERRITORIAL_DATA_INVENTORY for Portuguese dataset findings, source-readiness assessments, unresolved permissions and provider correspondence workflow.
- RESEARCH_AND_DATA_SOURCES for concise research navigation and source categories.
- PORTUGAL_COVERAGE_PLAN for geographic coverage goals and completeness criteria.
- PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION for settlements, places and public transport.
- MAP_SPECIFICATION for map geometry and visual representation.
- CMR_DATA_FOUNDATION_SPECIFICATION for identities, relationships and temporal data.
- ADVANCED_MOBILITY_SYSTEMS_SPECIFICATION for digital twin, resilience, observatory and dependency analysis.
- ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION for passenger, specialist, planning and operational capabilities.
- LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION for current incidents and disruptions.
- WHAT_IF_SPECIFICATION for hypothetical and proposed states.
- THOSE_OLD_TIMES_SPECIFICATION for historical states.
- DATA_STANDARDS for evidence, quality, legal reuse and privacy rules.

## Environmental exposure and pedestrian microclimate extensions

Extend the existing environmental context model with three linked but separately measured or modelled domains:

### Air quality exposure
- Represent monitoring stations, station type, measured pollutants, measurement period, validation state, publication time and retrieval time.
- Distinguish roadside, urban-background, suburban, rural, industrial and other station classifications when supplied by the publisher.
- Support pollutant-specific observations, historical series, official forecasts and modelled spatial estimates as different evidence types.
- Allow route and destination comparisons only when spatial and temporal resolution support them. Identify station distance, coverage gaps and model uncertainty.
- Never present a station measurement as the measured concentration on every nearby street. Label interpolated and modelled values explicitly.

### Environmental noise exposure
- Represent strategic and municipal noise-map editions, transport source, indicator, reference period, calculation method, geographic resolution and responsible authority.
- Support Lden and Lnight where supplied, retaining the original units and definitions.
- Allow users to compare modelled exposure around destinations and along routes, including quieter alternatives where the network and data justify the comparison.
- Preserve map edition history. A strategic noise map is not a live sound-level measurement and must not be presented as one.

### Pedestrian thermal comfort and shade
- Combine weather observations and forecasts with building geometry, tree canopy, land cover and solar position only where the inputs have suitable coverage and resolution.
- Distinguish air temperature, land-surface temperature, shade estimates and derived thermal-comfort indicators.
- Support time-of-day and seasonal route comparisons, shaded public spaces and verified public drinking-water locations.
- Do not infer street-level shade from coarse satellite pixels or treat a regional heat-island layer as a pedestrian-level measurement.
- Publish model inputs, resolution, assumptions, validation status and uncertainty.

These capabilities extend Environmental Journey Intelligence and the Climate and Network Resilience Atlas. They do not create independent environmental databases. Preserve source rights, publication and retrieval dates, geographic coverage and model version for every derived layer.


## Cultural, leisure and entertainment destinations

Extend the canonical place and event model to cover concert venues, theatres, cinemas, museums, galleries, festivals, cultural centres, sports venues, nightlife, family activities, community events, heritage attractions, viewpoints and nature or interpretation trails. Connect each venue and event to its authoritative place, entrance, administrative area, public-transport access, walking and cycling access, parking, accessibility information and relevant road restrictions.

Event records should preserve organiser or publisher, event identity, category, venue, geographic position, start and end times with timezone, recurrence where supplied, cancellation or postponement state, age restrictions where published, accessibility details, ticket provider link, source licence, publication and retrieval times, and last verification. Keep event schedules separate from confirmed operational status. An event listing must not imply ticket availability or guarantee that an event is proceeding.

Use the canonical entertainment specification for media, audio guides and event discovery. Keep cultural and leisure place records within the existing territorial and place models.
