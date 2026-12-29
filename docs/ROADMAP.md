# Provisional Roadmap

**Planning document only. Active project work is scheduled to begin on 1 January 2027 at 13:00 WET (Europe/Lisbon). The indicative release windows below are estimates, not delivery commitments. Major phase transitions and releases require project-owner approval.**

## Development strategy

CMR Wiki, the shared data foundation and CMR Maps can be developed on their own schedules. CMR Maps will be an independent implementation using MapLibre and CMR-owned geographic data pipelines, not a port of the Flags Revamp renderer. FR completion is not a dependency. Selected FR source datasets and techniques may be reused after provenance, licensing, accuracy and suitability checks.

## Progressive product releases and beta programme

CMR should be released incrementally rather than waiting for every product, feature and Portuguese region to be complete. Each product may enter testing and beta independently when its own acceptance criteria and shared foundation gates are met. A beta release is a bounded, usable product increment, not a claim of complete national coverage.

Use the following progression where appropriate:

1. **Internal alpha:** validate core workflows with synthetic or approved test data, automated tests and controlled internal use.
2. **Limited pilot:** invite a small, defined group to test a specific product, capability or geographic area. State the scope, known limitations and feedback channel.
3. **Closed beta:** expand access after pilot findings have been addressed and the relevant beta acceptance criteria pass.
4. **Public beta:** make a clearly labelled beta available to a wider audience when operational, privacy, security, accessibility, data-quality and support requirements are met.
5. **Progressive coverage and maturity:** expand geographic coverage, data domains, platforms and capabilities in reviewed increments. Publish coverage gaps and feature maturity accurately.
6. **Stable release:** remove the beta label only after the product-specific release acceptance criteria, operational readiness and explicit owner approval are satisfied.

CMR Wiki, CMR Maps and CMR Navigation must have independent release tracks. A Wiki beta may precede a complete map. A Maps beta may cover selected areas before national coverage is achieved. Navigation must remain limited to regions, modes and journeys that pass its stricter topology, legal, operational-data and safety requirements. Do not expose unsupported areas or modes as if they were operational.

The initial geographic objective remains Portugal: mainland Portugal, the nine islands of the Azores, Madeira and Porto Santo. Release coverage may grow region by region and domain by domain. A national release label must not imply complete coverage. Show the actual available geography, data domains, freshness and known gaps.

### Beta release cadence

Use a **monthly beta milestone** as the default planning and review rhythm. Each milestone should identify the changes, resolved issues, known limitations, coverage changes and next validation priorities. This is a coordination target, not a promise that every product must publish a new build every month.

Publish smaller updates between milestones when they are ready and have passed the relevant checks. Release critical security fixes, serious defects, verified safety-related data corrections and urgent operational corrections without waiting for the monthly milestone. Do not release unfinished changes merely to maintain a weekly schedule.

Keep release notes and version history for every published beta update. Where products have different readiness levels, publish them independently rather than holding one product back for another.

### Project start and indicative release timeline

The planned start of active CMR project work is **1 January 2027 at 13:00 WET (Europe/Lisbon)**. This is the planning baseline for the estimates below.

The estimates use the development pace demonstrated by Coiman IDE as evidence that an initial useful CMR increment need not wait until 2029. They do not assume that CMR's geographic data acquisition, source licensing, topology validation, legal modelling, regional coverage and navigation safety work can progress at the same speed as IDE features.

