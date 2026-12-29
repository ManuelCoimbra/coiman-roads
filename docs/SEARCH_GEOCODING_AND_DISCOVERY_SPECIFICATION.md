# Search, Geocoding and Discovery Specification

**Status: Approved concept-stage requirements.** No search service, external provider or data collection is authorised by this document.

## 1. Purpose

Provide one search and discovery capability across CMR Wiki, Maps, Navigation, What If? and Those Old Times. Search must use canonical CMR entities and preserve each product's temporal and operational boundaries.

## 2. Searchable entities

Support roads, road numbers, junctions, exits, addresses, buildings, entrances, settlements, administrative areas, neighbourhoods, landmarks, public services, stations, stops, platforms, routes, trips, airports, aerodromes, ports, ferry terminals, parking, charging, mobility hubs, walking and cycling infrastructure, historical records and proposed projects.

Search results must identify the entity type and relevant context. A station, a station entrance, a platform and a scheduled trip are distinct results.

## 3. Query understanding

Support exact names, partial names, road identifiers, postal addresses, coordinates, aliases, abbreviations, historical names, multilingual names, common misspellings and category queries. Preserve original names and language variants. Do not overwrite an official name with a popular alias.

Interpret intent such as "nearest open pharmacy", "airport departures", "accessible station entrance" or "fuel on my route" only when the required location, operational data and permissions are available. Ask for clarification when ambiguity materially affects the result.

## 4. Geocoding and reverse geocoding

Return candidate locations with address components, coordinates, entity identifiers, match quality, source, licence and positional accuracy. Reverse geocoding must distinguish a point inside a building from a public entrance or an accessible approach. Do not invent house numbers, entrances or postal details.

Use country-specific address models and support Portuguese address conventions, rural locations, islands, postal codes and locations without formal street addresses. Coordinate reference systems and transformations must follow Data Standards.

## 5. Ranking and disambiguation

Rank by query match, entity type, geographic context, verified status, recency where relevant and user-selected filters. Distance must not override relevance or access status. Do not rank sponsored or paid results above organic results without a clearly disclosed and separately approved policy.

When several entities match, show enough context to distinguish municipality, parish, operator, mode, address or historical period. Never silently choose a similarly named location when the consequence is a route or booking.

## 6. Nearby and map-area discovery

Support current map area, explicit map centre, route corridor and user location as separate search contexts. Request location permission only when required. Provide manual location entry and map selection alternatives. Nearby results must account for network distance and access paths when those are available; straight-line proximity must not imply a walkable connection.

## 7. Filters and result presentation

Provide category, mode, open status, accessibility, source confidence, temporal state and distance filters where meaningful. Distinguish current, scheduled, historical, proposed and hypothetical results. What If? and historical entities must never appear as current operational destinations without an explicit context label.

## 8. Privacy and personalisation

Search history and personalised ranking are optional. Keep sensitive queries out of analytics unless a lawful, documented purpose and minimised design exist. Provide controls to clear history and disable personalisation. Do not infer sensitive traits from searches.

## 9. Quality measures

Measure exact-match success, top-result relevance, zero-result rate, ambiguous-result resolution, geocoding positional error, language coverage and query latency. Evaluate rural, island, multilingual and low-connectivity cases, not only major cities.

## 10. Dependencies and approval

Depends on Data Foundation, Data Standards, Territorial Context, Map, Places and Public Transport, Wiki Editorial and Security specifications. Provider selection, geocoding quotas, caching and reuse rights require separate research and approval.
