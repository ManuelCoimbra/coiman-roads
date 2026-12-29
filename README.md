# Coiman Roads (CMR)

**Project status: Concept stage. No production service is currently available.**

Coiman Roads is a proposed multimodal infrastructure, mobility and territorial information project within the Coiman ecosystem. Roads remain a core focus, alongside rail, public transport, aviation, maritime and ferry connections, walking, cycling, micromobility, freight, parking and accessibility. CMR also documents the wider context around places and mobility, including public services, land use, buildings, utilities at safe public levels, environment, hazards, economic activity, tourism, housing, public spaces and planning. Its long-term vision is to connect an infrastructure encyclopaedia, detailed geographical data, multimodal journey planning and historical exploration through one shared, traceable foundation.

This public repository documents the concept and evolving plans. It is not a finished product, live map or navigation service. No release dates are promised.

## Product areas
- **CMR Wiki** — an encyclopaedia of transport infrastructure, places, operators and mobility services.
- **CMR Maps** — detailed geographical representation of road, rail, public transport, aviation, maritime, pedestrian, cycling and related infrastructure.
- **CMR Navigation** — multimodal journey planning and ground navigation based on sufficiently verified network, service and operational data.
- **CMR What If?** — a separate area for proposed, cancelled, delayed, modified or otherwise unbuilt infrastructure.
- **CMR Those Old Times** — historical transport encyclopaedia and time-aware map for exploring how roads, railways, ports, airports, ferry routes and public transport changed across centuries.

## CMR Those Old Times
Explore the history of transport and infrastructure from prehistoric routes and Roman Hispania through Al-Andalus, the Portuguese Kingdom and overseas territories, the Republic, the dictatorship, the Carnation Revolution, Expo 98 and the present. Coverage includes roads, railways, ports, airports, airfields, ferry links, public transport and the places they connected. Historical coverage will use dated articles, mapped network states, a draggable timeline, manual date selection and curated historical events.

## Places, services and territorial context
CMR Wiki will document Portugal's regions, municipalities, parishes, cities, towns, villages and settlements, including mapped boundaries, population, area, history and notable infrastructure. It will cover road, rail, public transport, aviation, maritime and ferry facilities, operators, networks, routes, stations, stops and interchanges. It will also connect places to public-facing healthcare, education, civic services, utilities, environmental information, hazards, land use, employment, industry, agriculture, tourism, culture and public spaces where reliable and reusable data exists. Closed, abandoned and superseded infrastructure will remain documented as historical records.

Public transport data must distinguish published timetables, live predictions, observed operations and service alerts. Official operator sources take priority, with visible source and update times. Stale or missing live data must never be presented as an on-time service.

## Live disruption intelligence
CMR Navigation is planned to monitor current and planned disruptions across roads, rail, public transport, passenger aviation, ferries and connected ground access using authorised official sources, operator feeds, permitted news sources and voluntary user reports. AI may correlate evidence, identify affected routes and explain alternatives, while keeping confirmed information separate from unverified reports and estimates. Every alert must show its source, confidence and last update.

Users may optionally save recurring journeys and receive relevant disruption warnings the day before travel. This feature must be disabled by default and require explicit consent. Automatic journey detection requires separate consent, privacy review and user controls to inspect, pause and delete journey profiles. Continuous location tracking is not enabled by default.

## Journey costs, vehicles and alerts
CMR Navigation is planned to compare the full cost of journeys, including tolls, fuel, electric charging, public transport fares, flight and ferry fares, baggage and booking fees, parking and taxi/TVDE costs. Optional vehicle profiles will support model- and engine-specific consumption estimates. Users may compare car, public transport, passenger flights, ferries, walking, running, cycling and other modes.

A configurable alert system will cover speed limits, average-speed enforcement, road hazards, closures, public transport disruptions and user reports. Optional learned driving profiles require explicit consent and privacy review. Speed guidance must promote compliance with the legal limit and never advise evading enforcement.