| Product or milestone | Indicative window | Expected scope |
|---|---|---|
| First active development cycle | January–March 2027 | Establish the working implementation plan, validate the shared data foundation, confirm the first bounded Wiki scope, and resolve the first implementation decisions. |
| CMR Wiki internal alpha | Q2 2027 | Core article, source, search and editorial workflows using a small, reviewed dataset. |
| CMR Wiki limited pilot | Q3 2027 | A controlled Portugal pilot with explicit geographic and content coverage. |
| First public CMR beta | Q4 2027–H1 2028 | Most likely a Wiki-led release, with clearly stated coverage and limitations. Other products are not prerequisites. |
| CMR Wiki stable release | H2 2028–2029 | Only after editorial governance, source quality, correction workflows, accessibility and operational requirements pass. |
| CMR Maps internal alpha | H2 2027–H1 2028 | Map rendering, core geographic pipelines and a bounded test area, after the separate implementation gate is approved. |
| CMR Maps regional beta | H2 2028–2029 | Validated regional coverage, expanding by area and data domain. |
| CMR Maps stable release | 2029–2030 | A dependable map product with published coverage metrics. National completeness is not implied. |
| CMR Navigation internal alpha | 2028–2029 | Routing and navigation simulations over validated networks, initially limited to suitable areas and modes. |
| CMR Navigation closed beta | 2029–2030 | Controlled real-world testing only after topology, legal restrictions, operational data and safety gates pass. |
| CMR Navigation public beta | 2030 or later | Wider access only for regions, modes and journeys that meet the stricter acceptance criteria. |
| Mature integrated Portugal platform | 2029–2030 or later | Progressive integration of Wiki, Maps, Navigation and shared capabilities. Coverage and maturity will vary by product and region. |

These windows are deliberately independent. CMR What If? and CMR Those Old Times may progress as content-led experiences when their source and editorial requirements are ready; they do not need to wait for Navigation. Their release timing should be set when their first bounded scopes and acceptance criteria are defined.

The first useful public CMR release is therefore estimated for **late 2027 to the first half of 2028**. A meaningful multi-product Portugal platform is estimated for **2029–2030 or later**. These are planning estimates, not promises. Data licences, external provider access, geographic validation, available development time, platform approval and safety reviews may move any window.

Do not turn an estimated window into a release deadline. Reassess the estimates at each monthly planning milestone and whenever scope, dependencies or available development capacity changes. Beta stages and stable releases still require the acceptance criteria and explicit approvals defined in this roadmap and `docs/MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md`.

## Phase 0 — Governance and shared data foundation

- Confirm the five-product portfolio, initial Portugal scope and project status.
- Review the CMR Data Foundation specification.
- Define canonical entity identifiers, relationships, temporal states, evidence and geometry requirements for transport, places, public services, land use, environment, hazards and other approved territorial domains.
- Establish source, licence, privacy, security and data-quality policies.
- Define the cross-sector coverage matrix and safe public-data boundaries in the Territorial Context and Essential Services specification.
- Apply the selected baseline stack in the Platform Architecture and API Contracts specification. Validate component choices through benchmarks and architecture decision records.
- Define approval gates, review responsibilities and contribution workflows.

## Phase 0.5 — Product foundations and release quality

Before expanding implementation scope, complete the cross-product specifications for routing, search, UX, data ingestion, offline operation, accessibility, security, testing, operations and platform architecture. Complete the supporting specifications for Wiki governance, accounts, notifications, localisation, performance, support, MVP acceptance, documentation dependencies, coverage metrics and operational sustainability.

This phase is a documentation, research and decision-readiness phase. It does not authorise implementation. CMR Wiki, the data foundation and CMR Maps have independent development tracks. The selected language, framework and mapping baseline is recorded in the Platform Architecture and API Contracts specification. CMR Maps still requires explicit implementation approval, source and licence review, representative benchmarks and a CMR-specific validation plan. CMR Navigation remains dependent on validated map topology and operational data.

Exit criteria:
- The new specifications have been checked against existing canonical documents.
- Shared requirements have one clear document owner.
- Critical user journeys and release acceptance criteria are measurable.
- Security, privacy, accessibility, offline and operational risks are understood.
- Portugal coverage and cost methodologies are documented.
- The project owner approves any subsequent implementation scope separately.

## Phase 1 — CMR Wiki foundation

