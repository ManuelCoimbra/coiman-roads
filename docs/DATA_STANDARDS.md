# Data Standards and Research Rules

**Status: Initial policy proposal.** The project owner has not yet decided on its approval. The [status words](#status-words) are decided (DEC-013 and DEC-019 in the [decision log](planning/decision-log.md)).

## Source traceability
For each imported or manually added dataset, record where applicable: source name and publisher, original URL or identifier, licence and usage conditions, geographic coverage, publication or capture date, import date, transformations and known limitations.

Public accessibility does not imply permission to reuse.

## Permitted source use
Prefer authoritative open datasets, official technical documents, properly licensed imagery, direct measurements and contributions with clear rights. Check whether a source permits the intended use, modification, redistribution and derivative datasets.

Do not trace, digitise or derive CMR road geometry from third-party map imagery unless the applicable terms explicitly permit it. Do not use Google Maps or Street View imagery to construct CMR geometry or derived map datasets.

OpenStreetMap may be useful, but its ODbL obligations must be respected. Do not mix datasets with incompatible licences without a documented review.

## Temporal and operational data
Every timetable, prediction, vehicle observation and service alert must carry its source and relevant timestamps. Keep scheduled times separate from predictions and observed events. Apply feed-freshness checks and suppress stale live status. Population values require a reference year and a defined statistical unit. Administrative boundaries require a source version and effective date. Closed or abandoned infrastructure must have a dated operational status.

## Live operational incidents

Represent each road or public transport incident as a time-bounded record linked to affected infrastructure, road directions, routes, trips, stops or stations. Store event time separately from source publication time and retrieval time. Preserve original source identifiers and URLs, source type, publisher, confidence, severity, last verification, expected end/review time and full status history.

Keep official confirmation, corroborated reports, single user reports, news references and AI assessments distinguishable. Severity and confidence are separate dimensions. A high-impact but unverified report must remain labelled as unverified. Never infer that a road or service has returned to normal because an alert is old or a feed is missing. Mark stale information explicitly and recheck serious incidents.

Do not scrape or redistribute protected content without permission. User-submitted reports require moderation, abuse controls, provenance and retention limits. AI-generated summaries must link to their evidence and must not add unsupported details.

## Geometry and factual accuracy
- Never invent missing road geometry.
- Do not infer exact dimensions from an image without a suitable measurement source.
- Do not assume visually adjacent roads are connected.
- Record direction, elevation and connectivity where relevant.
- Preserve conflicting source claims until resolved.
- Record uncertainty rather than hiding it.

## Status words

This document owns three separate lists for every CMR area. Each list answers one question, so a record can have a word from each. The Wiki keeps its own editorial steps. Live incidents keep their own words for now.

### Evidence quality

How well is this claim supported?

- **Verified:** supported by an authoritative source or a reliable direct measurement, and checked by a person.
- **Provisional:** supported by a source, but still needs confirmation.
- **Unverified:** incomplete, inferred or poorly supported.
- **Disputed:** credible sources disagree. Each position is shown with its source.
- **Unknown:** there is not enough evidence to give an answer. No value is shown.

These words describe evidence, not visual completeness. A detailed reconstruction is not automatically verified.

### State in time

Does it exist, and is it in use? Every state has a start date and, when it has ended, an end date.

- **Operational:** it exists and is in use.
- **Temporarily closed:** it exists and is expected to return to use.
- **Closed:** it exists, but is permanently out of use.
- **Removed:** it no longer exists.
- **Not opened:** it has never been in use. The project status says more.
- **Unknown:** the state at that date is not known.

"Historical" is not a state, because any state can be in the past. The dates show that. These words fit infrastructure. Towns and administrative areas use dates only.

### Project status

How far did the project get?

- **Proposed:** publicly proposed, with no evidence of approval.
- **Under study:** being assessed, for example for feasibility, planning or environmental effects.
- **Approved:** formally approved, but not started.
- **Contracted:** a contract has been awarded, but work has not started.
- **Under construction:** work has started.
- **Completed:** work has finished, but it is not yet verified as open.
- **Cancelled:** formally cancelled or abandoned, with evidence.
- **Never built:** no construction took place, and no formal cancellation was found.
- **Unknown:** the current status is not certain.

"Delayed" and "modified" are dated events, not statuses. When completed work is verified as open, its state in time becomes "Operational".

### Label for pictures, signs and reconstructed shapes

How was this picture or shape made? This is a label, not a status.

- **Documented:** shows what direct evidence supports, such as a surviving photograph or an official plan.
- **Reconstructed:** recreated from technical documents, standards or incomplete records.
- **Hypothetical:** a plausible design without evidence of the exact form.
- **Illustration:** helps the reader, but is not evidence.

Historical or hypothetical signage must not be presented as an officially installed sign.

## What If? isolation
What If? records must use a separate status or data layer. They must not be included in operational networks, scheduled-service assumptions, routing calculations or live navigation instructions.

## Review
Complex junctions, bridges, tunnels, lane arrangements and signage require human review before being marked verified. Preserve enough history to understand what changed, why it changed and which evidence supports the correction.


## Street-level and station feature data

Street furniture, road markings, crossings, traffic signals, railway tracks, level crossings, bus stops, platforms, station interiors and parking facilities must use geometry appropriate to the physical feature. Preserve points, lines, polygons, levels and network connections where relevant. Record positional accuracy, orientation, direction, elevation, applicable road or track, access restrictions, operational status, effective dates, source licence, verification date and confidence.

Do not classify an ordinary camera as a red-light enforcement camera without reliable evidence. Do not infer signal timing, platform assignment, access permissions, parking availability or step-free access from appearance alone. Keep typical platform usage separate from the live assignment for a particular trip. Keep scheduled, live and observed values distinct.

For station interiors and complex sites, preserve floor/level identifiers and valid pedestrian connectivity. Do not connect paths through walls, tracks, restricted areas or inaccessible vertical transitions. Mark unmapped areas and uncertain links explicitly. A missing feature must not be interpreted as proof that the area has been fully surveyed or that the feature does not exist.

Signal timing and crossing-delay estimates must identify their source and method, use ranges where precision is limited, and carry a freshness and confidence value. Never represent a modelled estimate as a live signal state. All enforcement-related mapping must comply with applicable law and must not facilitate evasion.

## Shared data foundation

All CMR products must use canonical entity identifiers and a common evidence, geometry, relationship and temporal model. Keep entity identity separate from names, source identifiers, geometries, observations and rendered map features. Preserve valid time and transaction time, and retain source and review history when records change.

CMR Wiki must remain usable without CMR Maps. The renderer is a consumer of approved geographic records, not the sole owner of infrastructure facts. CMR Maps is an independent implementation built on the CMR Data Foundation, not a port of the FR renderer. See the CMR Data Foundation specification for the canonical entity, identifier, temporal, geometry, evidence and interface model.

Network Change Intelligence must not silently overwrite verified geometry. Automated change detection creates review candidates. Safety-critical topology, restrictions and accessibility links require human validation. Historical and hypothetical records remain outside operational routing.

## Legal rule and project evidence integrity

Represent road rules and restrictions with jurisdiction, competent authority, exact legal source, geographic scope, applicable road-user or vehicle classes, effective and expiry dates, exceptions, supersession history and last legal verification. Keep binding law, official orders, advisory guidance and CMR interpretation distinct. Never treat missing legal data as permission. Preserve the legal version applicable at the relevant date. Research applicable European exchange formats, including DATEX II and TN-ITS, without treating a data standard as a substitute for the authoritative legal instrument.

For mobility datasets, assess coverage, feature and attribute completeness, positional accuracy, topology, freshness, source reliability, verification and licence status as separate quality dimensions. A single score must not conceal missing dimensions. Missing data is unknown, not confirmed absence. Automated validation creates review tasks and must not silently overwrite verified records.

For projects and public works, preserve planned and actual dates, status history, source, responsible authority and documented changes. Use the [project status](#project-status) words, and keep them separate from the state in time. Only verified operational assets may enter active routing.
## Mobility credentials, permits and legal entitlements

Represent external mobility accounts and permissions as separate linked entities. Do not collapse accounts, cards, payment methods, fare products, vehicle identifiers and legal permits into one generic credential record.

A credential or permit record should preserve issuer, product/type, holder category, associated vehicle or registration plate where applicable, geographic and operator scope, exact entitlement, vehicle class, conditions, operating days/hours, validity dates, activation/validation status, fees, exclusions, source, terms version, last verification and confidence.

For legal restrictions, preserve the authoritative jurisdiction, legal instrument, issuing authority, geometry, vehicle/user categories, effective dates, exceptions, application requirements and supersession history. A permit's existence does not prove that it authorises every action in the area. Distinguish access, stopping, loading/unloading, parking, tariff exemption and payment capability.

Keep provider account data and credentials protected. Store only the minimum information required, mask identifiers, use authorised account-linking methods and never retain passwords, payment secrets, transponder secrets or dynamic ticket credentials in plain text. Manual user-entered records must remain possible when no authorised integration exists.

Never infer permission from missing data. Use explicit states for confirmed compatible, confirmed incompatible, expired, suspended, pending verification and unknown. Recheck time-sensitive terms and legal rules against current official sources before routing or displaying eligibility.

## Territorial, environmental and essential-service data

For buildings, addresses, public services, utilities, land use, environment, hazards, demographics, economic activity and public projects, preserve the competent publisher, source identifier, licence, geographic and temporal coverage, methodology, resolution, effective date, retrieval date, known omissions and confidence. Keep official observations, administrative records, user reports, remote-sensing interpretations and modelled estimates distinct. Statistical values require a defined unit and reference period. Service availability must not be inferred from a mapped building or nearby network.

Apply privacy and security controls to demographic, housing, health, education, social-service, utility and emergency information. Publish aggregate or generalised information where detailed data could identify people, expose private property or reveal critical infrastructure vulnerabilities. Publicly viewable does not mean reusable. Written permission may be needed for detailed maps, operational feeds, indoor plans or derived datasets. See `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Aviation data and aerodrome records

Aviation records require authoritative facility identifiers, legal classification, operator, access status, certification or approval status, operational dates, source authority, licence, publication and effective times, last verification, confidence and change history. Preserve AIRAC and other source-effective cycles where applicable. Keep AIP/eAIP, amendments, supplements, AIC, eVFR and NOTAM-derived information versioned and subject to source terms. Separate passenger-facing airport information from operational aeronautical information. Do not infer landing permission, runway suitability, obstacle clearance or flight safety. Do not redistribute protected charts or airport plans without permission. See [Aviation, Aerodromes and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## Multimodal data consistency

Use distinct typed records for physical networks, scheduled services, transfers, tickets, reservations, access permissions and observed operations. A passenger flight or ferry service is a time-dependent connection between facilities, not a road segment. A route shown on a map does not prove a right of access, operational availability or a confirmed booking.

Preserve each mode's authority, identifiers, source edition, effective period, retrieval time, verification date, licence, confidence and operational status. Never merge scheduled, predicted, confirmed and observed states. Keep passenger-facing service information separate from restricted aviation, maritime, rail and emergency operations. The canonical Portuguese aviation inventory and its source date are in `docs/AVIATION_COVERAGE_PLAN.md`.
