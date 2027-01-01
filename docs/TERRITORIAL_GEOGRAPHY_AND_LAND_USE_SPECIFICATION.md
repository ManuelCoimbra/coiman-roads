# Territorial Geography and Land Use Specification

**Status: Concept-stage requirements.** This specification defines the cross-sector territorial context model and research boundaries. It does not authorise data acquisition, external contact, implementation or release.

This file owns geographic scope, settlements, land use, buildings, addresses, public destinations, economic and social context, planning, public events and geographic coverage.

## 1. Purpose

CMR is a mobility, infrastructure and territorial information platform. It must explain not only how people and goods move, but also the places they move through, the services they need, the infrastructure those services depend on and the conditions that affect access.

A place is more than a road network with a name. A municipality, neighbourhood, island, rural settlement, industrial area or coastal community has geography, buildings, public services, economic activity, natural systems, infrastructure dependencies and a changing history.

This is a cross-cutting specification, not a separate top-level product. It complements transport-specific requirements and connects CMR Wiki, Maps, Navigation, What If? and Those Old Times.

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

## 19. Portugal coverage and international expansion

Initial scope remains mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Audit coverage by domain and geography, including urban, peri-urban, rural, remote, coastal, mountain and island contexts. Do not claim national completeness because a national dataset exists. Spain is the next planned country after the first Portugal update; other countries require separate source, legal, language, licence and quality research.

## Cultural, leisure and entertainment destinations

Extend the canonical place and event model to cover concert venues, theatres, cinemas, museums, galleries, festivals, cultural centres, sports venues, nightlife, family activities, community events, heritage attractions, viewpoints and nature or interpretation trails. Connect each venue and event to its authoritative place, entrance, administrative area, public-transport access, walking and cycling access, parking, accessibility information and relevant road restrictions.

Event records should preserve organiser or publisher, event identity, category, venue, geographic position, start and end times with timezone, recurrence where supplied, cancellation or postponement state, age restrictions where published, accessibility details, ticket provider link, source licence, publication and retrieval times, and last verification. Keep event schedules separate from confirmed operational status. An event listing must not imply ticket availability or guarantee that an event is proceeding.

Use the canonical entertainment specification for media, audio guides and event discovery. Keep cultural and leisure place records within the existing territorial and place models.
