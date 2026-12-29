# Claude Code Instructions

## Project state
Coiman Roads (CMR) is a public concept-stage project. This repository contains documentation and planning. Do not assume production applications, services, databases, APIs or navigation engines exist.

## Product model
CMR has four product areas: CMR Wiki, CMR Maps, CMR Navigation and CMR What If?. Shared platform foundations support all four. CMR Those Old Times is a dedicated historical experience within the CMR ecosystem, not a fifth standalone product.

## How to read documentation
Do not read the entire documentation set by default. Start with `README.md`, this file and `docs/README.md`. Then load only the task guide and canonical specifications relevant to the requested work.

Task routing:
- Project scope or priorities: `docs/project/README.md`, `docs/PROJECT_CONCEPT.md`, `docs/PRODUCT_REQUIREMENTS.md`.
- Roadmap or schedule: `docs/ROADMAP.md`, then the relevant file under `docs/planning/milestones/`.
- Architecture or technology: `docs/architecture/README.md`, `docs/PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md`, `docs/TECHNOLOGY_STACK_AND_FRAMEWORKS.md`, `docs/CMR_DATA_FOUNDATION_SPECIFICATION.md`.
- Wiki: `docs/WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md`.
- Maps: `docs/MAP_SPECIFICATION.md`, `docs/ROAD_SIGNAGE_SPECIFICATION.md`, `docs/PARKING_SPECIFICATION.md`.
- Navigation: `docs/products/navigation/README.md`, `docs/ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md`, and only the relevant navigation part.
- What If?: `docs/WHAT_IF_SPECIFICATION.md`.
- Historical experience: `docs/THOSE_OLD_TIMES_SPECIFICATION.md`.
- Portugal data research: `docs/data/README.md` and only the relevant file under `docs/data/portugal/`.
- Public transport: `docs/PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md` and relevant Portugal transport inventory.
- Health or wellbeing: the relevant health/wellbeing specification plus privacy and notification rules.
- Quality, privacy or operations: use the matching file listed in `docs/README.md`.

Large inventories and milestone registers are reference material. Never load all their parts unless the task explicitly requires a complete audit. The index files identify the appropriate sections. Prefer the narrowest source file.

## Non-negotiable rules
- The initial geographic scope is mainland Portugal, the nine Azores islands, Madeira and Porto Santo. Do not expand it without owner approval.
- Treat roadmap dates as estimates, not commitments or release authorisation.
- CMR Wiki is the first development priority.
- CMR Maps requires explicit owner approval of scope, data sources, licences, architecture and validation plan. It is independent of Flags Revamp. Do not port the FR Canvas renderer.
- Do not build active navigation before road, pedestrian and public transport data, coverage and routing requirements have been reviewed.
- Never invent geometry, connectivity, dimensions, lane counts, signage, legal rules, live status or source capabilities.
- Public availability does not imply reuse permission. Check licences, terms, attribution and provenance before using data or imagery.
- Keep operational, historical, proposed, cancelled, reconstructed and hypothetical infrastructure distinct.
- Preserve source, effective date, retrieval time, freshness, confidence and uncertainty for sourced data.
- Keep scheduled services, predictions, observations and alerts distinct. Never infer live status from missing or stale data.
- Health data must remain user-authorised and privacy-protected. CMR must not diagnose, recommend treatment, replace a medical device display or change device settings.
- Navigation and emergency instructions retain priority over entertainment. Do not design interactions that encourage unsafe driving or enforcement evasion.
- Do not initiate provider contact, paid services, production integrations, background tracking, public pilots or releases without separate owner approval and required legal, privacy, safety and security reviews.
- Do not select licences, providers or architecture alternatives without recording the evidence and obtaining the required owner decision.

## Product and data boundaries
Roads remain central, but the shared data model supports distinct multimodal networks, services, facilities, transfers, access rules and operational states. Do not force rail, aviation, maritime, walking, cycling or other modes into a road graph. Follow the canonical architecture and data foundation specifications.

Use CMR Maps as the shared mapping capability. Wiki and Navigation should consume shared map and geographic services rather than create duplicate map databases or renderers.

## Language
Write technical specifications, plans and Claude-facing documentation in English. Public-facing documentation should support English and European Portuguese where practical. Use PT-PT terminology in Portuguese. Do not use Brazilian Portuguese unless requested.

## Working method
1. Inspect repository status and relevant files.
2. Read the task guide and canonical specifications only.
3. Identify confirmed requirements, assumptions, conflicts and missing decisions.
4. Propose a small, reviewable plan.
5. Change only owner-approved scope.
6. Validate links, tests and documentation affected by the change.
7. Report changed files, checks, unresolved questions and decisions still needed.

The project owner has final authority over scope, branding, architecture, data policy, reference approval and implementation priorities. Recommendations are not decisions. Concept approval is not implementation approval. Do not claim completion unless the files and checks confirm it.
