# Claude Task Guides

For model selection, reasoning effort, escalation and session handovers, see the [Claude Code model and effort workflow](../CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md). This guide covers which project documents to load for a task.

Use this file as a routing table. Do not load all documents listed here. Select the row that matches the current task and open only the listed canonical sources.

| Task | Start with | Add only when relevant |
|---|---|---|
| Project scope or product boundaries | [Project concept](../../PROJECT_CONCEPT.md) | [Product requirements](../../PRODUCT_REQUIREMENTS.md), [release criteria](../../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) |
| Strategic planning | [Roadmap](../../ROADMAP.md) | [Milestone index](../../DETAILED_MILESTONE_REGISTER.md), then one period file under planning/milestones/ |
| AML laptop-first development | [AML Laptop-First Development and Storage Plan](../AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) | [Storage capacity specification](../../STORAGE_BUDGET_AND_CAPACITY_PLANNING_SPECIFICATION.md), [Portugal coverage plan](../../PORTUGAL_COVERAGE_PLAN.md), then only the task-specific data and architecture documents |
| NAS procurement, remote administration or community storage | [Home NAS, Remote Administration and Community Hosting Plan](../HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md) | [Storage capacity specification](../../STORAGE_BUDGET_AND_CAPACITY_PLANNING_SPECIFICATION.md), operations, security/privacy and cost specifications as needed |
| Architecture decision | [Platform architecture](../../PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md) | [Technology stack](../../TECHNOLOGY_STACK_AND_FRAMEWORKS.md), [data foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md) |
| Data model or ingestion | [Data foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md) | [Data standards](../../DATA_STANDARDS.md), [ingestion lifecycle](../../DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md) |
| Wiki content | [Editorial governance](../../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) | Data standards, accessibility |
| Map rendering or geographic layers | [Map specification](../../MAP_SPECIFICATION.md) | Data foundation, technology stack, relevant territorial inventory |
| Signage or parking | [Road signage](../../ROAD_SIGNAGE_SPECIFICATION.md) or [parking](../../PARKING_SPECIFICATION.md) | Map specification, supervised workflow |
| Routing or navigation UX | [Navigation index](../../products/navigation/README.md) | [Routing engine](../../ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md), costs, disruption, offline and notifications as needed |
| Public transport | [Places and public transport](../../PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md) | Relevant transport inventory and data standards |
| Portugal data research | [Data index](../../data/README.md) | Only the matching file under data/portugal/ |
| Tolls, permits or vehicle access | [Mobility domain index](../../domains/mobility/README.md) | Journey costs, legal/tolls inventory and relevant vehicle rules |
| Aviation | [Aviation coverage plan](../../AVIATION_COVERAGE_PLAN.md) | Mobility aviation part and Portugal aviation inventory |
| Health or wellbeing | Health or wellbeing specification | Security/privacy, notifications, accessibility |
| Historical or hypothetical infrastructure | Those Old Times or What If? specification | Map and data provenance rules |
| Security, privacy or accounts | Matching security, account or notification specification | Health specification only for health-data processing |
| Quality or release | Testing and acceptance criteria | Performance, operations and MVP gates |

## Rules for document changes
- Keep one canonical owner for each requirement.
- Replace duplicated detail with a link to the canonical owner.
- When moving or splitting a document, update all links and this routing table.
- Keep indexes short. Do not copy entire requirements into an index.
- Preserve original requirement wording and approval status when reorganising.
- A document split is structural only. It does not change product scope or grant implementation authority.
