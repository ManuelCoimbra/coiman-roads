# Claude Code Project Instructions

## Project status

Coiman Roads (CMR) is concept-stage. This repository records research, requirements and plans, not proof of implemented services.

CMR has four product areas: Wiki, Maps, Navigation and What If?. Shared foundations support them. Those Old Times is a historical experience within CMR, not a fifth product.

## Context loading

Read this file, then [Claude Task Guides](docs/development/task-guides/README.md). Load one matching guide and only the canonical documents required for the task. Do not load the root README, full documentation index, unrelated specifications, all inventories or all milestone periods by default.

Follow dependencies only when the task crosses them. Indexes route to canonical owners; child specifications own detailed requirements. For milestone work, load the relevant period index and exact parent section.

## Non-negotiable rules

- Preserve source provenance, licences, attribution and redistribution limits. Public availability is not reuse permission. Review source rights before dataset ingestion, storage, publication or automated collection. Do not contact providers without explicit approval.
- Treat legal, toll, access and vehicle rules as jurisdiction-specific, versioned and date-effective. Prefer primary sources and record uncertainty.
- Never invent coverage, freshness, availability, legal status or operational capability. Distinguish verified, provisional, disputed, stale, unavailable and unknown.
- Navigation requires validated topology and reliable data. Instructions must remain safe and unambiguous. Do not begin active Navigation before road, pedestrian and public transport coverage, topology and routing requirements pass review.
- Health data requires granular consent and minimisation. CMR must not diagnose, recommend treatment, alter medical devices or claim fitness to drive.
- Protect privacy, accessibility, security, resilience and performance.
- Wiki is the first development priority. Maps is independent and requires separate owner approval for implementation scope, sources, licences, architecture and validation. Do not port the Flags Revamp Canvas renderer or make Maps depend on FR completion.
- Do not introduce conflicting languages, frameworks or licences without an owner-reviewed decision.
- Do not scrape websites, bypass access controls or derive CMR geometry from Google Maps or Street View. Respect OpenStreetMap ODbL obligations.
- Production price feeds, camera databases, background location learning, continuous journey tracking and profiling require source/licence review, approval and privacy assessment.

## Laptop-first storage

The laptop remains the primary development and validation machine. The proposed residential NAS is conditional, not available or approved. Follow the [AML laptop-first plan](docs/development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) and [NAS plan](docs/development/HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md) for storage-sensitive work.

Remeasure free SSD space and CMR footprint after OS, partition or major software changes. Preserve at least 5 GB free, or a larger measured reserve. Before downloads, extraction, imports, builds or transformations, estimate final and peak temporary usage. Prefer synthetic fixtures, small regional samples, compressed inputs and incremental processing. Do not download national datasets for routine local work.

Never automatically delete user files, source data, accepted datasets, backups or uncommitted changes. Do not assume NAS, cloud storage, paid services or new hardware are available. Purchases, deployment, uploads, external storage and community access require explicit approval.

## Approval authority

The project owner has granted conditional approval for runnable prototypes and application implementation when the gates in [Supervised Development Workflow](docs/SUPERVISED_DEVELOPMENT_WORKFLOW.md) are met. Concept or documentation approval alone does not satisfy those gates. Before they are met, limit work to proposals, research, annotated analysis, mockups and non-executable examples. Separate approval remains required for real data acquisition, provider contact, external integrations, paid services, sensitive-data processing, deployment, public pilots, legal claims and releases. Roadmap dates are estimates, not commitments or release authorisation.

## Working method

1. Check the canonical owner, task scope, acceptance criteria and applicable approvals.
2. Load only relevant context and dependencies. Avoid duplicate requirements.
3. Make the smallest coherent change. Preserve approved requirements and record unresolved decisions.
4. Validate links, terminology, identifiers and acceptance criteria. Report changes, evidence and limitations.

## Language

Write technical specifications, Claude-facing documentation and code comments in English. Maintain public-facing English and European Portuguese (PT-PT) where practical.
