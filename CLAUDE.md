# Claude Code Project Instructions

## Project status
Coiman Roads (CMR) is a **public concept-stage project**. It is not a finished product and no production services are currently available. This repository currently contains planning and policy documents. Do not assume that an application, map, database, API or navigation engine already exists.

## Mandatory documentation review
Before planning or changing project files, read the relevant documents:
- README.md and docs/PROJECT_CONCEPT.md for project context.
- docs/PRODUCT_REQUIREMENTS.md for cross-product requirements and delivery order.
- docs/ROADMAP.md for provisional sequencing.
- docs/DATA_STANDARDS.md and docs/RESEARCH_AND_DATA_SOURCES.md before handling datasets.
- docs/PORTUGAL_COVERAGE_PLAN.md for initial geographic scope.
- docs/AVIATION_COVERAGE_PLAN.md and section 38 of docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md before aviation, aerodrome, heliport, flight or airport work.
- docs/CMR_DATA_FOUNDATION_SPECIFICATION.md for shared identities, multimodal network types and cross-mode transfer relationships.
- docs/TECHNOLOGY_STACK_AND_FRAMEWORKS.md for the recommended language, framework, map-rendering and data-storage baseline.
- docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md for land use, buildings, essential services, utilities, environment, hazards, economic activity, tourism, demographics and public planning records.
- docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md as the canonical detailed register for Portuguese dataset findings, source-readiness decisions, licence questions, geographic gaps and provider correspondence.
- docs/RESEARCH_AND_DATA_SOURCES.md as the concise research index. Do not duplicate detailed source records there. Update the inventory first, then update the index only when navigation or source categories change.
- Keep source-assessment states separate from provider-correspondence states. Follow section 15 of the inventory for contact drafts, owner approval and permission workflow.
- docs/PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md before place, boundary, settlement, station, stop, timetable or public transport work.
- docs/ROAD_SIGNAGE_SPECIFICATION.md and docs/SUPERVISED_DEVELOPMENT_WORKFLOW.md before signage or visual-reference work.
- docs/MAP_SPECIFICATION.md before any map-related planning.
- docs/PARKING_SPECIFICATION.md before parking-related work.
- docs/WHAT_IF_SPECIFICATION.md before What If? work.
- docs/THOSE_OLD_TIMES_SPECIFICATION.md before historical-road work.
- docs/FLAGS_INTEGRATION.md before flag-related work.
Do not treat a summary in this file as a replacement for the detailed specifications. CMR's scope includes the wider territorial context around mobility, not only transport infrastructure. Before adding a domain, inspect the canonical territorial specification and existing advanced capabilities to avoid duplicate systems.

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

Product areas: CMR Wiki, CMR Maps, CMR Navigation, CMR What If? and CMR Those Old Times. Keep all five identities visually related to the main Coiman Roads identity.

## Initial geographical scope
The first planned release covers mainland Portugal, all nine islands of the Azores, Madeira and Porto Santo. Plan administrative coverage for municipalities and parishes. Do not expand the first-release scope without explicit project-owner approval.

## Core architecture principle
All five product areas share one traceable multimodal data foundation with stable identifiers and relationships. Roads remain central, but the model must support mode-specific networks, scheduled services, facilities, transfers, access rules and operational states. Do not force every mode into a road graph. Follow `docs/TECHNOLOGY_STACK_AND_FRAMEWORKS.md` as the recommended planning baseline: TypeScript, React, Node.js/NestJS, Kotlin/Jetpack Compose, Swift/SwiftUI, Tauri 2, MapLibre, Python, PostgreSQL/PostGIS and selective Rust. Validate dependencies with bounded proofs of concept before production adoption.

## Critical implementation gates
- CMR Wiki is the first product development priority.
- CMR Maps is an independent MapLibre-based implementation. Do not port the Flags Revamp renderer. Map implementation still requires explicit project-owner approval of the milestone, data sources, licences, architecture and acceptance criteria.
- Do not build active navigation before road, pedestrian and public transport data, coverage and routing requirements have been reviewed.
- Do not turn provisional roadmap items into committed release dates.
- Do not select or add a software or data licence without project-owner approval.
- Prefer small, linked documentation files over one large monolithic document.

