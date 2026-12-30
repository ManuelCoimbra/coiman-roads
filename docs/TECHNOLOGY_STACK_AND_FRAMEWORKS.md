# Technology Stack and Frameworks

**Status: Recommended technical baseline approved for planning.** This records the selected direction for architecture evaluation and future implementation planning. It does not authorise production implementation, external integrations, paid services or release.

## 1. Decision summary

CMR will use native mobile clients, a shared web application, a desktop shell and shared backend services.

| Area | Language | Recommended framework or technology |
|---|---|---|
| Web | TypeScript | React, Vite |
| Desktop | TypeScript and limited Rust | Tauri 2 with the shared React frontend |
| Backend APIs | TypeScript | Node.js, NestJS |
| Android | Kotlin | Android SDK, Jetpack Compose |
| Android Auto and Automotive OS | Kotlin | Native Android platform APIs |
| iOS | Swift | SwiftUI and Apple platform SDKs |
| CarPlay | Swift | CarPlay framework |
| Web and desktop maps | TypeScript | MapLibre GL JS |
| Native maps | Kotlin and Swift integration | MapLibre Native for Android and iOS |
| Geospatial data processing | Python | GeoPandas, Shapely, GDAL/OGR, Rasterio and Pyogrio where appropriate |
| Performance-critical components | Rust | Rust stable toolchain and narrowly scoped native libraries |
| Canonical data | SQL | PostgreSQL with PostGIS |

SQL is a core data language. Rust is selective, not mandatory for every subsystem. Do not introduce additional general-purpose languages without a documented need.

## 2. TypeScript, web and backend

Use TypeScript as the primary language for the web application and initial backend.

### Web application
- React for the component and application model.
- Vite for development and production builds.
- MapLibre GL JS for interactive web map rendering.
- Shared TypeScript packages for API clients, validation schemas, domain contracts and design-system primitives.
- Keep browser-specific code out of shared domain packages.

### Backend
- Node.js as the runtime.
- NestJS as the initial backend framework.
- Start with a modular monolith organised by domain boundaries.
- Separate API modules, editorial workflows, identity, search, notifications, data access and integrations inside the codebase.
- Extract independently deployed services only when measured scale, reliability, security or ownership requirements justify the operational cost.
- Use OpenAPI for versioned HTTP contracts.

Do not create microservices merely because CMR has four product areas. Product boundaries do not automatically require separate deployments.

## 3. Desktop

Use Tauri 2 with the shared React and TypeScript application.

- Reuse the web application and shared domain packages.
- Use Rust for the Tauri native shell and only for justified native functionality.
- Keep desktop file access, updates, permissions and operating-system integration behind explicit interfaces.
- Do not make the desktop application the owner of business rules or canonical data.
- Test Windows, Linux and macOS packaging separately.

Tauri is the recommended desktop shell. Verify its plugins, update model, security boundaries and platform limitations during the desktop proof of concept.

## 4. Android

Use Kotlin and native Android development.

- Jetpack Compose for new application interfaces.
- Android SDK APIs for platform integration, background work, storage, permissions and device capabilities.
- Native Android integration for Android Auto and Android Automotive OS, following their separate platform requirements.
- MapLibre Native for map rendering, subject to a tested integration.
- Keep API contracts and domain behaviour consistent with web and iOS.

Do not use a web wrapper as a substitute for native vehicle interfaces or Android platform capabilities.

## 5. iOS

Use Swift and native Apple development.

- SwiftUI for application interfaces.
- Apple platform SDKs for permissions, storage, background behaviour and system integration.
- CarPlay framework for supported vehicle experiences, subject to Apple's entitlement and review requirements.
- MapLibre Native for map rendering, subject to a tested integration.
- Keep API contracts and domain behaviour consistent with Android and web.

Use Apple's supported build and distribution mechanisms. APK files are Android-only.

## 6. Geospatial data and processing

Use PostgreSQL with PostGIS as the recommended canonical spatial database.

PostGIS provides spatial types, indexes and queries while retaining PostgreSQL's relational and transactional capabilities. It is suitable for administrative boundaries, roads, transport facilities, buildings, addresses, land use, infrastructure assets, spatial relationships and temporal records.

Use SQL for explicit, reviewable data operations. Select query libraries and migration tooling after a schema and performance proof of concept. Do not make an ORM's limitations the canonical data model.

Use Python for ingestion, conversion, validation, conflation research, data-quality analysis and batch geospatial processing. Select libraries by task:
- GeoPandas for tabular vector workflows.
- Shapely for geometry operations.
- GDAL/OGR for geospatial format conversion and processing.
- Rasterio for raster data.
- Pyogrio where it improves vector I/O performance.

Python processing must preserve source identifiers, licences, coordinate reference systems, transformations, temporal coverage and provenance. Batch pipelines must be reproducible and testable.

## 7. Map rendering and vector tiles

Use the MapLibre renderer family:
- MapLibre GL JS for web and the React-based desktop frontend.
- MapLibre Native for Android and iOS.
- Keep styles, source definitions, layer semantics, feature identifiers and interaction contracts consistent where the SDKs permit.
- Keep rendering separate from canonical geographic storage and routing topology.
- Use vector tiles for efficient map delivery where appropriate.
- Retain authoritative source geometry and attributes independently of display generalisation.

The vector-tile generation and serving stack is not selected. Evaluate options such as Martin and Tegola, plus generation and packaging options, against incremental updates, offline delivery, PostGIS integration, performance, licence and operational cost.

