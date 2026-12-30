# Parking Specification

**Status: Future product requirements. Live availability depends on reliable data access.**

## Parking information model
Potential records include parking facilities and regulated areas, individual legal on-street spaces where supported, facility entrances and exits, total capacity and space types, restrictions, pricing, payment methods, operating hours, garage height limits, vehicle restrictions and walking access.

A facility's geographic centre must not be treated as its vehicle entrance. Routing should target the actual entrance when verified.

## Static and live information
Keep static inventory separate from live occupancy.

Live states:
- **Available:** supported by a recent, reliable feed.
- **Full:** supported by a recent, reliable feed.
- **Unknown:** no sufficiently recent or reliable information exists.

Every live observation should carry source, observation time, freshness policy and reliability information. Never display stale data as current.

## Ranking and routing
Future parking discovery may rank options by availability, price, restrictions, vehicle compatibility and walking distance. Route calculations must account for actual entrances and legal access.

## Data acquisition
Investigate municipal, operator and sensor feeds. Lisbon EMEL datasets may be a useful initial research source for static regulated parking and on-street spaces, subject to current availability and licence review. Do not promise live occupancy without a dependable operational feed.
## Kerbside and curbside rules

Extend parking records to regulated kerbside segments and individual bays where supported. Include loading zones, short-stay parking, resident/permit areas, taxi ranks, TVDE pickup/drop-off, accessible bays, bus stops, cycle lanes, delivery areas, school drop-off zones and temporary restrictions.

Each rule needs geometry, road side, permitted vehicle/user category, days and hours, maximum duration, payment or permit requirement, effective dates, source and verification. Keep static legal rules separate from live occupancy. An empty kerb is not evidence that parking is legal. Navigation must use the correct access side and must not advise enforcement evasion.

Research municipal rules individually. Do not assume a rule or permit from one municipality applies elsewhere. Link curbside segments to the shared road and parking entities rather than creating a separate parking map.
## Parking permits, access credentials and payment accounts

Keep parking infrastructure and legal parking rules separate from the user's permit or payment account. Link them through stable identifiers and jurisdiction-specific eligibility checks.

Support structured records for:
- Resident parking permits and assigned zones.
- Company and professional permits.
- Visitor permits and temporary authorisations.
- Electric-vehicle parking entitlements, including Lisbon's Dístico Verde.
- Accessible parking cards and reserved spaces.
- Historic-area and other controlled-area access permits.
- Loading/unloading, delivery, taxi, TVDE, school and event access.
- Workplace, campus, residential garage, private car park and park-and-ride subscriptions.
- Parking payment accounts and apps, including EMEL ePark, Via Verde Estacionar and other municipal/private providers.

For each permit or account, record issuer, holder category, associated vehicle or registration plate where applicable, authorised area, exact entitlement, days/hours, maximum duration, fees, validity, renewal, conditions, source and last legal verification. Distinguish permission to enter, permission to stop, permission to load/unload, permission to park and tariff exemption. Do not infer one from another.

Lisbon-specific research must distinguish:
- EMEL Dístico de Residente, which applies to eligible residents within regulated parking areas and the assigned zone.
- Dístico Verde, which is an electric-vehicle parking entitlement, not a general circulation permit or ZER exemption.
- EMEL controlled-area and historic-neighbourhood access permits, which have different categories and access conditions.
- Lisbon ZER circulation rules, which belong to the legal road-rule and vehicle-access model rather than the parking-permit model.

Use official municipal and operator sources. Verify current regulations, tariffs, permit conditions and boundaries before routing or displaying eligibility. Never assume that a permit issued by Lisbon applies in another municipality.

## Airport and aerodrome parking

Include airport and aerodrome car parks, short-stay and long-stay areas, drop-off and pickup zones, rental-car return areas, accessible spaces, charging facilities, shuttle links and pedestrian routes to the correct terminal. Record operator, public access, tariffs, restrictions, booking requirements, vehicle limits, opening periods and source freshness. Live space availability and reservations require authorised provider data. Do not treat a drop-off zone as a parking space or imply access to restricted airside areas. See [Aviation, Aerodromes and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## Intermodal parking and access hubs

Treat parking as one part of a wider interchange. Link airport and port parking, park-and-ride, railway and bus station car parks, bicycle parking, micromobility docks, taxi/TVDE pickup, rental-car areas, accessible drop-off and charging facilities to the correct public entrance and onward pedestrian route. Distinguish parking from stopping, pickup, loading and restricted access. Compare total access cost and walking or transfer time where reliable data exists. Live availability and reservations require authorised provider data.

## Parking at public destinations and territorial context

Parking records should link to the public destination they serve, including hospitals, health centres, schools, universities, civic buildings, cultural venues, parks, beaches, tourist attractions, workplaces, industrial areas, event venues, airports, ports and interchanges. Distinguish public parking from staff, patient, visitor, resident, delivery, accessible, fleet and restricted parking where authoritative information permits. Connect each facility to the correct public entrance and onward pedestrian or accessible route. Do not infer eligibility or parking rights from proximity to a destination. Wider destination categories and source rules are defined in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.