## Public transport accuracy
Follow docs/PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md. Keep scheduled times, real-time predictions, observed operations and service alerts distinct. Use current official operator or authority sources where possible. Record source and update timestamps. Never infer on-time status from missing or stale data. Never claim an operator has a public real-time API until it has been verified. Do not scrape operator websites or bypass access controls or terms. Obtain an authorised feed, API, licence or permission before automated extraction where required.

## Journey costs, vehicle profiles and alerts

Follow docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md. Journey comparison must include total costs: tolls, fuel, charging, public transport fares, parking and taxi/TVDE charges. Keep source, effective date, retrieval time, assumptions and estimate confidence visible. Never show unknown costs as zero or stale prices as current.

Vehicle profiles may contain make, model, year and confirmed engine/motor variant. Do not infer an exact variant from incomplete details and do not require a VIN. Vehicle-specific consumption estimates must distinguish official figures, independent measurements, modelled estimates and user calibration. Learned speed/efficiency profiles require separate explicit consent and privacy approval. Never use historical speeding as a target speed.

Support car and public transport first, while designing for walking, running, cycling, taxi/TVDE and other modes. Include a broad alert catalogue and Waze-style user reports with source provenance, corroboration, moderation, expiry and anti-abuse controls. Speed-limit and average-speed warnings must promote legal driving throughout the entire enforcement section. Never advise users to manipulate average-speed measurements or evade enforcement. Camera data must be lawfully sourced, verified, dated and direction-specific. Temporary user reports remain provisional.

Do not implement production price feeds, camera databases, background speed/location learning, voice reporting or user profiling without source/licence review and explicit project-owner approval.
 
## Live disruption intelligence and personal journeys

Follow docs/LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md. Treat current road and public transport status as a core Navigation requirement. Preserve the difference between official alerts, operator predictions, observed events, news reports, user reports and AI assessments. Every incident needs provenance, event time, publication/retrieval timestamps, freshness, confidence and lifecycle state. AI must not invent incidents, affected services or reopening times. A single unverified user report may support a clearly labelled provisional warning, never an unqualified confirmed closure.

Do not scrape sites, bypass access controls or collect/reuse news content without permission. Prefer official APIs, authorised feeds, open data and licensed publisher feeds. Never assume a website is safe to scrape or that a published timetable is real-time data.

Recurring journey profiles and day-before disruption warnings must be optional and disabled by default. Automatic journey detection requires separate explicit consent. Do not implement background location collection, continuous location trails or personal route profiling without an approved privacy design, GDPR/privacy impact assessment, retention policy and project-owner approval. Prefer local processing and minimal data retention. Provide user controls to inspect, edit, pause and delete journey profiles. Never sell or expose individual journey histories.

Do not start production integrations, paid API use, news monitoring or background tracking until the project owner approves the sources, permissions, privacy design and operational responsibilities.
 
## Place and historical integrity
Keep administrative boundaries, settlement footprints and statistical areas distinct. Population requires a reference year and source. Preserve historical boundary versions. Closed and abandoned infrastructure must not appear as operational.

## CMR Those Old Times historical integrity
Follow docs/THOSE_OLD_TIMES_SPECIFICATION.md. Keep historical states dated and separate from current operational networks and services across every mode. Distinguish documented evidence, reconstruction and uncertainty. Never infer that a historical route, station, port, airport or service is currently operational. Do not use historical geometry or schedules for active routing. Treat overseas territories and Spain as separate research/geographic scopes, not automatic extensions of the initial Portugal release.

## CMR What If? separation
Keep proposed, cancelled, delayed, modified and unbuilt infrastructure separate from operational infrastructure. Label material as documented, reconstructed or hypothetical. Preserve sources, dates, confidence and unresolved questions. Never include unbuilt transport assets or services in active routing, service availability or passenger guidance. Never present hypothetical signage as officially installed.

## Data integrity and research
Never invent road geometry, connectivity, dimensions, lane counts, signage or infrastructure details. Record source, licence, date and transformations. Distinguish verified, provisional, unverified, disputed, historical and hypothetical information. Preserve conflicting evidence. Require human review for complex junctions, bridges, tunnels, lane arrangements and signage.