## Initial geographical scope
The first planned release focuses exclusively on Portugal: mainland Portugal, all nine islands of the Azores, and Madeira including Porto Santo. Spain is the next planned country after the first Portugal update. Other international expansion will follow separate country research and approval.

## Core principles
- All concepts currently documented are approved at concept and requirements level. This does not authorise implementation, production integrations, paid services, background data collection or public releases.
- Factual datasets must have traceable sources and licence information.
- Never invent missing infrastructure, service, geometry, access, timetable or operational details.
- Hypothetical infrastructure must be separate from operational infrastructure.
- **CMR What If? data must never be used for active navigation.**
- Public accessibility does not automatically grant reuse rights. Check each source's licence and terms.

## Languages
Public documentation should support English and European Portuguese (PT-PT). Technical specifications and AI coding-assistant instructions should be written in English.

## Technical direction

The selected development baseline uses TypeScript with React for web, Node.js with NestJS for the backend, Tauri 2 for desktop, Kotlin with Jetpack Compose for Android, Swift with SwiftUI for iOS, Python for geospatial data pipelines, SQL with PostgreSQL/PostGIS for canonical data, and Rust for measured performance-critical components.

CMR Maps will be developed independently using MapLibre GL JS on web and desktop and MapLibre Native on mobile, subject to platform validation. CMR will own its geographic data model, road topology, data pipelines, tile publication, styles and validation. The Flags Revamp map renderer will not be ported and its completion is not a CMR dependency. Selected FR source datasets may be reused after provenance, licence, accuracy and suitability checks.

The detailed stack, responsibilities, alternatives and implementation gates are defined in the [Platform Architecture and API Contracts specification](docs/PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md).

## Documentation

See the [complete documentation index](docs/README.md) for all specifications and canonical ownership.
### Project foundation
- [Project concept](docs/PROJECT_CONCEPT.md)
- [Product requirements](docs/PRODUCT_REQUIREMENTS.md)
- [Provisional roadmap](docs/ROADMAP.md)
- [Portugal coverage plan](docs/PORTUGAL_COVERAGE_PLAN.md)
- [Portugal aviation coverage and facility inventory](docs/AVIATION_COVERAGE_PLAN.md)

### Product specifications
- [CMR Maps](docs/MAP_SPECIFICATION.md)
- [Road signage](docs/ROAD_SIGNAGE_SPECIFICATION.md)
- [Parking](docs/PARKING_SPECIFICATION.md)
- [CMR What If?](docs/WHAT_IF_SPECIFICATION.md)
- [CMR Those Old Times](docs/THOSE_OLD_TIMES_SPECIFICATION.md)
- [Places, settlements and public transport](docs/PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md)
- [Live disruption intelligence](docs/LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md)
- [Journey costs, vehicles and alerts](docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md)
- [Additional mobility services](docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md)
- [Flags Revamp integration](docs/FLAGS_INTEGRATION.md)

### Application foundations and quality
- [Routing and Journey Engine](docs/ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md)
- [Search, Geocoding and Discovery](docs/SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md)
- [Application UX and Design System](docs/APPLICATION_UX_AND_DESIGN_SYSTEM_SPECIFICATION.md)
- [Data Ingestion and Lifecycle](docs/DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md)
- [Offline and Resilience](docs/OFFLINE_AND_RESILIENCE_SPECIFICATION.md)
- [Accessibility and Inclusive Design](docs/ACCESSIBILITY_AND_INCLUSIVE_DESIGN_SPECIFICATION.md)
- [Security, Privacy and Account Governance](docs/SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md)
- [Testing, Acceptance and Quality Assurance](docs/TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md)
- [Operations and Service Reliability](docs/OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md)
- [Platform Architecture and API Contracts](docs/PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md)
- [Wiki Editorial and Content Governance](docs/WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md)
- [Accounts, Synchronisation and Personalisation](docs/ACCOUNTS_SYNC_AND_PERSONALISATION_SPECIFICATION.md)
- [Notifications and User Preferences](docs/NOTIFICATIONS_AND_USER_PREFERENCES_SPECIFICATION.md)
- [Internationalisation and Localisation](docs/INTERNATIONALISATION_AND_LOCALISATION_SPECIFICATION.md)
- [Performance and Resource Management](docs/PERFORMANCE_AND_RESOURCE_MANAGEMENT_SPECIFICATION.md)
- [User Feedback and Support](docs/USER_FEEDBACK_AND_SUPPORT_SPECIFICATION.md)
- [MVP and Release Acceptance Criteria](docs/MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md)
- [Documentation Index and Dependency Register](docs/DOCUMENTATION_INDEX_AND_DEPENDENCY_REGISTER.md)
- [Portugal Coverage Metrics](docs/PORTUGAL_COVERAGE_METRICS_SPECIFICATION.md)
- [Operational Cost and Sustainability](docs/OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md)

