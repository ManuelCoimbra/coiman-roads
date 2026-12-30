# Claude Task Guides

Read only the matching task row. Open optional documents only when the work crosses that boundary. Do not load the full documentation index for a focused task.

For Claude model selection, effort, escalation and handovers, see [Claude Code model and effort workflow](../CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md). For reference-sensitive work and approval boundaries, follow the [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md).

| Task | Start with | Add when needed |
|---|---|---|
| Scope, product boundaries or release criteria | [Project Concept](../../PROJECT_CONCEPT.md) | [Product Requirements](../../PRODUCT_REQUIREMENTS.md), [MVP criteria](../../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) |
| Schedule or delivery task | [Roadmap](../../ROADMAP.md) | [Milestone index](../../DETAILED_MILESTONE_REGISTER.md), one period index, then only the required parent section in its group file. Find `## Parent ID` and read through the next parent heading. |
| AML or Portugal regional work | [Portugal Coverage Plan](../../PORTUGAL_COVERAGE_PLAN.md) | [AML laptop-first plan](../AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md), matching inventory, data foundation and ingestion |
| Storage, NAS or remote operations | [AML laptop-first plan](../AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) or [NAS plan](../HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md) | [Storage capacity](../../STORAGE_BUDGET_AND_CAPACITY_PLANNING_SPECIFICATION.md), operations, security/privacy and cost specifications |
| Architecture, APIs or technology | [Platform Architecture](../../PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md) or [Technology Stack](../../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) | Relevant domain and data contracts |
| UX, visual design or shared components | [Application UX and Design System](../../APPLICATION_UX_AND_DESIGN_SYSTEM_SPECIFICATION.md) | Accessibility, platform-specific requirements and the owning product specification |
| Search, geocoding or discovery | [Search, Geocoding and Discovery](../../SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md) | Data Foundation, Internationalisation, relevant entity/domain sources and privacy |
| Offline operation or resilience | [Offline and Resilience](../../OFFLINE_AND_RESILIENCE_SPECIFICATION.md) | Navigation or Maps requirements, storage, data freshness and Performance |
| Performance, memory, battery or resource budgets | [Performance and Resource Management](../../PERFORMANCE_AND_RESOURCE_MANAGEMENT_SPECIFICATION.md) | Platform Architecture, Offline and Resilience, Testing and the affected product |
| Operations, monitoring, incidents or service reliability | [Operations and Service Reliability](../../OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md) | Security/privacy, data lifecycle, backup and the relevant service owner |
| Hosting, operating costs or sustainability | [Operational Cost and Sustainability](../../OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md) | Operations, Storage Capacity and Technology Stack. Cost analysis does not authorise spending or provider selection. |
| Internationalisation, translation or regional formats | [Internationalisation and Localisation](../../INTERNATIONALISATION_AND_LOCALISATION_SPECIFICATION.md) | Wiki editorial rules, Search, Navigation voice and the relevant country inventory |
| User reports, feedback, moderation or support | [User Feedback and Support](../../USER_FEEDBACK_AND_SUPPORT_SPECIFICATION.md) | Security/privacy, Wiki governance, Notifications and the affected product |
| Data model, ingestion, quality or provenance | [Data Foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md) or [Data Standards](../../DATA_STANDARDS.md) | Ingestion lifecycle and relevant source/domain specification |
| Wiki content, research or place names | [Wiki Editorial Governance](../../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) or [Research and Data Sources](../../RESEARCH_AND_DATA_SOURCES.md) | Data standards, Internationalisation, territorial inventory |
| Historical or literary research | [Those Old Times](../../THOSE_OLD_TIMES_SPECIFICATION.md) | Research methods and Wiki editorial governance |
| Maps, signage or parking | [Map Specification](../../MAP_SPECIFICATION.md), [Road Signage](../../ROAD_SIGNAGE_SPECIFICATION.md) or [Parking](../../PARKING_SPECIFICATION.md) | Data Foundation, technology baseline and matching inventory |
| Navigation, routing or journey costs | [Navigation index](../../products/navigation/README.md) | [Routing and Journey Engine](../../ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md), [Journey Costs index](../../JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md), [Offline and Resilience](../../OFFLINE_AND_RESILIENCE_SPECIFICATION.md), Notifications |
| Public transport or passenger wayfinding | [Places and Public Transport](../../PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md) | [Public transport service data](../../PUBLIC_TRANSPORT_SERVICE_DATA_AND_DISRUPTION_SPECIFICATION.md), [Station and Passenger Wayfinding](../../STATION_AND_PASSENGER_WAYFINDING_SPECIFICATION.md), matching operator inventory |
| Portuguese toll legislation or source research | [Portugal legal/toll source register](../../data/portugal/legal-tolls-and-audio.md#23-portuguese-toll-exemptions-reductions-and-temporary-suspensions) | Use primary legal sources and effective dates. Add the costing, credentials or routing owner only when the task crosses into that domain. |
| Toll calculation, fare comparison or vehicle access costing | [Toll and Vehicle Access Costing](../../TOLL_AND_VEHICLE_ACCESS_COSTING_SPECIFICATION.md) | [Journey Cost Engine](../../JOURNEY_COST_ENGINE_SPECIFICATION.md), legal source register for the applicable rule, and Routing only for route application |
| Mobility accounts, credentials, permits or eligibility | [Mobility Accounts, Credentials, Permits and Vehicle Access](../../domains/mobility/mobility-04-37-mobility-accounts-credentials-permits-and-vehicle-ac.md#37-mobility-accounts-credentials-permits-and-vehicle-access) | Toll/vehicle costing and the relevant legal source. Do not treat a credential or payment method as proof of legal eligibility. |
| Applying tolls, access restrictions or vehicle rules to route feasibility | [Routing and Journey Engine](../../ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md) | Navigation, the canonical legal source and the relevant vehicle/permit specification |
| Aviation source research and Portuguese facility inventory | [Aviation Coverage Plan](../../AVIATION_COVERAGE_PLAN.md) | NAV Portugal, ANAC and operator sources, source rights and the matching Portugal inventory |
| Aviation capability requirements or facility classifications | [Mobility Domain, section 38](../../domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence) | Aviation Coverage Plan for Portuguese evidence; Data Foundation for entity and status modelling |
| Aviation passenger journeys or ground transfers | [Navigation experience](../../NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md) | Places and Public Transport, Aviation Coverage Plan, Journey Costs and Live Disruption |
| Aviation map layers or facility representation | [Map Specification](../../MAP_SPECIFICATION.md) | Mobility Domain section 38, Aviation Coverage Plan and Data Foundation. Do not infer access or operational permission from map inclusion. |
| Aviation fares or full journey cost | [Aviation Journey Costs](../../AVIATION_JOURNEY_COSTS_SPECIFICATION.md) | Journey Cost Engine, passenger journey requirements and verified operator/fare sources |
| Flags Revamp assets or CMR flag presentation | [Flags Revamp Integration](../../FLAGS_INTEGRATION.md) | Wiki Editorial Governance, Data Foundation and Map Specification only where relevant. Check asset provenance, version and reuse rights. CMR Maps does not depend on the FR renderer. |
| Wellbeing, health or medical devices | [Journey Wellbeing](../../JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md) or [Health Integration index](../../HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md) | Relevant focused health specification, Security/Privacy, Notifications, Accessibility and platform constraints |
| Entertainment, events or audio | [Entertainment and Audio](../../ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md) | Research inventory, platform rules and Navigation audio priority |
| What If?, security or accounts | Matching [What If?](../../WHAT_IF_SPECIFICATION.md), Security or Accounts specification | Data provenance; Health only when handling health data |
| Reference-sensitive research, visual/geographic validation or supervised examples | [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md) | Relevant domain specification, source rights, acceptance criteria and explicit scope approval |
| Testing or release readiness | [Testing and Quality Assurance](../../TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md) | Performance, Operations and MVP acceptance gates |

## Change rules

- Keep one canonical owner for each requirement. Link to it instead of copying detail.
- Treat an index as a navigation layer. The linked specification owns the detailed requirements for its domain.
- Keep compatibility files as short pointers to the current canonical owner. Do not maintain a second copy of the same requirements.
- When splitting a document, preserve its existing path as an index or explicit compatibility pointer where practical. Update inbound links and the canonical documentation index.
- Load only the relevant child specification from a split index. Do not load every child document by default.
- Preserve requirement meaning, approval status, legal conditions, provenance and safety constraints.
- Before implementation, verify that the exact task, dependencies and acceptance criteria satisfy the conditional approval gates in [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md). Concept or documentation approval alone is insufficient.
- Structural documentation changes do not change product scope or authorise implementation.
