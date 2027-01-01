# Portugal Aviation Coverage Plan

**Status: research baseline, not a verified operational directory.**
**Reference publication: NAV Portugal eAIP AD 1.3, effective 26 November 2026.**
**Geographic scope: mainland Portugal, the Azores, Madeira and Porto Santo.**

## 1. Purpose

Build a complete, source-traceable inventory of Portugal's publicly documented aviation facilities and passenger air connections. Aviation is part of CMR's wider mobility and infrastructure model. It must connect with roads, public transport, ferries, parking, walking, cycling, freight, emergency services, tourism, accessibility, land use, history and regional resilience.

This document is a research baseline. An entry in an aeronautical publication does not prove that a facility is open to the public, currently operational, available for landing by a particular aircraft, or suitable as a passenger destination. Confirm each record with the responsible authority and operator before publishing a user-facing map or access recommendation.

## 2. Official Portuguese source framework

| Source | Primary role | CMR use |
|---|---|---|
| NAV Portugal AIS, eAIP and eVFR | Official aeronautical information, aerodrome and heliport indexes, facility data and effective publications | Primary reference for published aerodrome identifiers, permitted traffic categories and current aeronautical information |
| ANAC | Certification, approval, inspection and oversight of aerodromes, heliports and ultralight strips | Verify legal classification, approval and certification status |
| ANA Aeroportos de Portugal | Airport operation and passenger-facing facilities at its managed airports | Terminal, access, passenger services, parking and operator information |
| SATA Gestão de Aeroportos | Management of several Azores aerodromes | Local airport facilities, operations and passenger access |
| Military AIP and competent military authorities | Military aerodrome information | Do not reproduce operational detail; record only appropriately public, non-sensitive facts |
| DGT and SNIT | Aeronautical easements and public-law land-use restrictions | Contextual land-use and planning layers. The dados.gov.pt SRUP dataset is published under CC BY 4.0 and its metadata was updated 6 March 2026, but its metadata record reports missing resource, documentation, temporal-coverage and frequency fields. Verify the actual service endpoint, coverage and current version before use |
| Municipalities and regional authorities | Local aerodromes, planning, public access and local transport | Local facility status, planning history and landside access |
| EASA and EUROCONTROL | European regulatory and aeronautical information frameworks | Standards, definitions and lawful data access |

Official starting points:
- NAV Portugal AIS: https://ais.nav.pt/
- NAV Portugal current eAIP downloads and amendment status: https://ais.nav.pt/eaip-downloads-en/
- ANAC aerodromes and ultralight strips: https://www.anac.pt/VPT/GENERICO/AERODROMOSPISTASUL/Paginas/AerodromosePistasUL.aspx
- ANAC aerodrome and heliport certification: https://www.anac.pt/vPT/Generico/AerodromosPistasUL/CertificacaodeAerodromoHeliporto/Paginas/Certificacaodeaerodromoheliporto.aspx
- ANA: https://www.ana.pt/
- DGT/SNIT airport and aerodrome restrictions: https://dados.gov.pt/pt/datasets/srup-aeroportos-e-aerodromos/
- EASA: https://www.easa.europa.eu/
- EUROCONTROL: https://www.eurocontrol.int/service/european-ais-database

## 3. Official aerodrome and heliport index

NAV Portugal publishes an official index of aerodromes and heliports in eAIP section AD 1.3. The current publication identified during this research is AIRAC 008-2026, effective 26 November 2026. It distinguishes aerodromes and heliports and records the categories of traffic permitted at each listed facility.

Use this index as a discovery and verification source. Do not copy its facility tables, chart images, detailed facility entries or other protected content into this public repository. NAV Portugal's publication states that its contents are protected by copyright and that reproduction or redistribution requires prior written permission, subject to the stated limited exception for use with the downloaded publication. Obtain written permission or a suitable data licence before storing or republishing AIP-derived tables or detailed records.

The same restriction applies when considering eVFR/VFR Manual content, aeronautical charts, airport plans, runway data, operational details and other NAV Portugal publications. Free public download does not mean open data or permission for bulk extraction, republication or derivative databases.

