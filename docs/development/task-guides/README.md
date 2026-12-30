# Claude Task Guides

Use this routing table before opening project specifications. Read only the matching row's start document. Add optional documents only when the task crosses that boundary.

For Claude model selection, effort, escalation and handovers, see [Claude Code model and effort workflow](../CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md).

| Task | Start with | Add only when needed |
|---|---|---|
| Project scope or product boundaries | [Project concept](../../PROJECT_CONCEPT.md) | [Product requirements index](../../PRODUCT_REQUIREMENTS.md), [MVP and release criteria](../../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) |
| Delivery dates or sequencing | [Roadmap](../../ROADMAP.md) | [Milestone index](../../DETAILED_MILESTONE_REGISTER.md), then one relevant period file |
| AML regional work | [Portugal coverage plan](../../PORTUGAL_COVERAGE_PLAN.md) | [AML laptop-first plan](../AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md), matching data inventory, data foundation and ingestion |
| Laptop storage or data processing capacity | [AML laptop-first plan](../AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) | [Storage capacity](../../STORAGE_BUDGET_AND_CAPACITY_PLANNING_SPECIFICATION.md) |
| NAS evaluation or remote operation | [Home NAS plan](../HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md) | Storage capacity, operations, security/privacy and cost specifications |
| Architecture decision or API contract | [Platform architecture](../../PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md) | [Technology baseline](../../TECHNOLOGY_STACK_AND_FRAMEWORKS.md), relevant domain and data contracts |
| Technology selection or benchmark | [Technology baseline](../../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) | Platform architecture and the relevant proof-of-concept requirements |
| Data model or ingestion | [Data foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md) | [Data standards](../../DATA_STANDARDS.md), [ingestion lifecycle](../../DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md) |
| Data quality or provenance | [Data standards](../../DATA_STANDARDS.md) | Data foundation and the relevant source/domain specification |
| Wiki articles or editorial research | [Wiki editorial governance](../../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) | [Research methods](../../RESEARCH_AND_DATA_SOURCES.md), data standards, relevant territorial inventory |
| Historical or literary research | [Those Old Times](../../THOSE_OLD_TIMES_SPECIFICATION.md) | [Research methods and sources](../../RESEARCH_AND_DATA_SOURCES.md), Wiki editorial governance |
| Multilingual place names or localisation | [Internationalisation](../../INTERNATIONALISATION_AND_LOCALISATION_SPECIFICATION.md) | Research methods and Wiki editorial governance |
| Map rendering or geographic layers | [Map specification](../../MAP_SPECIFICATION.md) | Data foundation, technology baseline and matching territorial inventory |
| Road signage or parking | [Road signage](../../ROAD_SIGNAGE_SPECIFICATION.md) or [parking](../../PARKING_SPECIFICATION.md) | Map specification and data standards |
| Routing or navigation experience | [Navigation index](../../products/navigation/README.md) | Routing engine, costs, disruption, offline and notifications as needed |
| Public transport or passenger wayfinding | [Places and public transport](../../PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md) | Matching operator inventory, data standards and disruption specification |
| Portugal source research | [Research and data sources](../../RESEARCH_AND_DATA_SOURCES.md) | Only the matching file under docs/data/portugal/ |
| Tolls, permits or vehicle access | [Journey costs and vehicles](../../JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md) | Mobility domain index and current legal/toll inventory |
| Aviation | [Aviation coverage plan](../../AVIATION_COVERAGE_PLAN.md) | Aviation mobility specification and relevant Portugal inventory |
| Journey wellbeing | [Journey wellbeing](../../JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md) | Navigation, accessibility and notifications as needed |
| Health or medical-device integration | [Health integration](../../HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md) | Security/privacy, notifications, accessibility and platform-specific constraints |
| Entertainment, events or audio | [Entertainment and audio](../../ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md) | Research inventory, platform rules and Navigation audio priority |
| What If? proposals | [What If? specification](../../WHAT_IF_SPECIFICATION.md) | Data provenance and historical separation rules |
| Security, privacy or accounts | Matching security, account or notification specification | Health specification only when processing health data |
| Testing or release readiness | [Testing and quality assurance](../../TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md) | Performance, operations and MVP acceptance gates |

## Change rules
- Keep one canonical owner for each requirement.
- Replace repeated detail with a link to its owner.
- Keep indexes and task guides short.
- When moving or splitting a document, update all links and this table.
- Preserve requirement meaning, approval status, legal conditions and safety constraints.
- Structural changes do not change product scope or authorise implementation.
