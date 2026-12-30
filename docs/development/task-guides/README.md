# Claude Task Guides

Read only the matching task row. Open optional documents only when the work crosses that boundary. Do not load the full documentation index for a focused task.

For Claude model selection, effort, escalation and handovers, see [Claude Code model and effort workflow](../CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md).

| Task | Start with | Add when needed |
|---|---|---|
| Scope, product boundaries or release criteria | [Project Concept](../../PROJECT_CONCEPT.md) | [Product Requirements](../../PRODUCT_REQUIREMENTS.md), [MVP criteria](../../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) |
| Schedule or delivery task | [Roadmap](../../ROADMAP.md) | [Milestone index](../../DETAILED_MILESTONE_REGISTER.md), one period index, then only the required parent section in its group file. Find `## Parent ID` and read through the next parent heading. |
| AML or Portugal regional work | [Portugal Coverage Plan](../../PORTUGAL_COVERAGE_PLAN.md) | [AML laptop-first plan](../AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md), matching inventory, data foundation and ingestion |
| Storage, NAS or remote operations | [AML laptop-first plan](../AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) or [NAS plan](../HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md) | Storage, operations, security/privacy and cost specifications |
| Architecture, APIs or technology | [Platform Architecture](../../PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md) or [Technology Stack](../../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) | Relevant domain and data contracts |
| Data model, ingestion, quality or provenance | [Data Foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md) or [Data Standards](../../DATA_STANDARDS.md) | Ingestion lifecycle and relevant source/domain specification |
| Wiki content, research or place names | [Wiki Editorial Governance](../../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) or [Research and Data Sources](../../RESEARCH_AND_DATA_SOURCES.md) | Data standards, Internationalisation, territorial inventory |
| Historical or literary research | [Those Old Times](../../THOSE_OLD_TIMES_SPECIFICATION.md) | Research methods and Wiki editorial governance |
| Maps, signage or parking | [Map Specification](../../MAP_SPECIFICATION.md), [Road Signage](../../ROAD_SIGNAGE_SPECIFICATION.md) or [Parking](../../PARKING_SPECIFICATION.md) | Data foundation, technology baseline and matching inventory |
| Navigation, routing or journey costs | [Navigation index](../../products/navigation/README.md) | Routing, Journey Costs, Live Disruption, offline and notifications |
| Public transport or passenger wayfinding | [Places and Public Transport](../../PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md) | Matching operator inventory, data standards and disruption |
| Tolls, permits or vehicle access | [Journey Costs and Vehicles](../../JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md) | [Portuguese legal/toll source register](../../data/portugal/legal-tolls-and-audio.md#23-portuguese-toll-exemptions-reductions-and-temporary-suspensions), [Mobility credentials and permits](../../domains/mobility/mobility-04-37-mobility-accounts-credentials-permits-and-vehicle-ac.md#37-mobility-accounts-credentials-permits-and-vehicle-access) |
| Aviation | [Aviation Coverage Plan](../../AVIATION_COVERAGE_PLAN.md) | [Aviation and aerodrome requirements](../../domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence), relevant Portugal source inventory |
| Wellbeing, health or medical devices | [Journey Wellbeing](../../JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md) or [Health Integration](../../HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md) | Security/privacy, notifications, accessibility and platform constraints |
| Entertainment, events or audio | [Entertainment and Audio](../../ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md) | Research inventory, platform rules and Navigation audio priority |
| What If?, security or accounts | Matching [What If?](../../WHAT_IF_SPECIFICATION.md), security, account or notification specification | Data provenance; Health only when handling health data |
| Reference-sensitive research or visual/geographic validation | [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md) | Relevant domain specification, source rights and explicit approval boundary |\n| Testing or release readiness | [Testing and Quality Assurance](../../TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md) | Performance, operations and MVP acceptance gates |

## Change rules
- Keep one canonical owner for each requirement. Link to it instead of copying detail.
- Keep indexes and task guides short. Update affected links when documents move or split.
- Preserve requirement meaning, approval status, legal conditions and safety constraints.
- Structural changes do not change product scope or authorise implementation.