The research inventory must therefore track:
- The source publication and section, such as eAIP AD 1.3 or eVFR GEN 2.4.
- The publication edition, AIRAC amendment, effective date and retrieval date.
- Whether the source is being used for discovery, internal verification, display, storage or redistribution.
- The applicable copyright notice, licence or written permission.
- The responsible authority or operator that can independently confirm facility identity, classification, approval and access.
- The CMR record's own source and evidence, without presenting a protected source table as CMR-owned open data.

AIP traffic categories such as international, national, IFR, VFR, scheduled, non-scheduled, general aviation, military and other must remain source classifications. Do not translate them into public-access, passenger-service or landing-permission claims.

## 4. Facility status and permitted access

Do not infer that a facility is open to the public because it appears in an aeronautical index. Do not infer that a civil aircraft may land at a location because CMR maps it. NAV Portugal's AIP describes restrictions on landing at aerodromes not listed in the AIP, subject to emergency and special-permission exceptions. The authoritative current publication and competent authority must be checked for any operational question.

For each CMR record, independently verify and separately store:
- Legal facility type and competent authority.
- Certification, approval or registration status.
- Published permitted traffic category.
- Public access status and any prior-permission requirement.
- Passenger, cargo, general-aviation, emergency or specialist service availability.
- Operational status and effective period.
- Restrictions, exceptions and source edition.

A certification entry is not proof of scheduled passenger service. A published flight is not proof of a confirmed booking. A mapped facility is not proof of public access or landing permission.

## 5. Open-data cross-checks and operator portfolios

Use reusable geographic datasets to build an independent CMR inventory and cross-check facility coverage:
- DGT's **Transport Networks of Mainland Portugal 1:200,000** dataset includes the railway network, road network, airports and maritime transport. The dataset was updated on 3 December 2026 and is published under CC BY 4.0. Its 1:200,000 scale is suitable for regional discovery and context, not detailed terminal, runway or approach mapping. Its metadata record reports missing temporal coverage and update-frequency fields. Verify the actual WMS/WFS or ATOM service, data version, completeness and geometry suitability before import.
- DGT/SNIT's **SRUP Airports and Aerodromes** dataset covers aeronautical easements and public-law restrictions in mainland Portugal. Its metadata was updated on 6 March 2026 and identifies CC BY 4.0. The metadata record has missing resource links, documentation, temporal coverage and update frequency. Treat it as a discovery lead until the actual data service and current legal geometry are confirmed.
- ANA's published airport portfolio lists ten Portuguese airports: Lisboa, Porto, Faro, Beja, Madeira, Porto Santo, Ponta Delgada, Santa Maria, Horta and Flores. This is ANA's own operating portfolio, not a complete list of Portuguese aerodromes or heliports.
- ANAC publishes certification and approval responsibilities for aerodromes, heliports and ultralight strips, and a list of certified aerodrome flight-information service providers. Its published AFIS list includes municipal providers at Bragança, Castelo Branco, Coimbra, Évora, Ponte de Sor, Portimão, Vila Real and Viseu, plus SATA Gestão de Aeroportos for Corvo, Graciosa, Pico and São Jorge. Treat this as a service-provider cross-check, not a complete aerodrome inventory or proof of passenger service or public access.

Do not infer that a dataset's open licence covers unrelated AIP content, operator data, imagery, charts or airport plans. Record the licence and attribution separately for every source and every derived layer.

## 6. Inventory expansion beyond the eAIP index

The eAIP index is a starting point, not the complete CMR facility universe. Research and classify the following separately:
- Approved ultralight strips and their current approval status.
- Private, municipal, recreational and general-aviation landing sites.
- Seaplane facilities and legally recognised water landing areas.
- Glider, parachuting, ballooning and other aviation sport sites.
- Hospital, emergency medical, firefighting, civil-protection and other specialist helipads.
- Closed, abandoned, relocated, converted and historical aerodromes.
- Facilities under construction, proposed or subject to planning applications.
- Airport support installations and aviation-related infrastructure, where public mapping is lawful.
- Uncrewed aircraft systems (UAS/drones) as a distinct regulatory and mobility topic. Map public regulatory restrictions and designated facilities only from authoritative sources. Do not provide operational drone flight planning or imply that a drone may fly in a mapped area.