Public accessibility does not mean reusable. Check terms for every dataset and visual source. Do not derive CMR geometry from Google Maps or Street View imagery. Respect OpenStreetMap ODbL obligations. Do not mix incompatible datasets without documented review and approval.

## Supervised reference workflow
Use docs/SUPERVISED_DEVELOPMENT_WORKFLOW.md. Treat the IP8.pptx presentation as a reference only when its actual contents are available and inspected. Do not assume every example is authoritative. The project owner's existing chevrons are not approved references and require additional supervision. Only explicitly approved examples may guide future reference work.

## Working method
1. Inspect the repository and read relevant specifications.
2. Summarise the current state and identify missing decisions.
3. Propose a small, reviewable plan.
4. Separate confirmed requirements from assumptions.
5. Implement only work within the approved scope.
6. Add or update tests and documentation when implementation exists.
7. Report changed files, validation performed, unresolved issues and assumptions.

Do not claim completion unless files and checks confirm it.

## Decision authority
The project owner makes final decisions on scope, branding, architecture, data policy, reference approval and implementation priorities. Claude may research, compare and recommend options, but must not silently convert recommendations into project decisions.


## Navigation experience, signal intelligence and app distribution

Before any navigation UI, signal timing, speed-triggered signal, Android/iOS, vehicle-display, APK or store-distribution work, read docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md. Treat signal types separately. Never infer speed-trigger thresholds, enforcement-camera status or live signal timing from appearance or a generic posted limit. Preserve source, direction, threshold, confidence and last verification. Warnings must promote lawful and safe driving and must not teach enforcement evasion.

Navigation concepts for phones, tablets and car displays require project-owner review before implementation. Android Auto, Android Automotive OS and Apple CarPlay have separate technical and approval requirements. Do not promise store approval. Android APK editions require approved package IDs, signing, checksums, provenance, update and rollback rules. Prefer one modular public-store app over repetitive near-identical listings. iOS does not use APKs.

CMR Maps should be a reusable shared capability that CMR Wiki can embed. Do not create a second map database or forked implementation for Wiki. Preserve stable entity IDs, source attribution and separation of operational, historical, proposed and hypothetical data.

## Conditional journeys and petrol station mapping

Follow the intent-aware journey and fuel-station requirements in docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md, docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md and docs/MAP_SPECIFICATION.md.

Navigation must support saved journey variants with ordered intermediate stops and conditional use, such as a school drop-off on days when a passenger travels with the driver. Automatic pattern suggestions require separate explicit consent and user confirmation. Never infer passenger identity from sensitive signals or silently alter mandatory stops.

Treat petrol stations as structured destinations. Use the confirmed vehicle profile to recommend compatible fuel products. Map individual pumps, nozzle/product assignments and internal forecourt circulation only when supported by verified evidence. Show station-specific prices with source and freshness. Never invent pump occupancy, fuel availability or prices. Only provide turn-by-turn guidance to an individual pump area when its position, product compatibility and internal access route are verified.

## Multilingual navigation voice packs

Follow the multilingual voice guidance requirements in docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md. Initial language scope: European Portuguese, English, Italian, Spanish, Brazilian Portuguese, Catalan, French and Indonesian. Label English simply as English, without assigning a national variety. Document the speaker's individual accent as pronunciation metadata. The project owner can record original voice-over assets for all eight languages. Keep each language/locale as a separate versioned pack with approved scripts, terminology, pronunciation notes, recording metadata, licence and QA history. Keep pt-PT and pt-BR distinct. Use recordings for stable phrases and controlled dynamic speech for changing navigation data. Never silently switch language or dialect. Do not clone the speaker's voice, generate synthetic replicas or send recordings to external voice services without separate explicit approval and appropriate consent/licensing. Require language review and in-vehicle intelligibility testing before release.

## Navigation voice personalities and local narration

Follow the voice personality requirements in docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md. Keep personality separate from language, speaker and interface language. Planned modes include professional, casual, playful, friendly, minimal, enthusiastic, local and custom. Do not finalise mode names or defaults without project-owner approval.

