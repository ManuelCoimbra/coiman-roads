# Place, Settlement and Destination Coverage Specification

**Status: Concept-stage requirements.** This documentation does not authorise map or navigation implementation.

This file owns administrative geography, settlement and place identity requirements, closed or historical place states, cross-product map relationships and destination coverage.

## 1. Scope

CMR Wiki must document the geography, public-facing destinations and transport systems of Portugal, not only its roads. It should connect settlements to healthcare, education, civic services, commerce, public spaces, tourism, utilities and environmental context where reliable, reusable information exists. The detailed cross-sector scope is defined in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Initial coverage includes mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Spain is the next planned country after the first Portugal update. Other countries require separate research and approval.

## 2. Administrative geography and settlements

Cover regions, statistical regions, districts, autonomous regions, municipalities (concelhos), parishes (freguesias), cities (cidades), towns (vilas), villages (aldeias), localities, neighbourhoods and other useful named settlements.

Keep legal administrative units, statistical regions and settlement footprints distinct. A city is not automatically equivalent to its parish or municipality. Settlements can cross administrative boundaries.

Each place article should include, where available:
- Official name, aliases, historical names and entity type.
- Administrative hierarchy and stable official identifiers.
- Map, boundary or settlement footprint, representative point and neighbouring places.
- Area in km², source and boundary version.
- Population, census/reference year, source and statistical definition.
- Population density only when the population and area use compatible geographic units.
- History, boundary changes, notable places and infrastructure.
- Roads, railways, stations, stops, routes and other public transport.
- Sources, licences, verification status and last reviewed date.

Never present municipal population as city population or use municipal area as the area of a settlement. Preserve historical boundary versions and explain changes in names, hierarchy and legal status.

## 3. Maps and boundaries

Use official boundary datasets where available. Record publisher, version, effective date, coordinate reference system, licence, scale and accuracy. Support current and historical boundaries, parent/child relationships, neighbouring-area queries and boundary changes such as mergers or splits. Keep settlement footprints separate from administrative polygons.

## 7. Closed, abandoned and superseded places

Preserve records for former roads, abandoned facilities, closed stations/stops, disused bridges/tunnels, demolished structures, former settlements and replaced infrastructure.

Examples for research include the ex-IP5 and abandoned service stations near Guarda. Verify the exact segment/facility, historical name, location, dates, ownership and current condition before creating factual records.

Use distinct states: operational, temporarily closed, permanently closed, abandoned, demolished, converted, replaced and historical. Record effective dates and sources. An abandoned facility must never appear as an available service or open business in navigation.

Do not assume every former IP5 segment has the same current classification. Link historical road identity to current successor roads where evidence supports it.

## 8. CMR Maps and Navigation integration

Use stable IDs for places, boundaries, stations, stops, operators, routes and infrastructure. Wiki articles and map features should link to each other when mapping is authorised.

Future multimodal navigation may combine verified pedestrian access, current schedules, fresh operator predictions and alerts, transfer times, accessibility constraints, and road/pedestrian connectivity. It must expose source freshness and uncertainty. It must not route passengers to closed or abandoned facilities as operational destinations.

## 9. Spain and future countries

Portugal is the first-release scope. Spain is the next planned country after the first Portugal update, subject to a separate research and approval gate.

Before Spanish coverage begins, research its administrative hierarchy, municipalities and settlement categories, official boundaries, population/area statistics, road classifications, authorities, signage rules, transport operators, timetable and real-time feeds, languages, historical geography and licences.

Other countries follow the same process with country-specific terminology and law. Do not force Portuguese administrative or transport categories onto another country.

## 10. Approval gates

The project owner must approve the first pilot areas and operators, source hierarchy, punctuality categories and thresholds, boundary and statistical datasets, automated access to operator websites/APIs, and any transition from research to map or navigation implementation.

## Essential destinations and territorial context

Place records should connect to public-facing healthcare, education, social support, emergency-service locations, municipal services, libraries, markets, parks, beaches, heritage sites, employment areas and other useful destinations. Record official service identity, public entrance, opening hours, service conditions, accessibility, source and verification date where available. Keep service availability separate from building existence. Do not publish protected shelter details, personal service-user data or sensitive emergency operations. Utilities, environment, land use, hazards and aggregate demographic context follow the canonical territorial specification.

## Whole-network place and interchange coverage

Treat transport facilities as connected places within the geography they serve. Link airports, aerodromes, heliports, ports, ferry terminals, railway stations, bus and coach terminals, metro stations, mobility hubs, parking facilities and shared-mobility sites to their surrounding settlements and administrative areas. Record the pedestrian and accessible paths between modes, not only the facility's representative point.

Passenger aviation and maritime services should appear in the wider transport directory when reliable operator schedules exist. Keep flight and ferry services distinct from surface routes. Document cargo and logistics facilities where they have a public or regional mobility role, while keeping restricted operational areas separate. Compare the availability of services across mainland, rural, remote and island communities. The Portuguese aviation facility inventory is in `docs/AVIATION_COVERAGE_PLAN.md`.

## Entertainment venues and event relationships

Represent entertainment venues and temporary event locations as canonical places linked to event records, public entrances and transport access. Support concert halls, theatres, cinemas, museums, galleries, cultural centres, sports venues, festival grounds, nightlife areas and community activity locations. Link events to scheduled public-transport services, temporary service changes, road closures, pedestrian access, parking, cycling and accessible routes where authoritative data exists.

Preserve organiser, event source, licence, event dates, timezone, status, last verification and accessibility attributes. Treat event feeds as time-sensitive. Distinguish announced, scheduled, updated, postponed, cancelled, completed and unverified states when supported by evidence. Do not infer ticket availability, admission rights or live attendance from an event record.
