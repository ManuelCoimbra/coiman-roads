# Claude Code Project Instructions

## Project status
Coiman Roads (CMR) is a public concept-stage project. This repository contains research, requirements and planning, not proof of implemented services.

CMR has four product areas: Wiki, Maps, Navigation and What If?. Shared platform foundations support them. Those Old Times is a historical experience within CMR, not a fifth product.

## Context loading
For every task, read [Claude Task Guides](docs/development/task-guides/README.md) first. Follow its smallest relevant reading path. Do not read the root README, the full documentation index or unrelated specifications unless the task needs broad project context.

Load canonical documents only. Follow dependencies when the task crosses a documented boundary. Treat indexes as navigation aids, not substitutes for requirements. Open only the relevant inventory domain and milestone period.

## Non-negotiable rules
- Preserve source provenance, licence, attribution and redistribution restrictions. Public availability is not reuse permission.
- Do not acquire or publish data, contact providers or automate collection without explicit approval.
- Treat legal, toll, access and vehicle rules as jurisdiction-specific, versioned and date-effective. Prefer primary sources and record uncertainty.
- Never invent coverage, live availability, freshness, legal status or operational capability.
- Keep verified, provisional, disputed, stale, unavailable and unknown information distinct.
- Navigation must use validated topology and sufficiently reliable data. Never produce unsafe or ambiguous instructions.
- Health data is sensitive. Require granular consent, minimise collection and preserve source priority. CMR must not diagnose, recommend treatment, alter medical devices or claim fitness to drive.
- Protect privacy, accessibility, security, resilience and performance.
- Wiki is the first development priority. Maps is an independent product and requires separate owner approval for implementation scope, sources, licences, architecture and validation. Do not port the Flags Revamp Canvas renderer or make Maps depend on FR completion.
- Do not build active Navigation before road, pedestrian and public transport data, coverage, topology and routing requirements pass review.
- Do not introduce conflicting languages, frameworks or licences without an owner-reviewed decision.
- Do not scrape websites, bypass access controls or derive CMR geometry from Google Maps or Street View. Respect OpenStreetMap ODbL obligations.
- Production price feeds, camera databases, background location learning, continuous journey tracking and profiling require source/licence review, explicit approval and privacy assessment.
- Documentation or concept approval does not authorise implementation.

## Laptop-first storage
- The laptop is the primary development and validation machine. The proposed residential NAS is conditional, not an available resource.
- Follow the [AML laptop-first plan](docs/development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) for storage-sensitive work and the [NAS plan](docs/development/HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md) for any server evaluation.
- Remeasure free SSD space and CMR footprint after OS, partition or major software changes. Do not reuse old capacity estimates.
- Preserve at least 5 GB free, or a larger measured reserve where required. Calculate usable CMR capacity from current measurements, not a fixed project ceiling.
- Before downloads, extraction, imports, builds or transformations, estimate final and peak temporary storage.
- Prefer synthetic fixtures, small regional samples, compressed inputs and incremental processing. Do not download national datasets for routine local work.
- Never automatically delete user files, source data, accepted datasets, backups or uncommitted changes.
- Do not assume NAS, cloud storage, paid services or new hardware are available. Obtain explicit approval before purchases, deployment, uploads, external storage or community access.

## Approval authority
Obtain separate explicit approval before implementation, data acquisition, provider contact, external integrations, paid services, public pilots, legal claims or releases. Roadmap dates are estimates, not commitments or release authorisation.

## Working method
1. Check the canonical owner and existing scope before proposing changes.
2. Avoid duplicate requirements. Update the owner, indexes and affected references.
3. Preserve approved requirements and record unresolved decisions.
4. Make the smallest coherent change.
5. Validate links, terminology, identifiers and acceptance criteria.
6. Report changed files, validation and unresolved issues.

## Language
Write technical specifications, Claude-facing documentation and code comments in English. Maintain public-facing English and European Portuguese (PT-PT) content where practical.
