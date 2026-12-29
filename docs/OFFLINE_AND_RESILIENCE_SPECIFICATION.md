# Offline and Resilience Specification

**Status: Approved concept-stage requirements.** Offline packaging, background updates and device storage behaviour require implementation review.

## 1. Purpose

Keep CMR useful when connectivity is absent, intermittent, expensive or restricted. Offline capability must communicate data age and limits instead of implying that cached information is current.

## 2. Offline packages

Allow users to select geographic packages and content categories. Candidate content includes base maps, verified road and path networks, place records, selected Wiki articles, search indexes, voice packs, saved journeys and public transport schedules where licensing permits.

Packages must declare geographic extent, modes, dataset versions, capture time, licence, size, expiry or recommended refresh interval and offline capabilities. Users must be able to inspect, update and remove packages.

## 3. Offline navigation

Support local route calculation only where the downloaded graph, restrictions and required profile data are sufficient. Indicate missing coverage, absent live traffic, unavailable real-time public transport, unknown closures and other limitations before and during a journey.

Do not claim a route is currently clear or a service is operating from cached data. Do not provide safety-critical turn guidance from incomplete or corrupt packages.

## 4. Search and Wiki

Support local search over downloaded records and cached articles. Show that results are offline and identify their data version. A missing result must not be presented as proof that a place or service does not exist.

## 5. Public transport

Downloaded timetables may support scheduled journey planning for their validity period. Live predictions, vehicle positions, cancellations and service alerts must be marked unavailable unless a current authorised connection exists. Show timetable validity and service-calendar exceptions.

## 6. Synchronisation

When connectivity returns, update packages through resumable, integrity-checked transfers. Handle interrupted downloads, partial updates, storage exhaustion and version conflicts. User-created notes and reports must have explicit draft, pending and synchronised states. Do not silently overwrite newer local changes.

## 7. Storage and device controls

Provide package size estimates, storage usage, Wi-Fi-only options, metered-network controls, update scheduling and deletion. Protect cached personal data using platform security capabilities. Avoid retaining location history merely to support offline operation.

## 8. Degraded states

Define behaviour for no network, slow network, DNS failure, provider outage, expired package, partial package, corrupted cache and unavailable location services. Keep last-known information visible with clear timestamps and disable actions that require live validation.

## 9. Testing

Test tunnels, rural roads, islands, border regions, low-end devices, low storage, interrupted downloads, clock changes, stale schedules and recovery after long offline periods. Validate package integrity and route topology before use.

## 10. Dependencies

Depends on Map, Routing, Search, Data Ingestion, Data Standards, Security, Performance and Operations. Package sizes, supported regions and offline feature parity must be measured before commitments are made.