## 8. Routing engine

Do not select a routing engine solely from the map-rendering choice.

Evaluate established engines such as Valhalla, GraphHopper and OSRM against:
- Directed and mode-specific networks.
- Turn restrictions and complex junction topology.
- Vehicle dimensions, weights, tolls and legal access.
- Pedestrian, cycling and accessibility routing.
- Time-dependent restrictions and closures.
- Public transport and multimodal transfers.
- Offline operation and regional extracts.
- Map matching, route recalculation and performance.
- Licence compatibility and maintainability.

A custom routing component is justified only where measured requirements cannot be met through an established engine or a controlled extension. Keep the selected engine replaceable behind CMR routing contracts.

## 9. Rust usage policy

Use Rust only where profiling or platform constraints establish a clear benefit.

Potential candidates include computationally intensive geometry operations, route-graph processing, map matching, offline indexing and shared native components. Benchmark these against TypeScript, Kotlin, Swift and existing libraries before introducing Rust into a subsystem.

Do not rewrite working application or data code in Rust for theoretical performance. Keep native interfaces narrow, documented and testable.

## 10. Shared architecture boundaries

- PostgreSQL/PostGIS owns canonical persistent data.
- TypeScript domain contracts define API-facing shared models.
- NestJS exposes versioned services and coordinates domain workflows.
- Python owns reproducible batch and geospatial data-processing pipelines.
- MapLibre clients render approved geographic data; they do not own source truth.
- Routing engines consume validated network data through stable interfaces.
- Kotlin and Swift own native mobile and vehicle-platform integration.
- Tauri provides the desktop shell, not a second backend.
- Rust components remain replaceable and limited to justified workloads.

Do not duplicate authoritative business rules across clients. Put shared policies behind versioned domain contracts, while retaining offline-capable behaviour on devices where required.

## 11. Development order

Do not introduce all languages and frameworks at once.

1. Establish TypeScript, React, Node.js/NestJS, PostgreSQL/PostGIS and SQL for the first shared foundation and Wiki vertical slice.
2. Establish Python tooling when the first approved ingestion and geospatial-processing pipeline is ready.
3. Build the web map proof of concept with MapLibre GL JS after map implementation is separately authorised.
4. Build the Tauri desktop shell when desktop packaging becomes an approved milestone.
5. Develop Android in Kotlin and iOS in Swift when their product milestones are approved.
6. Evaluate native MapLibre integrations, offline packages and vehicle interfaces on target platforms.
7. Introduce Rust only after benchmarks identify a specific bottleneck or native-integration requirement.
8. Select the routing engine and vector-tile infrastructure through documented proofs of concept before production adoption.

## 12. Proof-of-concept and acceptance requirements

Before locking production dependencies, build bounded, reproducible evaluations for:
- Large vector map rendering and interaction on representative devices.
- PostGIS spatial queries, indexing, temporal records and concurrent access.
- Vector-tile generation, incremental updates and offline packaging.
- Road-network import, topology validation and complex junction handling.
- Routing quality for representative road, walking and cycling journeys.
- Offline search and routing on low-end devices.
- Android and iOS native map integration.
- Tauri packaging, operating-system integration and update behaviour.
- Data-ingestion throughput, repeatability and error recovery.
- API latency, schema evolution, observability and deployment operations.

Record hardware, datasets, licences, test methods, results and limitations. Synthetic benchmarks do not prove real-world geographic quality.

## 13. Alternatives and exclusions

The earlier comparison considered ten language combinations. This baseline selects TypeScript, Kotlin, Swift, Python and SQL as the principal languages, with Rust reserved for justified components.

Do not add these as core languages without a documented requirement:
- Dart and Flutter, because CMR requires direct native Android, iOS and vehicle-platform integration.
- React Native, because CMR's map, offline and vehicle requirements justify native Kotlin and Swift clients.
- Go, C#, Java and C++ as additional first-party application or backend languages, because they would expand the maintenance surface without a demonstrated requirement.
- A full Kotlin Multiplatform client architecture, because native UI and platform integration remain important and Compose Multiplatform web maturity is not a necessary dependency.

Third-party libraries may internally use other languages. This does not require CMR to adopt those languages for first-party development.

## 14. Approval and change control

This is the recommended CMR technology baseline for planning. Implementation still requires the relevant project-owner approval and milestone scope.

Before production adoption, review dependency health, security, licence, platform support, long-term maintenance, hosting and operational cost. Significant changes require an architecture decision record with evidence, migration impact and explicit owner approval.

References:
- TypeScript: https://www.typescriptlang.org/
- React: https://react.dev/
- Vite: https://vite.dev/
- Node.js: https://nodejs.org/
- NestJS: https://nestjs.com/
- Tauri: https://tauri.app/
- Kotlin: https://kotlinlang.org/
- Android Jetpack Compose: https://developer.android.com/compose
- Swift and SwiftUI: https://developer.apple.com/swift/
- MapLibre: https://maplibre.org/
- Rust: https://www.rust-lang.org/
- Python: https://www.python.org/
- GeoPandas: https://geopandas.org/
- Shapely: https://shapely.readthedocs.io/
- GDAL: https://gdal.org/
- Rasterio: https://rasterio.readthedocs.io/
- PostgreSQL: https://www.postgresql.org/
- PostGIS: https://postgis.net/
- OpenAPI: https://spec.openapis.org/oas/latest.html
- OGC API standards: https://www.ogc.org/standards/
