# Product Requirements Index

**Status: Approved concept-stage requirements. This file is an index, not an implementation specification.**

## Product model

CMR has four product areas: Wiki, Maps, Navigation and What If?. Shared foundations support all four. Those Old Times is a dedicated historical experience within CMR, not a fifth product.

The ecosystem covers road, rail, public transport, aviation, maritime, walking, cycling, micromobility, freight, parking and connected places. Each mode retains its own geometry, operating rules, access conditions, source authority and quality requirements.

## Product boundaries

- **Wiki:** source-backed encyclopaedia of transport infrastructure, services, settlements, places, history and public-facing territorial context. It owns every article, also about the past. Canonical requirements: [Wiki editorial governance](WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md). Its articles also use the [shared subjects](#shared-subjects).
- **Maps:** independent geographic product built on the shared data foundation and reusable inside Wiki through shared embedded map components. Canonical requirements: [Map specification](MAP_SPECIFICATION.md), [Data Foundation](CMR_DATA_FOUNDATION_SPECIFICATION.md) and [Technology Stack](TECHNOLOGY_STACK_AND_FRAMEWORKS.md). Implementation requires separate approval.
- **Navigation:** multimodal journey planning and guidance based on validated networks, applicable legal rules and sufficiently fresh operational information. Canonical requirements: [Navigation index](products/navigation/README.md), [Routing](ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md), [Journey costs, vehicles and alerts](JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md), [Live disruption intelligence](LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md).
- **What If?:** clearly labelled analysis of proposed, cancelled, delayed, modified or hypothetical infrastructure. It owns the one record of an unbuilt project until the work is verified as open. It must remain separate from operational routing. Canonical requirements: [What If? specification](WHAT_IF_SPECIFICATION.md).
- **Those Old Times:** historical experience covering dated transport networks, places, events, signage and territorial change. It owns the dated map, timeline and events, and shows the Wiki's articles. Canonical requirements: [Those Old Times specification](THOSE_OLD_TIMES_SPECIFICATION.md).

## Shared foundations

Foundations are what the first release of any area needs. The Data Foundation and Data Standards are the working reference, but both are still proposals until the project owner decides on their approval.

| Foundation | Canonical specification |
|---|---|
| Geographic identity, entities and relationships | [CMR Data Foundation](CMR_DATA_FOUNDATION_SPECIFICATION.md) |
| Source provenance, evidence and data quality | [Data Standards](DATA_STANDARDS.md) |
| System structure and technology | [Platform Architecture](PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md), [Technology Stack](TECHNOLOGY_STACK_AND_FRAMEWORKS.md) |
| Search and discovery | [Search](SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md) |
| Interface and design system | [UX and Design System](APPLICATION_UX_AND_DESIGN_SYSTEM_SPECIFICATION.md) |
| Testing and acceptance | [Testing](TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md) |
| Performance and resources | [Performance](PERFORMANCE_AND_RESOURCE_MANAGEMENT_SPECIFICATION.md) |
| Operations and reliability | [Operations](OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md) |
| Source discovery and research methods | [Research and Data Sources](RESEARCH_AND_DATA_SOURCES.md) |
| Data ingestion and lifecycle | [Data Ingestion](DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md) |
| Accessibility and inclusive design | [Accessibility](ACCESSIBILITY_AND_INCLUSIVE_DESIGN_SPECIFICATION.md) |
| Accounts, sync and personalisation | [Accounts](ACCOUNTS_SYNC_AND_PERSONALISATION_SPECIFICATION.md) |
| Notifications and preferences | [Notifications](NOTIFICATIONS_AND_USER_PREFERENCES_SPECIFICATION.md) |
| Offline operation and resilience | [Offline and Resilience](OFFLINE_AND_RESILIENCE_SPECIFICATION.md) |
| Security and privacy | [Security and Privacy](SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md) |
| Languages, names and regional rules | [Internationalisation](INTERNATIONALISATION_AND_LOCALISATION_SPECIFICATION.md) |

## Shared subjects

Several areas use these subjects.

| Subject | Canonical specification |
|---|---|
| Places and public transport | [Places and Public Transport](PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md) |
| Cross-sector place, service, environment and territorial model | [Territorial Context and Essential Services](TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md) |

## Later capabilities

Later capabilities are everything else that crosses areas. Each one waits for its own approval.

| Capability | Canonical specification |
|---|---|
| Journey comfort and fatigue support | [Journey Wellbeing](JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md) |
| Authorised health observations and device boundaries | [Health Integration](HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md) |
| Events, culture and audio | [Entertainment and Audio](ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md) |

## Navigation capability catalogue

The [Navigation documentation index](products/navigation/README.md) routes to focused specifications for the core experience, distribution, Student Mode, advanced navigation, petrol stations and pump guidance, travel memory, voice guidance and map presentation. The [Routing and Journey Engine](ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md) owns route feasibility, Journey Intelligence and shared journey calculations. The [Journey Costs, Vehicles and Alerts specification](JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md) owns cost, vehicle and alert requirements. Load only the relevant part.

### Advanced and cross-product systems

- [Advanced Mobility Systems](ADVANCED_MOBILITY_SYSTEMS_SPECIFICATION.md) owns the Mobility Digital Twin, Network Change Intelligence, Climate and Network Resilience Atlas, Road Safety Observatory, Field Survey and Evidence Studio, Infrastructure Carbon and Circularity Ledger, and Federated Mobility Data Exchange.
- [Additional Mobility Services](ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md) owns passenger, specialist transport, access, credential, roadside and operational extensions.

These specifications extend existing products and capabilities. They do not create extra standalone CMR products or authorise implementation.

## Mobility and specialist domains

Detailed mobility capabilities are maintained in the [Additional Mobility Services index](ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md), with a [Mobility Domain index](domains/mobility/README.md) for focused capability files. This includes station wayfinding, credentials and permits, aviation, roadside assets, specialist transport, freight and advanced mobility systems. The [Portugal Aviation Coverage Plan](AVIATION_COVERAGE_PLAN.md) owns the country-specific aerodrome inventory, source and access checks.

Portugal-specific legal rules, operator capabilities, fares, tolls and source discoveries belong in the relevant files under the [Portugal data inventory](PORTUGAL_TERRITORIAL_DATA_INVENTORY.md) and docs/data/portugal/. Do not copy changing legal or provider details into this index.

## Delivery and geography

- Initial Portugal scope includes mainland Portugal, all nine Azores islands, Madeira and Porto Santo. The first complete regional target is Área Metropolitana de Lisboa, including all 18 municipalities and both banks of the Tagus. Verify administrative membership and parish counts against the current authoritative boundary dataset.
- CMR Wiki is the first product development priority. Wiki and Maps have independent development tracks on the shared data foundation.
- Navigation depends on validated road, pedestrian and public transport topology, operational data and safety review.
- Spain and other countries require separate source, language, legal and coverage assessments.

See [Project Concept](PROJECT_CONCEPT.md) for the product vision, [Roadmap](ROADMAP.md) for the planned order, [MVP and Release Acceptance Criteria](MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) for release gates and the [Detailed Milestone Register](DETAILED_MILESTONE_REGISTER.md) for task-level planning.

## Approval boundary

Concept approval records intended scope but does not, by itself, satisfy the implementation gates in the [Supervised Development Workflow](SUPERVISED_DEVELOPMENT_WORKFLOW.md). Runnable prototypes and application implementation may proceed under its conditional approval when all applicable gates are met. Data acquisition, provider contact, external integrations, paid services, public pilots and release retain separate approval requirements.
