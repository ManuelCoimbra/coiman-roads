# Fuel Station and Pump Data Specification

**Status: Concept-stage requirements.** This documentation preserves the approved concept scope. It does not authorise production integrations, background tracking, paid services or implementation.

This file owns station-level fuel information and verified pump-level geometry, product compatibility and availability requirements.

## 15. Petrol station and pump-level fuel data

Fuel-cost routing must use station-level prices and, where verified, individual pump data. A petrol station is a structured destination, not merely a point on the road network.

For each station, capture where verified: stable ID, operator and brand, address and location, entrance/exit geometry, opening hours, operational status, fuel products and grades, price per litre with its effective time, source, retrieval time and confidence, payment methods, self-service/full-service status, access restrictions, vehicle access limits and facilities such as toilets, shop, air/water, car wash, AdBlue, LPG and EV charging. Distinguish grades and formulations such as petrol 95/98 and standard or additivated diesel where sold. Record live queues and availability only when an authorised, sufficiently fresh source supports them.

Where reliable data exists, map individual pump islands and dispensers, stable IDs, products/grades per dispenser, nozzle positions, vehicle approach direction, usable sides, size constraints, internal one-way circulation, lanes, turning space, access/exit paths, restrictions and verified out-of-service status. Do not infer pump-specific product availability from a station's general product list. Do not infer individual pump layouts, products or nozzle assignments from aerial imagery alone. Mark incomplete internal layouts.

Use the confirmed vehicle profile to exclude incompatible fuel products. Recommend stations using compatibility, current verified price, estimated refuelling cost, route detour, expected arrival time, opening status, access and user preferences. Consider the correct side of divided roads and legal access. Show unit price, source and freshness. Do not present an old price or regional average as the current station price.

Calculate precise refuelling quantity or total only when remaining fuel/range and consumption data support it. Unknown fuel availability or pump occupancy must remain unknown. If pump-level geometry is verified, route from the station entrance to a compatible pump area and then to the exit using internal circulation. Do not claim a pump is free without a fresh authorised availability source. Keep pump-level guidance unavailable where geometry or product assignments are unverified.

Every station, product, price and pump record requires provenance, licence, geometry accuracy, effective date, retrieval time, verification date and status, operational validity, confidence and update history. Prefer official operator data, authorised or licensed feeds and datasets, and supervised field verification. Public visibility does not grant reuse rights. Do not scrape protected sources.
