# CMR What If? Specification

**Status: Approved concept and requirements. This area is separate from operational infrastructure. This document does not authorise implementation.**

## Purpose
CMR What If? documents infrastructure that was proposed, cancelled, delayed, modified or never built.

## One project record

What If? owns the one record of an unbuilt project until the work is verified as open. Wiki articles link to this record, and the [Wiki editorial rules](WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) also apply to it. When the work is verified as open, its state becomes "Operational" and the project record closes.

## Entry content
Where available, include project name and original proposal, location and affected roads, responsible authority or promoter, announcement/planning/delay/cancellation timeline, original design and alternatives, current status, reasons for changes, sources, publication dates, licences, confidence and unresolved questions.

## Evidence classes
In this document, "evidence class" means the label that says how a design, picture or shape was made: documented, reconstructed, hypothetical or illustration. [Data Standards](DATA_STANDARDS.md#label-for-pictures-signs-and-reconstructed-shapes) owns the meanings. Claims in a record use the evidence words in the same document.

Label these classes clearly in articles, maps and visual material.

## Signage and visualisations
Fictional signs may be reconstructed for cancelled or proposed projects only when their basis is explained. Label them as documented, reconstructed or hypothetical. Never present them as officially installed signs without evidence.

## Dedicated What If? map

CMR What If? should have its own dedicated map experience. It should be a distinct product interface with its own controls, layers, legends, filters and project-focused navigation.

The What If? map should use the shared CMR geographical foundation and reference the same real-world locations and stable infrastructure identifiers as CMR Maps. It must not create a disconnected duplicate of the base geography. Proposed and historical features must remain separately stored and typed so they cannot be mistaken for operational infrastructure.

### Map content

The map may display:
- Proposed roads, motorways and junctions.
- Cancelled or abandoned projects.
- Delayed projects.
- Original and revised alignments.
- Historical proposals and never-built infrastructure.
- Proposed or unbuilt bridges, tunnels, interchanges and other structures.
- Existing roads and landmarks as geographic context.

### Status and evidence presentation

Every mapped project or feature must display its status and evidence class. Use the project status words in [Data Standards](DATA_STANDARDS.md#project-status).

A delay or a change to the design is a dated event in the project history, not a status. A project can be under construction and delayed at the same time. Show these events together with the status:
- **Delayed:** a documented delay affects the project.
- **Modified:** the proposal or approved design has changed.

These statuses describe project history, not evidence quality. Evidence classes remain separate: documented, reconstructed, hypothetical or illustration. Do not infer a status from a news headline or an undated map.

A project may move between statuses over time. Preserve its status history and the dates and sources supporting each change. If the current status is uncertain, mark it as "Unknown" rather than choosing a definitive status.

### Map controls and exploration

The dedicated map should support:
- Filtering by status, delay or modification, project type, period, region and evidence class.
- Showing or hiding individual project layers.
- Selecting a project to open its What If? record.
- Navigating from a project record to its location on the map.
- Showing the existing operational network as a clearly distinguished context layer.
- Comparing the original proposal with later revisions and the current built result, where reliable data exists.
- Displaying project timelines and source references.
- Distinguishing approximate alignments from precisely documented geometry.

Use clear, consistent visual conventions for proposed, cancelled, historical, reconstructed and hypothetical features. The legend must explain those conventions. Do not rely on colour alone to communicate status.

### Comparison modes

Where the source material supports it, provide comparison views such as:
- Current operational infrastructure.
- Original proposal.
- Revised proposal or approved design.
- Final constructed result.

Users should be able to switch between versions or overlay them. Each version must retain its own date, status, evidence class and sources. Do not fabricate missing historical geometry to make a comparison look complete.

### Relationship with CMR Maps and Navigation

- **CMR Maps** remains the map experience for existing and operational infrastructure.
- **CMR What If?** provides the dedicated experience for proposed, cancelled, delayed, modified and never-built infrastructure.
- Both experiences share the geographical foundation, base map context and stable references to real-world entities.
- What If? features must not appear as operational infrastructure or services in CMR Maps by default. If a future cross-product overlay is approved, it must be explicitly labelled and disabled by default.
- What If? data must never be supplied to active routing or navigation as traversable infrastructure.
- An approved project is still not operational infrastructure. Only verified, completed and operational assets or services may enter the relevant active network or service catalogue through the normal data validation process.

### Data and safety constraints

Store What If? geometries and project states separately from all current operational networks and services. Enforce this separation in the data model, APIs, map layers, exports and routing interfaces, not only through visual styling.

Every geometry must record its source, date, confidence, precision and whether it is exact, approximate, reconstructed or hypothetical. Where a proposal has multiple possible alignments, preserve the alternatives rather than merging them into one apparently certain route.

The dedicated What If? map is a product requirement. It does not authorise implementation of CMR Maps, migration of an existing map, or development of navigation. Those activities remain subject to their own approval gates and roadmap.

## Research workflow
Use official project documents, planning applications, environmental assessments, procurement records, historical maps, authority publications and reputable reporting. Preserve conflicting sources. Ask the project owner for additional material when research is insufficient.

## Strict operational separation
What If? infrastructure must have a separate data status and presentation layer. Unbuilt roads, railways, airports, runways, ports, terminals and other facilities must never enter operational networks, routing engines or active navigation. A proposal may reference existing assets without becoming part of the live network.

## Project progress and public evidence

CMR What If? may link to the Infrastructure Project Observatory for documented project milestones, public consultation, environmental assessment, approvals, procurement, contract awards, budgets, construction progress, delays, modifications and opening. Preserve source, date, status history and the distinction between planned, awarded, revised and final financial figures. Do not infer project completion or expenditure from incomplete reporting. A project remains outside active routing until its resulting infrastructure is verified as completed and operational.

Road Design Review may compare documented proposal revisions and approved designs, but it does not certify engineering compliance. Link source drawings through the Infrastructure Design Archive and preserve revision, scale, coordinate reference, licence and as-built status.

## Proposed and hypothetical aviation infrastructure

CMR What If? may document proposed, cancelled, delayed, modified or never-built airports, aerodromes, runways, terminals, heliports and regional air links. Preserve evidence class, project status, dates, source material and uncertainty. Keep every unbuilt aviation asset separate from operational facility records and current passenger routing. A proposal or approval does not mean an aerodrome is built, certified or open. See [Aviation, Aerodromes and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## Proposed multimodal infrastructure

CMR What If? may document proposed, cancelled, delayed, modified or never-built projects across transport modes, including roads, railways, public transport, airports, aerodromes, runways, heliports, ports, ferry terminals, logistics hubs and intermodal connections. Preserve the source proposal, responsible authority, evidence class, status, timeline, design revisions and uncertainty. Keep proposals separate from current infrastructure and active routing. Approval of a project does not mean construction is complete or that a service is operational.

## Territorial proposals and service changes

Proposed land-use, public-service, utility-service, environmental-restoration and public-space changes follow the cross-sector boundaries in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Preserve legal status, evidence, responsible authority and dates. A proposal or planning designation must never be treated as an operational service, completed asset or legal permission.