Playful voice lines may include jokes, puns and cultural references, but every line needs approved alternatives, including plain instructions. Implement phrase rotation, cooldowns and repetition limits. Humour must never change navigation meaning, delay safety alerts, distract during complex manoeuvres or encourage unsafe behaviour. Provide user controls to disable humour and local content.

City greetings and short local facts are optional. Source and review every fact, distinguish documented history from folklore, and suppress optional narration when driver workload is high. Never invent local facts or use unreviewed translations and jokes. Keep route instructions structured and factual, with personality affecting delivery only. Obtain project-owner approval for the initial mode catalogue, scripts, content rules and defaults before implementation or recording.

## Expanded Navigation scope and Student Mode

Before any work on advanced navigation, read sections 11–14 of docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md. These sections define intelligent lane guidance, roundabout guidance, 3D junction previews, road-sign matching, complex-road warnings, route preference profiles, scenic and weather-aware routing, stop optimisation, destination/indoor/parking arrival guidance, driving awareness, pre-departure journey risk summaries, rest-stop suggestions, connection protection, multimodal improvements, accessibility profiles, community reporting, shared routes and travel experience modes.

Plan CMR Journey Intelligence as a unified journey evaluation and monitoring capability. It must explain route changes and time/cost trade-offs, expose source freshness and uncertainty, preserve user control and never invent certainty or silently change mandatory stops.

### Student Mode requirements

Student Mode has two distinct configurations:
- School: public transport is the default. Offer car journeys only when realistic and appropriate, such as confirmed parent/guardian drop-off or collection. Never assume the student drives or has vehicle access.
- University: public transport and car are both first-class choices. Include fuller car planning for confirmed vehicle access, fuel/energy, tolls, campus parking and permits, entrances, drop-off points and walking routes to buildings. Never assume car ownership.

Both configurations support schedules, weekdays, term dates, holidays, variable timetables, arrival deadlines, departure buffers, recurring journey variants, intermediate stops, walking connections, fare rules and verified student discounts. Distinguish official calendar/operator data from user-entered schedules. Recalculate disrupted and missed connections and compare modes by time, cost, reliability, accessibility and walking distance.

Do not infer age, enrolment, vehicle ownership, passenger identity or discount eligibility. Provide manual setup and controls to edit, pause and delete schedules. Automatic pattern detection requires separate opt-in. Do not enable continuous background tracking by default. Protect school locations, student routines and live location, especially for minors.

All these requirements remain concept-stage. Do not implement them or connect production services without the required feature-level specifications, privacy/safety review and project-owner approval.

## Additional CMR ecosystem capabilities

Before work on these capabilities, read the corresponding sections 15–21 of docs/NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md.

- Journey Simulator: keep hypothetical scenarios separate from live operational data. Expose assumptions, timestamps and uncertainty.
- Infrastructure Monitor: distinguish official inspections and published assessments from field observations and community reports. Never infer structural safety or certification.
- Travel Memory: private by default. Manual logging must work without background tracking. Automatic recording requires separate consent, retention limits and deletion/export controls. Never publish personal history automatically.
- Open Ecosystem: expose only approved and licensed data through documented, versioned APIs, SDKs, map embeds and exports. Require owner approval for terms, quotas, authentication, service commitments and costs.
- Cooperative Mobility: research authorised and authenticated connected-vehicle/V2I/V2N data only. Do not issue vehicle or infrastructure control commands or build autonomous-driving functions.
- Mobility Observatory: use appropriately aggregated data, publish methodology and uncertainty, and prevent re-identification. Never expose individual movement histories.

Do not duplicate existing 3D map infrastructure, source-provenance rules, Journey Intelligence, accessibility routing, community contributions, historical timeline, vehicle energy calculations or What If? scenarios. Reuse those systems and preserve their existing data boundaries. These concepts are approved at concept and requirements level. Implementation still requires separate owner approval and legal, privacy, security, safety, licensing and cost reviews.
## Additional mobility services and transport wallet

