# Claude Code Project Instructions

## Project status and product model
Coiman Roads (CMR) is a public concept-stage project. This repository contains planning, requirements and research, not proof of implemented applications or services.

CMR has four product areas: CMR Wiki, CMR Maps, CMR Navigation and CMR What If?. Shared platform foundations support all four. CMR Those Old Times is a dedicated historical experience, not a fifth standalone product.

## Documentation loading
Do not read every document by default. Start with `README.md` and `docs/README.md`. Use [Claude Task Guides](docs/development/task-guides/README.md) to identify the smallest set of canonical documents for the task. Load only relevant files and follow dependencies when necessary.

Large inventories and milestone registers are reference material. Open only the relevant thematic inventory or planning period. Do not load all periods, all mobility domains or all product specifications for an unrelated task.

## Non-negotiable rules
- Preserve source provenance, licence terms, attribution and redistribution restrictions. Do not acquire or publish data without rights review.
- Keep source-readiness status separate from provider-contact status. Do not contact providers without explicit approval.
- Treat Portuguese legal, toll, access and vehicle rules as jurisdiction-specific, versioned and date-effective. Cite primary sources and record uncertainty.
- Do not invent coverage, live availability, data freshness or operational capabilities.
- Navigation must not provide unsafe or ambiguous instructions. Distinguish verified, stale, unavailable and unknown data.
- Health data is sensitive. Use explicit, granular consent, minimise collection and preserve source priority. CMR must not diagnose, recommend treatment, alter medical devices or claim fitness to drive.
- Protect privacy, accessibility, security, resilience and performance across all products.
- CMR Wiki is the first development priority. Do not implement CMR Maps until the owner explicitly approves its scope, data sources, licences, architecture and validation plan. CMR Maps is independent of Flags Revamp completion. Do not port the FR Canvas renderer.
- Do not build active navigation before road, pedestrian and public transport data, geographic coverage and routing requirements have been reviewed.
- Do not introduce a conflicting language or framework without an owner-reviewed architecture decision. Do not select software or data licences without owner approval.
- Do not scrape websites, bypass access controls or reuse restricted datasets. Do not derive CMR geometry from Google Maps or Street View. Respect OpenStreetMap ODbL obligations and document compatibility reviews.
- Do not introduce production price feeds, camera databases, background location learning, continuous journey tracking or personal profiling without source/licence review, explicit approval and an appropriate privacy assessment.
- Technology selection and documentation approval do not authorise implementation.

## Laptop-first storage constraint
- The laptop remains the primary development and validation machine. A residential NAS is a conditional proposal for July 2027, not an available or approved resource.
- Follow [AML Laptop-First Development and Storage Plan](docs/development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) for storage-sensitive work. The plan uses rolling stages and has no fixed end date.
- Measure actual free SSD space and the existing CMR footprint after OS, partition or major software changes. Do not assume the previous 20 GB free-space estimate or 15 GB CMR footprint limit remains valid.
- Preserve at least 5 GB of free SSD space, or a larger measured reserve if required. Calculate the usable CMR budget from current measurements rather than applying a fixed footprint ceiling.
- Before downloads, extraction, imports, builds or data transformations, check available space and estimate final plus peak temporary usage.
- Prefer synthetic fixtures, small regional samples, compressed inputs and incremental processing. Do not download national datasets for routine local development.
- Never delete user files, source datasets, accepted data, backups or uncommitted changes automatically.
- Do not assume the proposed NAS, cloud storage, paid services or new hardware are available or authorised. Follow [Home NAS, Remote Administration and Community Hosting Plan](docs/development/HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md) for its evaluation. Obtain explicit approval before purchase, deployment, external storage, uploads, community access or spending.

## Approval authority
Concept approval is not implementation approval. Obtain separate explicit approval before implementation, data acquisition, provider contact, external integrations, paid services, public pilots, legal claims or releases. Roadmap dates are estimates, not commitments or release authorisation.

## Working method
1. Check the canonical specification and existing scope before proposing changes.
2. Avoid duplicate requirements. Update the canonical owner, indexes and affected references.
3. Preserve approved requirements and record unresolved decisions.
4. Make the smallest coherent change.
5. Validate links, terminology, identifiers and acceptance criteria.
6. Report changed files, assumptions, tests and unresolved issues.

## Language
Write technical specifications, Claude-facing documentation and code comments in English. Maintain public-facing English and European Portuguese (PT-PT) content where practical.
