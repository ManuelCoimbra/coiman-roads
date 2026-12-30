# Supervised Development Workflow

**Status: Required method for reference-sensitive work.**

## Purpose
Use an iterative owner-reviewed process wherever factual, legal, visual, geographic or operational accuracy matters. Examples include road geometry and signage, complex junctions, bridges and tunnels, station and terminal layouts, aerodrome mapping, public access paths, multimodal transfers and 3D infrastructure.

## Workflow
1. Identify one bounded task and its acceptance criteria.
2. Gather permitted sources and record dates and licences.
3. Separate confirmed facts, assumptions and unknowns.
4. Check that the exact task, boundaries and acceptance criteria have explicit owner approval. If they do, produce only the bounded and reversible work that was approved. If they do not, prepare a proposal, research summary, annotated analysis, mockup or non-executable example only. Do not create runnable prototypes or modify application/runtime code before implementation approval.
5. Present sources, assumptions and unresolved issues to the project owner.
6. Apply corrections without discarding review history.
7. Ask for explicit approval before treating the result as an authoritative reference.
8. Store approved examples and provenance in the relevant reference directory, using the canonical owner and reference-state labels.

## Pre-approval boundary

Concept or requirements approval establishes intended behaviour; it does not authorise implementation. Before explicit approval of the exact implementation scope, work is limited to research, proposals, annotated analysis, mockups and non-executable examples. Do not create runnable prototypes, production code, data imports, automated collection, external integrations or provider accounts during this stage. Obtain separate approval for data acquisition, provider contact, paid services, deployment, public pilots and releases. An approval for one activity does not imply approval for another.

## Conditional approval for runnable work

**The project owner has approved runnable prototypes and application implementation conditionally, subject to the gates below.** This is permission to proceed when the relevant conditions are met. It is not blanket approval for every feature, integration, dataset, service, purchase, deployment or release.

### Runnable prototypes

A runnable prototype may be created when all of the following are true:

1. The task has a bounded purpose, named owner, defined scope and observable acceptance criteria.
2. The prototype is needed to test a technical or interaction assumption that cannot be assessed adequately with a proposal, mockup or non-executable example.
3. Its workspace, files, dependencies and expected storage use are identified. The laptop-first storage preflight applies to downloads, extraction, builds, databases, caches and generated outputs.
4. It uses synthetic data or specifically approved test data. It does not use real personal, health, confidential, restricted or unlicensed data.
5. It runs locally in an isolated development environment. Network access, external APIs, provider accounts, telemetry, background collection and third-party services remain disabled unless separately approved.
6. It does not alter production systems, authoritative CMR datasets, user files outside the approved workspace or live services.
7. Its tests, known limitations, cleanup and rollback steps are documented.
8. The prototype is labelled experimental and is not presented as a production feature or public release.

### Application implementation

Application or service implementation may proceed when all of the following are documented and reviewed for the specific scope:

1. Approved requirements, user flows, exclusions and measurable acceptance criteria.
2. Architecture, technology choices, interfaces, data models and ownership boundaries.
3. Source provenance, licence and lawful-use review for every non-synthetic dataset or external asset.
4. Security and privacy assessment appropriate to the data and processing, including threat analysis, consent, access control, retention and deletion where relevant.
5. Accessibility, usability, platform constraints and failure/offline behaviour.
6. Test strategy and evidence requirements covering unit, integration, end-to-end, regression, performance, accessibility, security, data quality and recovery as applicable.
7. Resource, storage, performance and operational cost estimates within the approved laptop or infrastructure capacity.
8. Error handling, observability, backup, migration and rollback plans appropriate to the component.
9. A named maintainer or operational owner and a plan for documentation, support and future changes.
10. Explicit owner approval of the implementation scope and its dependencies before work starts.

A failed or unresolved gate keeps the affected work at proposal, research or prototype stage. Approval of one component does not approve adjacent features or downstream deployment.

### Separate approvals that remain mandatory

Conditional approval for runnable work does not authorise:
- Acquiring, importing, redistributing or publishing real datasets beyond the approved test data.
- Contacting providers, authorities or third parties on the project's behalf.
- External API access, credentials, account creation, paid services or recurring costs.
- Processing personal, health or other sensitive data.
- Production deployment, public access, pilots, beta distribution or releases.
- Legal, safety or operational claims that have not passed the relevant specialist review.

Each of these requires its own explicit approval and applicable legal, security, privacy, licensing and acceptance checks. Release approval remains governed by the roadmap and [MVP and Release Acceptance Criteria](MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md).

## Reference states
- **Approved:** may guide future work.
- **Needs correction:** retain to understand mistakes, but do not use as an authoritative target.
- **Rejected:** do not reproduce.
- **Provisional:** not yet reviewed.

## Feedback records
Preserve the original example, feedback, changes, final status, reviewer and date. Do not treat repeated exposure to feedback as model training. Claude Code can use repository documentation and approved examples as project context, but this does not permanently train or modify the underlying model.

## Special controls
Chevrons require closer review. Complex junctions, bridge decks, tunnel connections, lane transitions, station interchanges, airport terminal access, aerodrome boundaries and multimodal transfer links require geographic and source validation. Aviation and other regulated transport domains also require competent-authority sources and specialist review. Never infer operational permission or safety from a visual reconstruction. Do not use What If? examples as operational infrastructure references. Never claim owner approval unless it was explicitly given.

## Cross-sector geographic review

Apply source, geometry, access and privacy review to territorial layers as well as transport assets. Public buildings, service entrances, utility coverage, land-use zones, environmental observations, hazard layers and demographic data have different accuracy, resolution, temporal and legal requirements. Do not infer access, service availability, utility connection, legal status or safety from proximity or visual appearance. Generalise sensitive infrastructure and small-population statistics. Use `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md` as the domain boundary reference.
