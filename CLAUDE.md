# Claude Code Project Instructions

## Project status
Coiman Roads (CMR) is a **public concept-stage project**. It is not a finished product and no production services are currently available.

This repository currently contains planning and policy documents. Do not assume that an application, map, database, API or navigation engine already exists.

## Language policy
- Write technical specifications, implementation plans, code comments and Claude-facing documentation in English.
- Public-facing documentation should support English and European Portuguese (PT-PT) where practical.
- Use European Portuguese terminology and spelling in Portuguese content.
- Do not use Brazilian Portuguese unless explicitly requested.

## Project identity
Official name: **Coiman Roads**  
Short name: **CMR**  
Primary mark: **CM | R**  
Brand palette: use the existing Coiman blue and navy palette. Obtain exact colour values from approved Coiman brand assets when implementation begins. Do not guess them.

Product areas:
1. CMR Wiki
2. CMR Maps
3. CMR Navigation
4. CMR What If?

Keep all four identities visually related to the main Coiman Roads identity.

## Initial geographical scope
The first planned release covers Portugal only: mainland Portugal, the nine islands of the Azores, and Madeira including Porto Santo. Do not expand this scope without explicit project-owner approval.

## Core architecture principle
The four product areas should ultimately share a common, traceable road database with stable identifiers and relationships. Do not create isolated datasets that cannot be linked.

Database technology, application stack and hosting architecture are not approved. Research and compare options before recommending a selection.

## Critical implementation gates
- Do not implement or port CMR Maps until the project owner explicitly authorises it.
- Do not build active navigation before road data and routing requirements have been reviewed.
- Do not turn provisional roadmap items into committed release dates.
- Do not select or add a software or data licence without project-owner approval.
- Prefer small, linked documentation files over one large monolithic document.

## CMR What If? separation
CMR What If? covers proposed, cancelled, delayed, modified and unbuilt infrastructure.
- Keep hypothetical and unbuilt infrastructure separate from operational infrastructure.
- Never include unbuilt road segments in active routing or navigation.
- Label material as documented, reconstructed or hypothetical.
- Preserve sources, dates, confidence and unresolved questions.
- Never present a hypothetical sign or reconstruction as an officially installed sign.

## Data integrity
- Never invent road geometry, connectivity, dimensions, lane counts, signage or infrastructure details.
- Record source, licence, date and transformations for imported datasets.
- Distinguish verified, provisional, unverified, disputed, historical and hypothetical information.
- Preserve conflicting evidence for review.
- Require human review for complex junctions, bridges, tunnels, lane arrangements and signage.
- A visually convincing model is not proof of geographic accuracy.

## Source and licence restrictions
Publicly accessible does not mean reusable.
- Check the licence and terms for every dataset and visual source.
- Do not trace, digitise or derive CMR geometry from Google Maps or Street View imagery.
- Respect OpenStreetMap ODbL obligations when using OSM data.
- Do not mix incompatible datasets without documenting the issue and obtaining approval.
- Prefer authoritative open data and properly licensed sources.

## Working method
1. Inspect the existing repository before making changes.
2. Summarise the current state and identify missing decisions.
3. Propose a small, reviewable plan.
4. Separate confirmed requirements from assumptions.
5. Implement only work within the approved scope.
6. Add or update tests and documentation when implementation exists.
7. Report changed files, validation performed, unresolved issues and assumptions.

Do not claim a task is complete unless files and checks confirm it.

## Decision authority
The project owner makes final decisions on scope, branding, architecture, data policy and implementation priorities. Claude may research, compare and recommend options, but must not silently convert recommendations into project decisions.
