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
