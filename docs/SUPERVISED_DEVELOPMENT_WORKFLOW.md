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
