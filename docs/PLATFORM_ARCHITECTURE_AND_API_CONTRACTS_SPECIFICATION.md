# Platform Architecture and API Contracts Specification

**Status: Approved architecture baseline.** Individual production components still require implementation approval, technical validation and architecture decision records.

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

Depends on Data Foundation, Data Standards, Search, Routing, Data Ingestion, Security, Offline and Operations. Component-level implementation decisions, deployment choices and production integrations remain subject to separate validation and approval.

## 12. Technology baseline

The canonical language, framework and geospatial technology decisions are maintained in [Technology Stack and Frameworks](TECHNOLOGY_STACK_AND_FRAMEWORKS.md). This document defines service boundaries and contracts; it must not reproduce or independently revise the selected stack. Any proposed change requires an architecture decision record and project-owner approval.

## 13. Architecture decision status

The selected baseline resolves the initial architecture direction. It does not authorise production implementation, external integrations, paid services, data collection or release.

Before implementation of each major component, record alternatives, compatibility requirements, licensing, security and privacy implications, performance evidence, operational cost, maintenance ownership and migration path. Benchmark map rendering, tile generation, geospatial queries, routing and offline packages with representative Portugal data before committing to detailed implementation choices.

## 14. Health integration boundary

Health integrations follow the isolated, permission-controlled architecture and data safeguards in [Health and Medical Device Integration](HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md). Keep health records outside public geographic entities and APIs. Use synthetic data for early feasibility work. This reference does not authorise device integration, clinical interpretation, background collection or production storage.
