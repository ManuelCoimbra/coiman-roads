# Platform Architecture and API Contracts Specification

**Status: Approved architecture baseline.** The languages, primary frameworks and geospatial foundation below are the selected planning baseline. Individual production components still require implementation approval, technical validation and architecture decision records.

## 1. Purpose

Define the architectural decisions and contracts needed to connect CMR clients, shared capabilities, data services and approved external providers without duplicating domain logic.

## 2. Architecture principles

Preserve one canonical data foundation and stable entity identifiers. Keep domain boundaries explicit. Separate presentation, application logic, routing, data ingestion, search, identity, notifications and operational monitoring. Avoid distributed services unless scale, ownership or deployment needs justify them.

Start with a modular monolith and clearly separated modules. Introduce independently deployed services only when measured scale, fault isolation, team ownership or deployment requirements justify them. Record alternatives, evidence, migration cost and operational burden in architecture decision records.

## 3. Client responsibilities

Define which work occurs on phone, tablet, desktop, web and vehicle interfaces. Local capabilities may include cached maps, local search, preferences and offline routing when supported. Server capabilities may include shared search, authorised data processing, cross-device sync and approved live feeds. Avoid requiring network access for basic screens where local data is sufficient.

## 4. Service boundaries

Specify contracts for entity and place lookup, map features, route calculation, timetable and disruption queries, source provenance, user profiles, notifications, offline package manifests and editorial workflows. Reuse canonical models; do not create duplicate identifiers or incompatible representations.

## 5. API design

Use documented, versioned interfaces with explicit schemas, authentication, authorisation, pagination, filtering, sorting, error models, idempotency where needed, rate limits and deprecation policies. Publish examples and machine-readable contracts. OpenAPI may describe HTTP APIs; OGC API standards should be evaluated for geospatial feature and routing interfaces.

References:
- https://spec.openapis.org/oas/latest.html
- https://www.ogc.org/standards/ogcapi-features/
- https://ogcapi.ogc.org/routes/overview.html

## 6. Data exchange and interoperability

Evaluate GTFS Schedule and Realtime for public transport, GeoJSON and suitable OGC standards for geospatial exchange, and established identifiers and metadata formats where appropriate. Standards must be adopted selectively and profiled for CMR needs. Document extensions and deviations.

## 7. Versioning and compatibility

Version APIs, schemas, event payloads and offline packages. Define compatibility windows, migration steps, deprecation notices and rollback. A breaking change must not silently invalidate saved journeys or downloaded data.

## 8. Reliability and security

Define timeouts, retries, circuit breakers, caching, request limits, authentication scopes, secret handling, audit requirements and failure isolation. Retries must not duplicate bookings, payments or user submissions. Sensitive operations require idempotency and explicit confirmation.

## 9. Architecture decision records

Every significant technical choice must record context, requirements, options, evaluation criteria, decision, consequences, status, date and owner approval. Keep rejected alternatives for future reassessment.

## 10. Developer ecosystem

The Open Ecosystem may expose approved APIs, SDKs, map embeds and exports. Each interface requires documentation, licence, quotas, security review, version support and operational ownership. Public documentation does not imply unrestricted data access.

## 11. Dependencies

Depends on Data Foundation, Data Standards, Search, Routing, Data Ingestion, Security, Offline and Operations. The baseline stack is selected; component-level implementation decisions, deployment choices and production integrations remain subject to separate validation and approval.

## 12. Selected language and framework baseline

The project selects the following baseline for planning and future implementation. This is a coherent stack, not a requirement to introduce every language in the first development milestone.

| Area | Language | Primary framework or technology | Responsibility |
| --- | --- | --- | --- |
| Web application | TypeScript | React, Vite | CMR web experience and shared web components |
| Desktop application | TypeScript, Rust | Tauri 2 with the React frontend | Windows, Linux and macOS application shell |
| Android application | Kotlin | Jetpack Compose | Native Android experience and Android platform integration |
| Android vehicle interfaces | Kotlin | Android for Cars App Library and Android Automotive OS APIs, as applicable | Android Auto and Android Automotive OS |
| iOS application | Swift | SwiftUI | Native iPhone and iPad experience |
| Apple vehicle interface | Swift | CarPlay framework | CarPlay integration |
| Main backend | TypeScript | Node.js, NestJS | Versioned APIs and modular application services |
| Geospatial and data pipelines | Python | GeoPandas, Shapely and GDAL/OGR where appropriate | Imports, transformations, validation, analysis and data-quality workflows |
| Performance-critical components | Rust | Rust standard library and narrowly selected crates | Components whose measured workloads justify native performance |
| Data queries and persistence | SQL | PostgreSQL with PostGIS | Canonical relational and geospatial data |

### 12.1 Language boundaries

