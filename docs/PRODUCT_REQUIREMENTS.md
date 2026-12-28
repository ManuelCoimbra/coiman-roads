# Product Requirements

**Status: Concept-stage requirements, not proof of implementation.**

## Product model
CMR consists of five product areas: CMR Wiki, CMR Maps, CMR Navigation, CMR What If? and CMR Those Old Times. They should share a common geographical foundation and stable entity identifiers while retaining distinct purposes.

## CMR Wiki scope
CMR Wiki covers roads and infrastructure, plus regions, municipalities, parishes, cities, towns, villages, settlements, boundaries, population, area, history, public transport operators, networks, stations and stops. Closed, abandoned and superseded infrastructure must remain documented as historical records.

## Public transport and navigation data
Separate scheduled timetables, real-time predictions, observed operations and service alerts. Prioritise current official operator and authority sources. Display source and update timestamps. Never infer that a service is on time from missing or stale data. Verify each operator's actual feed coverage and do not assume CP or Fertagus exposes a public real-time API.

## CMR Those Old Times
CMR Those Old Times is a dedicated historical road-infrastructure experience. It combines historical Wiki articles, a map with a draggable timeline and manual date selection, and curated historical events. It must distinguish documented facts, reconstructions and uncertain interpretations. Historical road states must never be silently presented as current infrastructure or used for active navigation. Its initial research focus is Portugal, with carefully scoped historical coverage of territories connected to Portuguese history. Spain and other countries may be considered as separate geographic expansions.

## Delivery order
1. Establish the project foundation and CMR Wiki.
2. Build and validate Portuguese road documentation and source records.
3. Develop supervised signage and infrastructure reference workflows.
4. Develop CMR What If? research and presentation.
5. Define and research CMR Those Old Times, including historical sources, chronology and map-state requirements.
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
- Navigation may consume only operational road data that meets explicit quality thresholds.
- What If? entities must remain outside operational routing.
- Source, licence, dates, verification state and change history must be traceable.

The project owner retains final authority over scope, branding, architecture, licensing, reference designs and implementation gates. Claude may investigate and recommend, but must not silently turn proposals into approved decisions.
