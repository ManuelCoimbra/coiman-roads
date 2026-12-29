# Documentation Index and Dependency Register

**Status: Active documentation governance proposal.** This index is intended to be maintained with every documentation change.

## 1. Purpose

Provide one navigation point for CMR's specifications and show which documents own each domain. This prevents duplicate requirements and makes dependencies visible.

## 2. Canonical ownership

| Domain | Canonical document |
|---|---|
| Product vision and product boundaries | PROJECT_CONCEPT.md |
| Product-wide requirements | PRODUCT_REQUIREMENTS.md |
| Delivery sequence | ROADMAP.md |
| Shared entities and data architecture | CMR_DATA_FOUNDATION_SPECIFICATION.md |
| Data formats and conventions | DATA_STANDARDS.md |
| Sources and research methodology | RESEARCH_AND_DATA_SOURCES.md |
| Portuguese dataset inventory | PORTUGAL_TERRITORIAL_DATA_INVENTORY.md |
| Country-level coverage | PORTUGAL_COVERAGE_PLAN.md |
| Map geometry, rendering and CMR Maps architecture | MAP_SPECIFICATION.md |
| Platform architecture, languages, frameworks and API contracts | PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md |
| Public places and transport services | PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md |
| Route calculation | ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md |
| Search and geocoding | SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md |
| User experience and components | APPLICATION_UX_AND_DESIGN_SYSTEM_SPECIFICATION.md |
| Data pipelines and lifecycle | DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md |
| Offline behaviour | OFFLINE_AND_RESILIENCE_SPECIFICATION.md |
| Accessibility | ACCESSIBILITY_AND_INCLUSIVE_DESIGN_SPECIFICATION.md |
| Security and privacy | SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md |
| Testing and acceptance evidence | TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md |
| Service operations | OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md |
| Wiki editorial workflow | WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md |
| CMR user accounts and sync | ACCOUNTS_SYNC_AND_PERSONALISATION_SPECIFICATION.md |
| Notifications and preferences | NOTIFICATIONS_AND_USER_PREFERENCES_SPECIFICATION.md |
| Languages and regional formats | INTERNATIONALISATION_AND_LOCALISATION_SPECIFICATION.md |
| Performance budgets | PERFORMANCE_AND_RESOURCE_MANAGEMENT_SPECIFICATION.md |
| User support and feedback | USER_FEEDBACK_AND_SUPPORT_SPECIFICATION.md |
| MVP and release gates | MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md |
| Coverage measurement | PORTUGAL_COVERAGE_METRICS_SPECIFICATION.md |
| Operational cost | OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md |
| Cross-domain advanced systems | ADVANCED_MOBILITY_SYSTEMS_SPECIFICATION.md |
| Specialist passenger and mobility services | ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md |

## 3. Dependency rules

Product specifications depend on canonical shared data and domain documents. A document may reference another document's requirements but must not redefine its canonical model. If two documents conflict, record the conflict and resolve it through an owner-reviewed change rather than silently choosing one.

## 4. Change control

Every new specification must state its status, purpose, boundaries, dependencies, sources and approval gates. Update this index when a document is added, renamed, merged or retired. Preserve redirects or replacement notes when moving documents.

## 5. Review metadata

Maintain a lightweight register of document owner, status, last substantive review, dependencies and next review trigger. Dates must reflect actual review, not automatic file modification.

## 6. Completeness checks

Periodically check internal links, duplicate headings, broken anchors, orphan documents, contradictory requirements, inconsistent terminology and duplicated ownership. Automated checks may identify candidates but cannot decide product scope.

## 7. Language policy

Technical specifications and architecture decision records remain in English. Public project summaries should be maintained in English and European Portuguese. The selected programming languages, frameworks and platform responsibilities are owned by PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md. Translation parity is a tracked quality requirement, not a reason to duplicate every technical specification.

## Journey wellbeing and health integration ownership

- `JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md` is the canonical owner for rest and fatigue preferences, passenger comfort, sensory experience, low-stress journeys, entertainment continuity, driver interaction quality and journey recovery.
- `HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md` is the canonical owner for health-device adapters, health observations, source provenance, diabetes and other chronic-condition integrations, medication organisation, mental wellbeing, care partners, health audio and medical/regulatory boundaries.
- Navigation owns route execution and driver-safe interaction. Entertainment owns media-provider and content rights. Notifications owns delivery preferences and event handling. Security owns health-data privacy and consent controls. Accounts owns profile and synchronisation boundaries. Accessibility owns inclusive interaction requirements.
- Do not duplicate health observation schemas or clinical boundaries in domain specifications. Link to the health specification.
- Concept approval does not authorise implementation, production integrations, background collection, clinical claims, paid services or release.