### Research and contribution
- [Research and data sources](docs/RESEARCH_AND_DATA_SOURCES.md)
- [Data standards](docs/DATA_STANDARDS.md)
- [Supervised development workflow](docs/SUPERVISED_DEVELOPMENT_WORKFLOW.md)
- [Contributing](CONTRIBUTING.md)
- [Claude Code instructions](CLAUDE.md)
- [Portuguese README](README.pt-PT.md)

## Licensing
No software or data licence has been selected yet. Until a licence is explicitly added, do not assume repository contents are licensed for reuse. Third-party datasets retain their own licences and conditions.


## Navigation experience and traffic signal intelligence
CMR Navigation is planned for phones, tablets and supported vehicle displays. It will distinguish ordinary traffic lights from verified speed-triggered red-light systems, red-light enforcement cameras, conventional speed cameras and average-speed sections. Signal thresholds and timing must come from reliable sources. Estimates must show uncertainty, and guidance must promote safe, legal driving.

Vehicle interfaces will be designed separately for Android Auto, Android Automotive OS and Apple CarPlay, subject to each platform's technical requirements and approval. Before public store release, Android test and preview APKs may be distributed through the official GitHub repository. Planned editions include a complete five-product application, individual product builds and selected combinations. Public stores will favour one modular CMR application to reduce repetitive-listing policy risks. iOS distribution will use iOS app packages, never APKs.

CMR Maps is intended to be embeddable within CMR Wiki, reusing the same CMR map component and geographic data rather than maintaining a separate map implementation.

## Aviation and airport journeys

CMR's planned scope includes airports, aerodromes, regional airfields, heliports, passenger flight connections, airport terminal information and ground access. Aviation records will connect to CMR Wiki, Maps, Navigation, What If? and Those Old Times. Passenger flight information requires authorised sources. CMR is not a pilot navigation or flight-safety service. See the [Aviation, Aerodromes and Air Mobility Intelligence specification](docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md).

## Territorial context

The cross-sector scope is defined in [Territorial Context and Essential Services](docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md). It connects mobility with land use, buildings, essential services, public utilities at safe levels of detail, environment, hazards, economy, tourism, housing, public events and planning. CMR remains focused on public-interest information and access, not private records or critical-infrastructure control.

## Journey wellbeing and health integration

CMR's planned scope includes journey wellbeing features such as configurable rest reminders, rest-stop suitability, passenger comfort, sensory preferences, low-stress routing and media continuity. A separate health integration capability may present authorised medical-device information and alerts through supported audio and notification channels.

The initial health use case is a source-independent Driver Health Audio Bridge, with diabetes and glucose monitoring as the first feasibility domain. CMR will not replace medical-device displays, diagnose conditions, recommend treatment or alter medical-device settings. All integrations depend on source authorisation, platform eligibility, privacy, security and regulatory review.

See [Journey Wellbeing Experience](docs/JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md) and [Health and Medical Device Integration](docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md).