Before changing passenger ticketing, bookings, passenger rights, rural/island services, freight routing, mobility hubs, emissions, multi-person coordination, parking/charging reservations, cross-border travel or journey sharing, read `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.

The transport wallet must distinguish a card or digital support from the fare product stored on it. Plan support for Navegante, Andante, CP cards/passes and other regional/operator products, but never assume interoperability. Check coverage by operator, mode, zones, route, date, passenger category, validity, transfer rules and supplements. Account for existing passes before recommending purchases. Do not claim physical-card reading, emulation, validation or top-up without authorised technical access. Keep QR/barcode credentials secure and respect operator terms.

Booking, ticket purchase, payment, refunds, reservations, passenger-rights claim submission, account linking and live location sharing require explicit approval, authorised integrations and appropriate legal, security and privacy review. The new capabilities extend existing fare comparison, Student Mode, shared route planning, parking, public transport and disruption intelligence. Do not duplicate those systems. All are approved at concept and requirements level. Implementation and integrations require separate approval and review.
## Further passenger, specialist vehicle and operations capabilities

Before working on airport/port journeys, passenger comfort, stop quality, end-to-end accessibility assurance, roadside assistance, specialist private vehicles, advanced EV intelligence, kerbside rules, event mobility, network operations, urban essential-services access, emergency support, roadside services directories or public transport reliability analysis, read `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.

Reuse existing booking, mobility hub, indoor map, occupancy, accessibility, vehicle, EV cost, charging reservation, parking, disruption, map POI and Mobility Observatory capabilities. Do not create duplicate systems or new top-level products. Infrastructure Lifecycle extends Infrastructure Monitor. Public Transport Reliability Observatory belongs within Mobility Observatory. The Urban Mobility and Essential-Services Explorer is a traveller-facing view over shared routing and geography.

Keep passenger comfort and live occupancy dependent on authorised, fresh sources. Never infer a free seat, charger, parking bay, gate or service availability. End-to-end accessibility must identify unknown or broken links and must not guarantee the full journey when any required segment is unverified. Specialist vehicle routing requires confirmed dimensions and jurisdiction-specific restrictions. Emergency Mode must not replace emergency services, automatically dispatch help without authority or delay an emergency call.

Network Operations Intelligence is restricted to authorised partners, with roles, audit logs and separation of public and sensitive operational data. Do not control signals, barriers, vehicles or infrastructure. All capabilities remain concept-stage and require explicit project-owner approval, source/licence checks, privacy, security, safety, legal and cost review.

## Independent CMR Maps architecture

CMR Maps is an independent implementation based on MapLibre, the CMR Data Foundation and a separately validated geographic data pipeline. It does not port the Flags Revamp renderer and does not wait for FR map completion. Do not create a temporary map engine that must later be discarded. Map implementation still requires explicit project-owner approval of its milestone scope, sources, licences, architecture and acceptance criteria.

FR remains a separate project. CMR may selectively reuse original source datasets, administrative boundaries, identifiers, research and interaction ideas after checking provenance, source edition, licence, positional accuracy, coordinate reference system, transformations and suitability. Never use FR's simplified, joined, cut or presentation-displaced geometry as authoritative road, routing or measurement data. Prefer importing suitable original source data directly.

Keep CMR Wiki map-independent. It must provide useful sourced articles, structured records, tables and basic locator maps without requiring CMR Maps. Establish canonical entity identifiers, relationships, temporal states, geometry standards and evidence provenance before production data modelling. CMR Navigation follows validated CMR map topology and adequate operational data.

## Technology baseline

Read `docs/TECHNOLOGY_STACK_AND_FRAMEWORKS.md` and follow its recommended planning baseline. Do not introduce additional core languages or frameworks without evidence and an architecture decision record. Do not introduce Rust before a measured performance or native-integration need. Do not select a routing engine or vector-tile server without comparative proofs of concept.

## Advanced mobility systems

Read the Advanced Mobility Systems specification before proposing work on the Mobility Digital Twin, Network Change Intelligence, Climate and Network Resilience Atlas, Road Safety Observatory, Field Survey and Evidence Studio, Infrastructure Carbon and Circularity Ledger or Federated Mobility Data Exchange.

These capabilities extend existing CMR products. Reuse shared identifiers, evidence, temporal history, geometry and validation. A digital model or digital shadow must not be described as a live digital twin without validated synchronisation. Automated map change detection creates review candidates and must not silently overwrite verified data. Safety analytics must publish methodology and uncertainty. Field evidence must respect privacy and access restrictions. Federated data access must respect owner permissions and licences. All are approved at concept and requirements level. Implementation and integrations require separate project-owner approval.

