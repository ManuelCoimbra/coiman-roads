# Portugal Coverage Plan

**Status: Initial planning framework. No completeness claim is made.**

## Geographic scope
The first planned release covers mainland Portugal, all nine islands of the Azores, Madeira and Porto Santo.

## First regional completion priority: Área Metropolitana de Lisboa

The **Área Metropolitana de Lisboa (AML)** is CMR's first priority for full regional completion. It is the first region intended to pass the end-to-end regional coverage and quality acceptance process, and the first regional benchmark for the data pipelines, maps, routing, offline packages and cross-product workflows.

Use the official AML administrative scope, comprising these 18 municipalities:
- Alcochete
- Almada
- Amadora
- Barreiro
- Cascais
- Lisboa
- Loures
- Mafra
- Moita
- Montijo
- Odivelas
- Oeiras
- Palmela
- Seixal
- Sesimbra
- Setúbal
- Sintra
- Vila Franca de Xira

The AML's official municipality list is published at https://www.aml.pt/municipios/. The region includes Grande Lisboa and the Península de Setúbal, on both sides of the Tagus estuary. Use the authoritative boundary dataset and record its version, licence and effective date. The often-cited 118-parish count and parish membership are provisional until checked against the selected current administrative-boundary release. Do not use that count as a coverage denominator before verification.

Regional completion is measured across municipalities, parishes, settlements, road and transport networks, public-facing destinations, historical content and applicable territorial domains. Track Wiki, Maps, Navigation and What If? readiness independently. A region is not complete merely because its map renders or its Wiki has many articles. Navigation coverage requires its stricter topology, access, legal, operational-data, freshness and safety criteria. Publish unavailable or provisional capabilities honestly.

Cross-boundary routes and services must connect AML to adjacent regions where needed for continuity. Those connections do not expand the AML administrative completion boundary. After AML passes its acceptance review, use the measured methods and storage results to plan the next regional expansion. The next region must be selected through a documented review rather than assumed in advance.

AML is a priority sequence, not permission to bypass source licensing, validation, privacy, safety, budget or project-owner approval gates. It does not authorise data acquisition, external integrations, spending or implementation by itself.

## Administrative coverage
Plan coverage against current official administrative boundaries and identifiers. Include all municipalities and parishes in the agreed scope. Record boundary dataset source, version, licence and effective date.

Administrative boundaries are not road-network boundaries. Keep administrative entities linked to, but distinct from, roads and infrastructure.

## Administrative and settlement coverage
Cover every municipality and parish, and document cities, towns, villages and other named settlements. Keep settlement footprints distinct from administrative boundaries. Record population with reference year and source, and area with boundary version and source.

## Road coverage
Create a coverage inventory by region and road class. Track documented routes and segments, junctions, exits and roundabouts, bridges, viaducts, tunnels and service areas, signage and lane-level evidence, missing or disputed sections, last verification date and evidence quality.

## Public transport coverage
Inventory operators and authorities by region and mode. Include rail, metro, light rail, tram, bus, coach, ferry and other passenger services. Create station, stop, platform, route, line, interchange and operator records. Full articles are appropriate for popular, historically important and complex stations; every stop should still have a structured record.

For each operator assess official schedules, GTFS/NeTEx, real-time trip updates, vehicle positions, service alerts, live website/app information, licence, update cadence and gaps. Never assume a static timetable provides live status.

## Historical and abandoned infrastructure
Preserve closed, abandoned, replaced and demolished infrastructure as dated records. Research examples such as the ex-IP5 and abandoned service areas near Guarda only after verifying exact identities, locations and histories.

## Priority and completeness
Prioritisation may consider network importance, connectivity, traffic role, data availability and user value. Do not claim complete Portugal coverage until agreed criteria are met and audited.

## A Raia and cross-border context
Where roads approach or cross the Spanish border, document the Portuguese-side network and its connections accurately. Cross-border context may be recorded for continuity, but it does not expand the first-release commitment into a full Spanish road-network release.

## Islands
Plan island coverage independently so ferry connections, geographic separation and local road classifications are represented correctly. Do not treat maritime links as road segments.

## Aviation and aerodrome coverage

Inventory airports, civil aerodromes, airfields, ultralight strips and heliports across mainland Portugal, the Azores, Madeira and Porto Santo. Distinguish legal classification, operator, certification or approval, operational status, public access conditions and validity periods. Include regional and inter-island air links where reliable data exists. Connect each facility to roads, public transport, parking, pickup and drop-off, accessibility and other modes. Use ANAC, NAV Portugal AIS and airport operators as starting points, checking licences, reuse rights and freshness. Do not assume that a facility is open to the public or authorised for every operation. The detailed facility inventory and workflow are in [Aviation Coverage Plan](AVIATION_COVERAGE_PLAN.md), with canonical requirements in [Aviation, Aerodromes and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## Whole-network coverage

Portugal coverage must connect road, rail, public transport, aviation, maritime and ferry services, walking, cycling, parking, logistics and essential destinations. Treat the mainland, nine Azores islands, Madeira and Porto Santo as connected but geographically distinct mobility systems. Record inter-island and mainland connections as scheduled services with their own operator, timetable, fare, transfer and disruption evidence. Do not represent a ferry or flight as a road segment. Compare coverage and access to healthcare, education, employment, public services and tourism across urban, rural and island communities.

## Cross-sector territorial coverage

The Portugal coverage inventory must extend beyond transport networks. Track public-facing destinations and datasets for healthcare, education, civic services, social support, utilities at safe public levels, land use, environment, hazards, employment, industry, agriculture, tourism, culture, recreation, housing and public planning. Audit coverage separately across mainland Portugal, the Azores, Madeira and Porto Santo, and across urban, peri-urban, rural, remote, coastal and mountain areas. Record publisher, licence, resolution, update cadence, geographic gaps and verification status. Do not claim completeness because a national dataset exists. The canonical domain model and source strategy are in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Territorial source inventory

Use `docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md` to track candidate datasets, licences, coverage, resolution, update cadence and gaps. The inventory is a research register, not a complete list of Portuguese facilities or an approved import list. Audit each domain separately across mainland Portugal, the Azores, Madeira and Porto Santo.
