# Provisional Roadmap

**Planning document only. No dates or delivery commitments are implied. Major phase transitions require project-owner approval.**

## Phase 0 — Project foundation
- Define scope, terminology and contribution rules.
- Establish source, licence and data-quality policies.
- Compare architecture options.
- Define shared identifiers and relationships across all five product areas.
- Select software and data licensing before distributing reusable code or datasets.

## Phase 1 — CMR Wiki foundation
- Design information architecture and article types.
- Define place, administrative boundary, settlement, road, station, stop, operator and route entities.
- Establish citation, population-statistics and source-recording conventions.
- Build a small, reviewed Portugal pilot.

## Phase 2 — Portugal coverage
- Cover mainland Portugal, the Azores and Madeira, including Porto Santo.
- Document all municipalities and parishes, plus cities, towns, villages and settlements.
- Add boundary maps, population and area statistics with dates and sources.
- Expand road, station, stop and public transport records.
- Document closed, abandoned and superseded infrastructure.
- Track missing, disputed and outdated information.

## Phase 3 — Public transport data research
- Build an operator-by-operator source and capability matrix.
- Verify official schedules, GTFS, GTFS Realtime, NeTEx, SIRI and APIs where available.
- Research CP and Fertagus live-information capabilities and permitted integration methods.
- Define freshness, fallback, delay and punctuality rules.
- Obtain owner approval before automated extraction or production integration.

## Phase 4 — Signage and infrastructure references
- Catalogue road-sign types and examples.
- Record applicable Portuguese standards and source documents.
- Develop supervised workflows for junction panels, signs and road markings.
- Keep approved, provisional, corrected and rejected examples separate.

## Phase 5 — CMR What If?
- Define historical and proposal data structures.
- Research cancelled, delayed, modified and unbuilt infrastructure.
- Label documented, reconstructed and hypothetical material.
- Ensure What If? data cannot enter operational routing.

## Phase 6 — CMR Those Old Times- Define historical periods, article types and event records.
- Research dated road corridors, Roman routes, medieval networks and later infrastructure.
- Document the Portuguese Kingdom, overseas connections, Republic, dictatorship, Carnation Revolution, Expo 98 and contemporary changes.
- Design the historical map, draggable timeline and manual date selector.
- Keep historical geometry, uncertainty and source provenance explicit.
- Treat Spain and other countries as separately scoped expansions.

## Phase 7 — CMR Maps planning and authorisation
- Assess geographic datasets and licences.
- Define accuracy and validation requirements.
- Review the existing Portugal map and its suitability.
- Obtain explicit project-owner approval before implementation.

## Phase 8 — Detailed mapping
- Develop road geometry and connectivity.
- Add junctions, ramps, bridges, tunnels and elevation.
- Add lane-level information where reliable sources support it.
- Add geolocated signage and road markings.
- Validate geometry against permitted authoritative sources.

## Phase 8B — Journey cost and vehicle intelligence research
- Research official toll tariffs and vehicle classes, DGEG fuel prices, Mobi.E charging tariffs, operator fares, municipal/private parking tariffs and licensed taxi/TVDE pricing.
- Define total journey cost calculations and fare-product comparison.
- Define vehicle profiles and a defensible, calibrated vehicle-specific consumption model.
- Research legal speed-limit, fixed-camera and average-speed enforcement data and country-specific restrictions.
- Design user alerts and Waze-style reports with corroboration, moderation and expiry.
- Complete privacy review before learning segment-level speed or efficiency profiles.

## Phase 9 — Live disruption intelligence research
- Build a source matrix for road authorities, concessionaires, emergency services, transport operators, news publishers and user reports.
- Verify official alert feeds, APIs, website notices, GTFS Realtime, NeTEx, SIRI and permitted news feeds.
- Define incident records, source provenance, confidence, severity, freshness and lifecycle rules.
- Design user-report moderation, duplicate detection and corroboration.
- Define road and public transport disruption impact on route feasibility.
- Complete privacy and security assessment for optional saved journeys and recurring-route alerts.
- Obtain explicit approval before automated collection, background location processing or production integration.

## Phase 10 — CMR Navigation
- Evaluate routing engines and data requirements.
- Define minimum data-quality thresholds for routable roads.
- Integrate live disruption intelligence only after source, licence, privacy and operational reviews.
- Define multimodal alternatives and transfer-feasibility rules.
- Develop routing only after adequate geographical coverage and reliable operational data exist.

## Phase 9 — CMR Navigation
- Evaluate routing engines and data requirements.
- Define minimum data-quality thresholds for routable roads.
- Investigate reliable traffic and parking data sources.
- Develop routing only after adequate geographical coverage exists.

## Phase 10 — Spain expansion
- Start after the first Portugal update, subject to project-owner approval.
- Research Spanish administrative divisions, settlements, road classifications, signage and transport operators.
- Establish official data sources, language and licence policies.
- Preserve cross-border continuity without assuming Portuguese rules apply in Spain.

## Phase 11 — Further international expansion
- Evaluate additional countries individually.
- Add country-specific road classifications, authorities, signage and regulations.
- Preserve common data structures while supporting national differences.
- Research transport card and fare-product models, beginning with Navegante, Andante, CP cards/passes and regional/island schemes. Separate physical support from stored fare products and document official coverage, validity, transfer, validation and top-up rules.
- Assess authorised booking and ticketing integrations, passenger-rights information sources, rural and island services, freight restrictions, mobility hubs, emissions factors, group journey coordination, parking/charging reservations, cross-border rules and private journey sharing.
- Keep all booking, payment, reservation, card access, account connection and personal-data features behind explicit owner approval and operator/legal agreements.