- Design Wiki information architecture, article types, navigation and search.
- Define municipality, parish, settlement, building, address, public service, land-use area, natural feature, hazard, road, junction, bridge, tunnel, station, stop, operator, route and infrastructure article templates.
- Link articles to canonical entity identifiers, source evidence and dated facts.
- Build a small, reviewed Portugal pilot using text, tables and basic locator maps where useful.
- Ensure all Wiki content remains usable without CMR Maps.

## Phase 2 — Portugal encyclopaedia coverage

- Cover mainland Portugal, all nine Azores islands and Madeira, including Porto Santo.
- Document all municipalities and parishes, plus cities, towns, villages and settlements.
- Add boundary information, population and area statistics with dates and sources.
- Add public-facing buildings, addresses, healthcare, education, civic services, utilities at safe public levels, environmental context, hazards, land use, employment, industry, agriculture, tourism, culture and public spaces where reliable reusable sources exist.
- Expand road, railway, station, stop, public transport, aviation, maritime, logistics and intermodal infrastructure records.
- Audit coverage by domain and by urban, rural, remote, coastal, mountain and island geography.
- Document closed, abandoned and superseded infrastructure.
- Track missing, disputed, incomplete and outdated information.
- Do not claim full coverage solely because an area has an article.

## Phase 3 — Public transport and mobility data research

- Build an operator-by-operator source and capability matrix.
- Verify official schedules, GTFS, GTFS Realtime, NeTEx, SIRI and APIs where available.
- Research CP, Fertagus, Carris Metropolitana, metro, bus, ferry and island operator information.
- Define timetable, prediction, observation, freshness, fallback, delay and punctuality rules.
- Research fares, passes, tickets, accessibility, booking rules and operator data licences.
- Research cross-sector datasets that affect passenger access, including weather, hazards, public service opening information, public event impacts and relevant utility service notices.
- Obtain permission where licences, live feeds or detailed datasets require it. Obtain approval before automated extraction or production integration.

## Phase 4 — Historical and proposed infrastructure

- Define CMR What If? and CMR Those Old Times article, timeline and data structures.
- Research cancelled, delayed, modified and unbuilt infrastructure.
- Label documented, reconstructed and hypothetical material.
- Research dated historical road and transport networks and their sources.
- Keep historical and hypothetical infrastructure outside operational routing.
- Prepare map-independent articles and timelines; map visualisation can be integrated later.

## Phase 5 — Establish the independent CMR Maps foundation

- Confirm the CMR Maps architecture against the selected TypeScript, Kotlin, Swift, Python, SQL and selective Rust stack.
- Validate MapLibre GL JS for web and desktop, and MapLibre Native for Android and iOS.
- Establish the PostgreSQL/PostGIS spatial schema and canonical geometry interfaces.
- Design CMR-owned geographic ingestion, validation, tile generation, styling, publication and offline-package pipelines.
- Evaluate licensed road-network, administrative-boundary, address, building and place datasets for Portugal.
- Reuse selected FR source data or processing techniques only after provenance, licence, accuracy and fitness-for-purpose checks.
- Benchmark rendering, spatial queries, tile delivery, editing, geometry validation and offline storage using representative Portuguese areas.
- Obtain explicit project-owner approval before production implementation.

## Phase 6 — Build and validate CMR Maps

- Implement the approved CMR Maps foundation using MapLibre and the CMR Data Foundation.
- Build the CMR-owned map layers, styles, feature interactions, search integration and editing workflows.
- Establish the road, pedestrian, cycling and other mode-specific network topology.
- Validate geometry accuracy, grade separation, connectivity, access restrictions, source provenance and temporal states.
- Integrate Wiki entity links and map deep links.
- Add operational, historical and What If? layers with strict separation.
- Validate web, desktop, Android and iOS behaviour, including accessibility, performance and offline operation.
- Do not treat the map as ready for Navigation until its topology and coverage pass acceptance tests.

## Phase 7 — Detailed Portugal mapping and data validation