## Additional planning and legal intelligence safeguards

Read `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md` before proposing policy simulation, public-works coordination, road-design review, emergency evacuation planning, legal road-rule intelligence, infrastructure project monitoring, public consultation, mobility dependency analysis, infrastructure design archives or data-quality monitoring.

Reuse existing Journey Simulator, Mobility Observatory, Network Operations Intelligence, Emergency Mode, Climate and Network Resilience Atlas, What If?, Those Old Times, Infrastructure Lifecycle and CMR Data Foundation. Do not create duplicate products, maps or simulation engines. Legal rules require exact jurisdiction, authoritative source, effective dates, exceptions and qualified review where ambiguous. Automated design checks are not certification. Evacuation analysis must not replace civil-protection instructions. Public consultation comments are not official submissions unless receipt is confirmed. Data-quality checks create review tasks and must not silently alter verified records. All are approved concepts at concept and requirements level. Implementation requires explicit project-owner approval and relevant legal, safety, privacy, licence, security and cost review.

## Additional planning, legal and data-quality capabilities

Read the corresponding sections 27–36 in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md` before proposing work on Mobility Policy Simulator, Public Works Coordination, Road Design Review, Emergency and Evacuation Planner, Legal Road Rules Intelligence, Infrastructure Project Observatory, Community Planning and Public Consultation, Mobility Dependency Analysis, Infrastructure Design Archive or Mobility Data Quality Observatory. These are extensions of existing CMR systems, not new top-level products. Preserve the boundaries and safeguards in that specification. Do not treat this summary as implementation approval.
## Mobility accounts, credentials, permits and vehicle access

Before changing toll products, Via Verde, ViaCard, parking permits, municipal access, low-emission zones, charging cards, fuel accounts, transport cards or vehicle documents, read section 37 of docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md, plus docs/JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md, docs/PARKING_SPECIFICATION.md and docs/DATA_STANDARDS.md.

Keep Via Verde and ViaCard separate. ViaCard is a Lusoponte bridge discount/prepaid product for the 25 de Abril and Vasco da Gama bridges. It is not a national motorway toll identifier. Via Verde service coverage depends on the current subscription. Distinguish CTT prepaid Via Verde, TollCard, EasyToll, visitor products and recognised interoperable/EETS devices by registration plate, country, road network, validity, activation, fees and exclusions.

For Lisbon, distinguish ZER circulation rules from EMEL parking and controlled-area permits. Dístico de Residente, Dístico Verde and historic-area/ZAAC access credentials have different eligibility and legal effects. Dístico Verde is an electric-vehicle parking entitlement, not a petrol-car permit or a ZER exemption. Use the exact Euro emissions class and current official municipal rules. Never infer legal access from fuel type, vehicle age, a parking permit or a payment account.

Use a shared credential model. Separate account, credential, service product, payment method, vehicle association and legal permit. Check the exact geographic, operator, service, vehicle-class, date and time scope. Mark unknown compatibility as unknown. Do not claim provider integrations, balances, purchases, renewals, card reading, emulation or validation without authorised technical access and explicit project-owner approval.

## Aviation and aerodrome coverage

Treat CMR as a multimodal infrastructure and mobility platform. Roads remain central, but all relevant specifications must account for rail, public transport, aviation, maritime and ferry services, walking, cycling, micromobility, freight, parking, accessibility and connected places. Read `docs/AVIATION_COVERAGE_PLAN.md` for the Portuguese aviation inventory and section 38 of `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md` for canonical aviation requirements before changing aviation or airport functionality. Reuse the shared aviation facility entities, Airport and Port Companion, Maps, Wiki, Navigation, booking, disruption, accessibility, parking, historical and What If? systems. Cover airports, civil aerodromes, regional airfields, heliports and other recognised facilities without implying public access or landing permission. Keep passenger flight legs separate from road-network edges. CMR is not a pilot navigation, flight-planning, ATC or aircraft safety system. Use authorised sources and respect AIP/chart licences, security restrictions, data freshness and project-owner approval gates.