- TypeScript is the main language for web interfaces and the initial backend.
- Kotlin and Swift provide native mobile interfaces and platform-specific integrations. Do not force a shared cross-platform UI framework onto Android and iOS.
- Python is primarily for controlled data processing and geospatial workflows. Do not create a second public API service in Python without a documented need.
- Rust is selective. Use it for measured bottlenecks such as geometry processing, routing, graph operations or offline indexing. Do not rewrite ordinary application code in Rust.
- SQL defines queries, constraints, indexes, migrations and analytical operations for PostgreSQL/PostGIS.
- Share domain contracts and identifiers through documented APIs and schemas rather than duplicating business rules across clients.

### 12.2 Client and application frameworks

- React with TypeScript is the web UI baseline. Vite is the initial frontend build tool.
- Tauri 2 packages the React application for desktop. Desktop-specific capabilities must use narrow, permission-controlled commands.
- Android uses Kotlin and Jetpack Compose. Android Auto and Android Automotive OS use their respective supported native APIs and design constraints.
- iOS uses Swift and SwiftUI. CarPlay uses the supported CarPlay framework and entitlement process.
- Mobile applications remain native. React Native, Flutter and Kotlin Multiplatform are not selected as the primary application architecture.
- The backend begins as a modular NestJS application on Node.js. Do not split it into microservices without measured justification.

### 12.3 Mapping and geospatial frameworks

CMR Maps is an independent mapping product. It will use MapLibre as its rendering foundation:

- MapLibre GL JS for web and the React-based desktop application.
- MapLibre Native for Android and iOS, subject to platform-specific capability and performance validation.
- PostgreSQL/PostGIS as the canonical spatial database.
- Python geospatial libraries for ingestion, conversion, validation and reproducible processing.
- A CMR-owned tile-generation, styling, layer, feature, editing and publication pipeline.

MapLibre is the rendering foundation, not the complete CMR mapping system. CMR must own its canonical geographic data model, road and pedestrian topology, source provenance, validation, tile lifecycle, styles, feature interactions and offline package rules. Do not build a low-level map renderer from scratch unless a measured requirement cannot be met by the selected renderer.

Do not port the FR Canvas renderer or make CMR Maps depend on FR completion. Reuse selected FR geographic source data, administrative boundaries, identifiers or processing techniques only after checking original source provenance, licence compatibility, precision, simplification and suitability for each CMR use.

### 12.4 Routing and performance components

The routing engine is not selected by this stack decision. Evaluate established engines and a possible CMR-specific Rust implementation against the same representative datasets and acceptance tests. Candidate engines may include Valhalla, GraphHopper and OSRM. Compare topology support, multimodal boundaries, turn restrictions, profile customisation, live updates, offline operation, licensing, maintenance and performance.

Do not choose Rust merely because routing is performance-sensitive. Benchmark the actual workloads first. Keep routing behind stable CMR interfaces so the engine can be replaced without changing client contracts or canonical data.

### 12.5 API, testing and interoperability

- Use OpenAPI for documented HTTP API contracts.
- Use Vitest for TypeScript unit and component tests and Playwright for browser end-to-end tests.
- Use the standard Kotlin testing ecosystem, including JUnit where appropriate.
- Use XCTest for Swift application tests.
- Use pytest for Python data-pipeline tests.
- Use Cargo test for Rust components.
- Keep shared test fixtures for geometry, topology, route results, temporal records, provenance and cross-platform contract compatibility.

Specific versions, deployment providers, tile-generation services, routing engines, migration tools, search engines and hosting arrangements remain subject to separate evaluation and decision records.

## 13. Architecture decision status

The selected baseline resolves the initial language and framework direction. It does not authorise production implementation, external integrations, paid services, data collection or release.

Before implementation of each major component, record its alternatives, compatibility requirements, licensing, security and privacy implications, performance evidence, operational cost, maintenance ownership and migration path. Benchmark MapLibre platform behaviour, tile generation, geospatial queries, routing and offline packages with representative Portugal data before committing to detailed implementation choices.

## 14. Dependencies

Depends on Data Foundation, Data Standards, Search, Routing, Data Ingestion, Security, Offline and Operations. The technology baseline is maintained here. Domain specifications may define requirements but must not silently select conflicting frameworks.

## Health integration architecture boundary

Health integrations use isolated adapters behind versioned contracts. Candidate interfaces include manufacturer-authorised APIs/SDKs, HealthKit, Health Connect, FHIR-compatible services and documented local interfaces. Notification access is conditional on platform policy and user permission. Undocumented or reverse-engineered endpoints may be evaluated only in isolated research and must not become production dependencies by default.

Health data contracts must preserve source identity, original units, measurement time, reception time, data type, measurement method, freshness, source status and permission scope. Health data must not be mixed into public geographic records. Use synthetic data for early vehicle-interface and audio-priority testing.

No medical-device integration, clinical interpretation, background collection or regulated medical function is authorised by the technology baseline. See `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`.