- Expand roads, carriageways, junctions, ramps, bridges, tunnels, lanes and restrictions.
- Add signs, road markings, crossings, signals, railway features and street-level infrastructure.
- Add station interiors, platforms, pedestrian connections, parking and roadside services.
- Validate road and pedestrian connectivity, levels, direction and mode restrictions.
- Establish change detection, field survey and review workflows.
- Define minimum quality thresholds for each map use case.

## Phase 8 — CMR Navigation research and controlled development

- Evaluate routing engines and define mode-specific network requirements.
- Establish mode-specific data-quality thresholds for routable roads, rail and public transport connections, accessible paths, ferry services and scheduled passenger flights. Keep physical network connectivity separate from timetable-based service connectivity.
- Research live traffic, public transport, disruption, parking, toll, fuel and charging sources.
- Build routing and journey simulation pilots only where network coverage is adequate.
- Integrate live data only after source, licence, privacy, security and operational reviews.
- Validate multimodal transfers, vehicle restrictions, costs and route alternatives.
- Keep uncertain or missing data visible.

## Phase 9 — Advanced mobility systems and analytical capabilities

- Research the Mobility Digital Twin, Network Change Intelligence, Climate and Network Resilience Atlas and Road Safety Observatory.
- Assess Field Survey and Evidence Studio, Infrastructure Carbon and Circularity Ledger and Federated Mobility Data Exchange.
- Evaluate the Mobility Policy Simulator and Mobility Dependency Analysis as extensions of Journey Simulator and Mobility Observatory.
- Research Community Planning and Public Consultation as an extension of existing community contributions and What If? feedback.
- Research Public Works Coordination, Infrastructure Project Observatory and Community Planning using authorised public records and consultation sources.
- Assess Road Design Review and Infrastructure Design Archive with qualified engineering and archival input.
- Establish Legal Road Rules Intelligence with versioned official sources and jurisdiction-specific legal review.
- Develop the Mobility Data Quality Observatory as a governance capability of CMR Data Foundation.
- Research Emergency and Evacuation Planner with competent civil-protection authorities before any operational use.
- Extend analysis to land use, essential services, public utilities at safe levels, environmental exposure, hazards, housing, employment, tourism and regional service gaps.
- Evaluate dependencies across transport, energy, water, communications and essential public services without exposing sensitive network details.
- Start with small, measurable pilots and publish assumptions, uncertainty and data limitations.
- Reuse the shared data foundation and existing product capabilities.
- Obtain separate approval for partner integrations, operational dashboards and sensitive datasets.

## Phase 10 — Spain expansion

- Start after the first Portugal update and review.
- Research Spanish administrative divisions, settlements, road classifications, signage, transport operators, laws and licences.
- Establish official data sources and language policies.
- Preserve cross-border continuity without assuming Portuguese rules apply in Spain.

## Phase 11 — Further international expansion

- Evaluate additional countries individually.
- Add country-specific road classifications, authorities, signage, regulations and transport systems.
- Preserve common data structures while supporting national differences.
- Research local passes, tickets, fares, booking and passenger-rights rules.
- Keep all external integrations, payments, reservations and personal-data features behind explicit approval and appropriate agreements.

## Dependencies and non-negotiable sequencing

- CMR Data Foundation precedes production data modelling across products.
- CMR Wiki and CMR Maps are independent product tracks built on the shared CMR Data Foundation.
- CMR Maps depends on approved data sources, licences, MapLibre platform validation, geographic pipeline readiness and explicit implementation approval. It does not depend on FR completion.
- Detailed routing depends on validated CMR network topology and mode-specific quality thresholds.
- Navigation launch depends on reliable map coverage, routing, operational data and safety review.
- Historical and hypothetical infrastructure must remain separate from operational routing at every stage.

## Aviation data research and integration