Every additional record needs an authoritative source. Do not treat a directory, hobbyist map, aerial image or social post as proof of approval or current operation.

## 7. Facility record and status model

Every facility record should include:
- Stable CMR identifier and official names, aliases and language variants.
- Facility class and sub-class, plus the authority's original classification.
- ICAO location indicator where assigned, other source identifiers and explicit identifier type.
- Coordinates, reference point, elevation and geometry with source and accuracy.
- Operator, owner, competent authority and contact channel where public.
- Certification, approval, registration and publication status as separate fields.
- Permitted traffic categories and operating conditions exactly as published.
- Public access status: public, restricted, private, military, emergency-only, by prior permission, closed or unknown.
- State in time and project status as separate fields, with effective dates, using the words in [Data Standards](DATA_STANDARDS.md#status-words).
- Passenger, cargo, general-aviation, emergency and specialist service availability as separate attributes.
- Source URL, source document and edition, publication date, effective date, retrieval date, verification date, licence and confidence.
- Review history, change reason and superseded record links.

A published location indicator is not proof of public access. A certification record is not proof that scheduled passenger flights operate. A flight timetable is not proof of a confirmed booking.

## 8. Airport and aerodrome infrastructure coverage

Where source rights and public access permit, map:
- Aerodrome boundary and public entrance.
- Runways and landing areas with published designations, geometry, dimensions, orientation, surface, declared distances and lighting.
- Taxiways, aprons, stands, hangars and public-facing support buildings.
- Passenger terminals, cargo terminals, check-in, security, gates, baggage reclaim and arrivals/departures facilities.
- Public roads, junctions, roundabouts, pedestrian paths, cycle links, bus stops, railway stations, taxi ranks and shuttle stops.
- Short-stay and long-stay parking, accessible spaces, EV charging, rental-car areas, drop-off and pickup zones.
- Publicly accessible facilities such as toilets, information desks, assistance points, waiting areas and passenger services.
- Freight access, logistics areas and public-facing cargo facilities.
- Indoor terminal maps with levels, public corridors, lifts, escalators and accessible routes.

Keep airside, landside, public, staff-only and restricted areas distinct. Do not map sensitive security arrangements, access-control weaknesses, restricted military infrastructure or operational procedures.

## 9. Whole-journey and regional mobility perspective

Treat an air journey as one part of a complete door-to-door trip:
- Origin access by walking, cycling, private car, taxi/TVDE, bus, coach, rail, metro, ferry and other available modes.
- Airport arrival buffers and published check-in, baggage and boarding deadlines.
- Terminal changes, accessibility assistance, baggage collection and customs or border-control requirements when officially documented.
- Connections between flights and ground services, distinguishing protected connections from self-transfers and separate tickets.
- Airport parking, drop-off, pickup, rental-car collection and return, charging and onward travel.
- Disruption impact across the entire itinerary, including missed connections and last-service constraints.
- Regional and inter-island air links as part of island connectivity, while preserving ferry and surface alternatives.
- Rural access to airports and essential services, including realistic travel times and service frequency.
- Tourism, employment, education, healthcare, freight and public-service connectivity, with aggregate and privacy-preserving analysis.

Do not assume that the closest airport is the best option. Compare total journey time, cost, reliability, accessibility, transfer risk and available service frequency.

## 10. Freight, emergency services and specialist aviation

Aviation is not limited to passenger travel. CMR may document public-facing information about:
- Air cargo routes and airport freight facilities.
- Freight access roads, loading areas and connections to logistics parks, ports, rail terminals and industrial areas.
- Medical evacuation and emergency helicopter infrastructure, at a public-information level.
- Firefighting and civil-protection aviation facilities and publicly announced seasonal activity.
- Search-and-rescue bases and public emergency-service facility information where disclosure is appropriate.
- General aviation, flight schools, maintenance providers, aircraft rental and flying clubs where the information is public and reusable.

Do not expose sensitive emergency readiness, deployment patterns, response times, security arrangements or restricted operational locations. Do not turn specialist facilities into public navigation destinations without verified access permission.

## 11. UAS and drone context

Treat UAS as a separate but related aviation domain. CMR may provide sourced public information about registration obligations, operator responsibilities, published geographical zones, restrictions, designated flying sites and official links to competent authorities. The applicable rules, maps and dates must be explicit.

CMR must not create drone flight plans, calculate operational clearances, recommend routes through controlled airspace or present a map as permission to fly. Users must be directed to current official aviation information and the relevant authority.

## 12. Land use, environment and communities

Where official and reusable data exists, connect aviation facilities to:
- Aeronautical easements and legally established safeguarding zones.
- Municipal land-use plans and planning applications.
- Noise and environmental assessment publications.
- Surface access, congestion, public transport capacity and parking impacts.
- Carbon and energy reporting, with clear boundaries between measured, reported and modelled emissions.
- Local economic and regional connectivity indicators.
- Habitat, protected-area and environmental constraints where public mapping is lawful.

A planning restriction is not automatically a navigational restriction. Do not interpret legal boundaries or noise contours as legal advice. Preserve the issuing authority, legal instrument, geometry version and effective date.

## 13. Historical and proposed aviation infrastructure

CMR Those Old Times should preserve dated airports, airfields, heliports, runways, terminals, airlines, air routes and abandoned facilities. CMR What If? should preserve proposed, modified, delayed, cancelled and never-built aviation infrastructure.

Historical and hypothetical facilities must never enter current maps as operational destinations or be used by Navigation. Record evidence class, dates, source material, uncertainty and relationship to any facility built later.

## 14. Coverage workflow and quality gates

For every region:
1. Import the current official aerodrome and heliport indexes under permitted terms.
2. Reconcile facility names and identifiers with ANAC, NAV Portugal and operator records.
3. Identify additional approved ultralight strips, local facilities and specialist sites.
4. Confirm legal classification, certification or approval, access conditions and operating status.
5. Link facilities to administrative geography, roads, public transport, parking and passenger services.
6. Assess map geometry, indoor mapping availability, accessibility and data licences.
7. Record missing, disputed, stale or restricted information explicitly.
8. Audit coverage by facility type and region before claiming completeness.

Initial coverage must include mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Publish coverage metrics separately for airports, aerodromes, ultralight strips, heliports, historical facilities and passenger flight services.

## 15. Source and safety rules

The eAIP index states that civil aircraft are generally not permitted to land at aerodromes not listed in the AIP except in a real emergency or where special permission has been granted. CMR must not imply that map inclusion authorises access or landing.

Do not reproduce protected aeronautical charts, airport plans or flight data without checking their licences and terms. Do not provide pilot navigation, flight planning, dispatch, air traffic control, aircraft performance calculations, approach or departure instructions, obstacle-clearance assessments or operational safety advice.

Keep operational aeronautical information separate from passenger-facing status. Preserve source issue, effective time, retrieval time, expiry and supersession. Unknown or stale data remains unknown or stale.

## 16. Relationship to the wider CMR documentation

The cross-sector territorial context, including essential services, utilities, environment, hazards, land use, economic activity and public planning, is defined in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

The canonical aviation requirements live in section 38 of `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. This coverage plan defines the Portuguese research inventory and workflow.

Related requirements:
- `docs/CMR_DATA_FOUNDATION_SPECIFICATION.md`: identities, relationships, geometry and temporal state.
- `docs/MAP_SPECIFICATION.md`: public-facing aviation and landside geometry.
- `docs/PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md`: airports as places and air links as passenger services.
- `docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md`: door-to-door passenger journeys and ground access.
- `docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md`: full journey costs and flight disruption impact.
- `docs/LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md`: authorised passenger-facing flight and airport disruptions.
- `docs/PARKING_SPECIFICATION.md`: airport parking, pickup, drop-off and rental-car access.
- `docs/THOSE_OLD_TIMES_SPECIFICATION.md`: historical aviation infrastructure.
- `docs/WHAT_IF_SPECIFICATION.md`: proposed and hypothetical aviation infrastructure.
- `docs/ADVANCED_MOBILITY_SYSTEMS_SPECIFICATION.md`: regional connectivity, resilience, infrastructure and aggregate analysis.
- `docs/RESEARCH_AND_DATA_SOURCES.md`: source register and licensing.