Aviation coverage is a cross-cutting research stream within the existing products. Research Portuguese aerodrome and heliport inventories, official aeronautical information, airport operators, passenger flight data, regional and island air links, airport ground access and source licences. This research can proceed independently of CMR Maps implementation. Map use of aviation datasets still requires source, licence, geometry and safety review. Do not begin flight-feed integrations, licensed indoor mapping or operational aviation functions without separate approval and safety review. See section 38 of the Additional Mobility Services specification.

## Whole-network and territorial context coverage

Alongside transport inventories, research public-facing places and the territorial systems that affect access: land use, public buildings, healthcare, education, civic services, utility service context, environment, hazards, economic activity, tourism, housing and public planning. Create a coverage matrix by geography and domain, with explicit source rights, update frequency, completeness and confidence. Prioritise datasets that materially improve Wiki quality, journey planning, essential-service access and resilience. Keep sensitive infrastructure out of public detail. See `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Whole-network, territorial and intermodal coverage

CMR coverage is not limited to road geometry or transport modes. Research and documentation should account for roads, railways, public transport, aviation, ports, ferries, walking, cycling, micromobility, parking and logistics, together with the territorial context: land use, buildings, essential services, utilities at safe public levels, environment, hazards, population, housing, employment, industry, agriculture, tourism, public spaces and planning. Each mode has separate authority, operating rules, geometry, access controls, data quality and implementation gates.

For Portugal, establish linked coverage inventories for transport facilities, services, interchanges, public destinations and relevant territorial datasets across mainland Portugal, the Azores, Madeira and Porto Santo. Use the cross-sector coverage matrix in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Prioritise door-to-door connectivity and essential services, including healthcare, education, employment, tourism, freight and emergency response. Research and documentation can proceed independently of map implementation. CMR Maps follows its own architecture, data-source, licence, validation and project-owner approval gates.

## Environmental and specialist mobility research integration

Integrate the ten recently reviewed research areas into their existing owners rather than creating new standalone systems: air quality, transport noise, pedestrian thermal comfort and shade, drainage and flooding, roadside vegetation, school streets, cycling-network quality, shared micromobility, urban freight consolidation and ferry reliability.

This work belongs within the existing environmental, infrastructure, navigation, public-transport reliability, freight and territorial-context phases. Research and documentation may proceed independently of CMR Maps implementation. Any map integration remains subject to data-foundation, licence, validation and project-owner approval gates. Consult section 22 of the Portugal Territorial Data Inventory for the source register. Do not treat research inclusion as approval for automated collection, paid feeds, partner integration or production deployment.


## Entertainment, culture and audio discovery

Add the entertainment and audio experience as a cross-product capability, not a prerequisite for the core mapping or navigation engine. Early work is limited to the canonical data model, source and rights register, event discovery requirements, provider capability assessment and user-experience design. Later work may add authorised provider hand-off, original or licensed audio guides, radio directories and road-trip experiences after platform, accessibility, privacy and legal validation.

Prioritise Portuguese event and cultural coverage using sources with clear reuse terms. Validate source coverage across mainland Portugal, the Azores and Madeira. Do not assume a national feed is complete. Streaming playback, paid provider APIs, content hosting, public performance, offline distribution and ticket transactions remain separate approval gates. Navigation safety and vehicle-platform restrictions apply throughout.

## Journey wellbeing and health integration

Add Journey Wellbeing as a cross-product capability spanning rest and fatigue preferences, passenger comfort, sensory accessibility, entertainment, attention management and journey continuity. Use `docs/JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md` as its canonical owner.

Add Health and Medical Device Integration as a separate cross-product capability for authorised health data, chronic-condition support, medical-device notifications, medication organisation, mental wellbeing and the Driver Health Audio Bridge. Use `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md` as its canonical owner.

These capabilities may be researched and designed alongside the existing products. Initial technical feasibility should use synthetic health data and validate the audio bridge before any live medical-device integration. Manufacturer access, platform eligibility, privacy, security, accessibility, clinical and regulatory reviews are prerequisites for higher-risk work. Concept approval does not authorise production integrations, background collection or release.
