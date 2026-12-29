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

The planned start of active CMR project work is **1 January 2027 at 13:00 WET (Europe/Lisbon)**. This is the planning baseline for the accelerated estimates below. The schedule uses parallel workstreams and shorter review cycles where dependencies permit.

The accelerated estimates use the demonstrated delivery pace across Coiman IDE, CM Language, Flags Revamp, Vianum, Workstation 2006 and ETS2 Portugal Reconstruction. Recent evidence includes 100 Coiman IDE commits across 11–26 December 2026, 100 CM commits across 20–26 December, 100 Flags Revamp commits across 26–27 December, and 13 Workstation 2006 commits across 5–6 December. These projects show that concentrated, AI-assisted development sessions can produce substantial progress across several days. Commit volume is not a measure of working hours or completed product quality. The user remains responsible for architecture, implementation decisions, review, testing and maintenance. CMR planning therefore assumes a high-intensity but variable solo-led schedule, with work concentrated across available days and constrained by weekly development-tool capacity. It does not assume full-time employment or a fixed number of hours per week. CMR's geographic data acquisition, source licensing, topology validation, legal modelling, regional coverage and navigation safety work remain separate critical paths and cannot be compressed solely on the basis of software-feature velocity.

| Product or milestone | Indicative window | Expected scope |
|---|---|---|
| First active development cycle | January–February 2027 | Establish the working implementation plan, validate the shared data foundation, confirm the first bounded Wiki scope, and resolve the first implementation decisions. |
| CMR Wiki internal alpha | February–March 2027 | Core article, source, search and editorial workflows using a small, reviewed dataset. |
| CMR Wiki limited pilot | April–May 2027 | A controlled Portugal pilot with explicit geographic and content coverage. |
| First public CMR beta | July–September 2027 | Most likely a Wiki-led release, with clearly stated coverage and limitations. Other products are not prerequisites. |
| CMR Wiki stable release | Q2–Q3 2028 | Only after editorial governance, source quality, correction workflows, accessibility and operational requirements pass. |
| CMR Maps internal alpha | Q4 2027–Q1 2028 | Map rendering, core geographic pipelines and a bounded test area, after the separate implementation gate is approved. |
| CMR Maps regional beta | Q4 2028–Q1 2029 | Validated regional coverage, expanding by area and data domain. |
| CMR Maps stable release | Q4 2029–Q2 2030 | A dependable map product with published coverage metrics. National completeness is not implied. |
| CMR Navigation internal alpha | Q1–Q2 2029 | Routing and navigation simulations over validated networks, initially limited to suitable areas and modes. |
| CMR Navigation closed beta | Q4 2029–Q1 2030 | Controlled real-world testing only after topology, legal restrictions, operational data and safety gates pass. |
| CMR Navigation public beta | H2 2030 | Wider access only for regions, modes and journeys that meet the stricter acceptance criteria. |
| Mature integrated Portugal platform | H2 2029–2030 | Progressive integration of Wiki, Maps, Navigation and shared capabilities. Coverage and maturity will vary by product and region. |

These accelerated windows are deliberately independent. Other content-led experiences may progress when their source and editorial requirements are ready; they do not need to wait for Navigation. Set their release timing when their first bounded scopes and acceptance criteria are defined.

The first useful public CMR release is therefore estimated for **Q3 2027**. A meaningful multi-product Portugal platform is estimated for **H2 2029–2030**. These are planning estimates, not promises. Data licences, external provider access, geographic validation, available development time, platform approval and safety reviews may move any window.

Do not turn an estimated window into a release deadline. Reassess the estimates at each monthly planning milestone and whenever scope, dependencies or available development capacity changes. Beta stages and stable releases still require the acceptance criteria and explicit approvals defined in this roadmap and `docs/MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md`.

## Detailed dated delivery plan

The 100 parent milestones in this summary are decomposed into **1,000 individually numbered sub-milestones** in [the detailed milestone register](DETAILED_MILESTONE_REGISTER.md). The companion register assigns each sub-milestone a parent ID, inherited target window, workstream, actionable task and completion evidence. Use the register for execution tracking and this roadmap for strategic sequencing, release forecasts and approval gates.

This section turns the strategic phases into a working sequence of reviewable milestones. It is intentionally more detailed than the release summary above. Dates are ambitious planning windows based on a project start of 1 January 2027 at 13:00 WET and the demonstrated project delivery pace. They must be revised when actual capacity, research findings, source access, implementation approval or test results differ from the assumptions.

Milestone IDs are stable references and do not encode the revised target year. A milestone means that its stated evidence or deliverable is ready for review. It does not automatically mean that implementation, data acquisition, external integration, public testing or release is authorised. Work may be moved, split, repeated or dropped through an owner-reviewed roadmap update. Where a month is shown, use the final week as the review point rather than treating it as a guaranteed completion date.

### 2027 — Establish foundations and launch the first bounded Wiki beta

| ID | Target window | Workstream | Milestone and expected evidence |
|---|---|---|---|
| 27-01 | 1 Jan 2027, 13:00 WET | Project governance | Start active project work. Confirm the working repository, project board, decision log, risk register and first-quarter priorities. |
| 27-02 | January 2027 | Scope and governance | Reconcile the four product areas and shared platform foundations, current specifications and approval boundaries. Record unresolved product-boundary decisions. |
| 27-03 | January 2027 | Planning | Break the first quarter into small tasks. Establish a monthly review record and a baseline estimate register. |
| 27-04 | January 2027 | Data foundation | Review canonical entity types, identifiers, relationships, provenance, temporal validity and geometry requirements. Produce a gap list rather than duplicating existing specifications. |
| 27-05 | January 2027 | Data governance | Define the first source evaluation template: publisher, authority, licence, coverage, update frequency, format, quality and permitted use. |
| 27-06 | January–February 2027 | Architecture | Review the approved technology baseline and identify decisions that still need prototypes or architecture decision records. |
| 27-07 | February 2027 | Data foundation | Define a small canonical data slice for the first Wiki pilot, including entities, references, revisions and correction states. |
| 27-08 | February 2027 | Wiki | Define the first article families, article relationships, source display and editorial review workflow. |
| 27-09 | February 2027 | Quality | Define minimum automated checks for schema validity, broken references, duplicate identifiers, missing provenance and invalid dates. |
| 27-10 | February 2027 | Architecture | Review the first architecture decisions and record accepted alternatives, unresolved risks and validation tasks. |
| 27-11 | March 2027 | Wiki | Approve a bounded pilot content scope, chosen for source quality and manageable review effort rather than nominal national completeness. |
| 27-12 | March 2027 | Release planning | Complete the first-quarter review. Re-estimate Wiki alpha, Maps research and shared-foundation work from actual progress. |
| 27-13 | March 2027 | Wiki | Prototype article rendering, navigation, references, revision history and correction states. |
| 27-14 | March 2027 | Search | Define and test the first Wiki search experience against the approved article and entity types. |
| 27-15 | March 2027 | Data ingestion | Prototype a repeatable import and validation path for one authorised source. Retain source and transformation provenance. |
| 27-16 | April 2027 | Wiki | Implement or refine the bounded article workflow after explicit implementation approval. |
| 27-17 | April 2027 | Accessibility | Test article reading, navigation, search and correction flows with keyboard, screen reader and text scaling. |
| 27-18 | April 2027 | Security and privacy | Review the pilot's data flows, account assumptions, public contribution boundaries and abuse risks. |
| 27-19 | April 2027 | Wiki alpha | Run an internal alpha review using a small reviewed dataset. Record functional defects, content defects and missing workflows separately. |
| 27-20 | May 2027 | Wiki alpha | Confirm whether the Wiki alpha gate is met. If not, carry forward blocking work and revise the pilot window. |
| 27-21 | May 2027 | Wiki pilot | Prepare a limited pilot plan with participant scope, content scope, geographic boundaries, feedback route and rollback plan. |
| 27-22 | May 2027 | Portugal coverage | Establish the initial coverage matrix by municipality, parish, settlement and content domain. Include mainland, Azores and Madeira as separate coverage dimensions. |
| 27-23 | June 2027 | Wiki pilot | Run the limited pilot only after explicit approval. Track source corrections, usability findings, reliability and support effort. |
| 27-24 | June 2027 | Editorial governance | Review contributor permissions, moderation, correction handling, source disputes and revision auditability. |
| 27-25 | June 2027 | Wiki pilot | Close or extend the pilot based on evidence. Publish an internal findings report and prioritised remediation list. |
| 27-26 | June 2027 | Maps research | Complete a source and licence shortlist for a representative Portuguese mapping test area. No production import is implied. |
| 27-27 | July 2027 | Wiki beta readiness | Review public-beta scope, support arrangements, accessibility, privacy, security, source rights, backups and rollback. |
| 27-28 | July 2027 | Maps architecture | Prepare a CMR Maps architecture validation plan covering MapLibre, PostGIS, ingestion, tile lifecycle, rendering and offline behaviour. |
| 27-29 | August 2027 | Wiki release | Decide whether the Wiki is ready for a first public beta. If gates pass and approval is granted, publish a bounded beta with explicit coverage. |
| 27-30 | August 2027 | Wiki release | Publish version notes, known limitations, source coverage, correction process and feedback channel for any approved beta. |
| 27-31 | September 2027 | Annual review | Review the first year's delivery, actual available development time, source reliability, costs, unresolved risks and 2028 estimates. |
| 27-32 | September 2027 | Maps gate | Decide whether the Maps implementation gate has enough evidence for a bounded prototype in 2028. This is a separate approval decision. |

### 2027–2028 — Mature Wiki and bring Maps into regional testing

| ID | Target window | Workstream | Milestone and expected evidence |
|---|---|---|---|
| 28-01 | Q3 2027 | Wiki | Address public-beta findings, improve source correction and moderation workflows, and publish incremental validated updates where appropriate. |
| 28-02 | Q3 2027 | Coverage | Add coverage reporting by geography, entity family, source freshness and verification state. |
| 28-03 | Q3 2027 | Data foundation | Validate versioning and change handling for boundaries, roads, facilities and other time-dependent entities. |
| 28-04 | Q3 2027 | Maps | Complete the Maps architecture and data-source review, including FR reuse checks and representative benchmarks. |
| 28-05 | Q3 2027 | Release review | Reassess the Wiki stable-release window using editorial quality, operational workload and coverage evidence. |
| 28-06 | Q4 2027 | Wiki | Expand article coverage to additional municipalities and parishes where reliable sources and review capacity exist. |
| 28-07 | Q4 2027 | Wiki | Improve multilingual structure and PT-PT editorial consistency without weakening source attribution. |
| 28-08 | Q4 2027 | Maps | If separately approved, build a non-production map prototype for a bounded test area using authorised data. |
| 28-09 | Q4 2027 | Maps | Validate PostGIS schema, geometry ingestion, coordinate reference handling, topology checks and MapLibre rendering. |
| 28-10 | Q4 2027 | Maps | Test the approved light and dark map themes, including OLED/AMOLED and LCD displays, contrast and semantic layer distinctions. |
| 28-11 | Q4 2027 | Offline | Prototype offline map packaging and measure storage, update and recovery behaviour for the test area. |
| 28-12 | Q4 2027 | Quality | Define measurable map accuracy, topology, rendering, performance and offline acceptance thresholds. |
| 28-13 | Q1 2028 | Wiki | Expand content and correction workflows based on measured source and editorial capacity. |
| 28-14 | Q1 2028 | Maps | Validate road and pedestrian connectivity, grade separation, access restrictions and temporal changes in the prototype area. |
| 28-15 | Q1 2028 | Maps | Test search-to-map and Wiki-to-map entity linking, including missing and ambiguous geometry. |
| 28-16 | Q1 2028 | Maps | Complete a controlled internal alpha review if the prototype meets its internal test criteria. |
| 28-17 | Q1 2028 | Public transport | Complete the operator capability register for the first priority operators, recording static and real-time data availability separately. |
| 28-18 | Q1 2028 | Mobility data | Validate timetable, prediction, disruption, fare and accessibility data models against available authorised samples. |
| 28-19 | Q2 2028 | Wiki | Conduct a stable-release readiness review. Stable release remains conditional on all Wiki gates and owner approval. |
| 28-20 | Q2 2028 | Maps | Decide whether the map prototype is ready for a bounded regional pilot in 2029. |
| 28-21 | Q2 2028 | Portugal coverage | Publish an internal coverage gap assessment across mainland, Azores and Madeira, identifying domain and source limitations. |
| 28-22 | Q2 2028 | Navigation research | Define routing engine evaluation criteria and representative test journeys. Do not start operational navigation without validated topology. |
| 28-23 | Q2 2028 | Annual review | Re-estimate the 2028–2029 Maps and Navigation milestones from prototype evidence, not from the original calendar alone. |

### 2028–2029 — Expand Maps and validate Navigation

| ID | Target window | Workstream | Milestone and expected evidence |
|---|---|---|---|
| 29-01 | Q3 2028 | Maps | Prepare the first regional beta scope, including supported layers, excluded areas, known geometry gaps and update policy. |
| 29-02 | Q3 2028 | Maps | Validate the regional data pipeline from source acquisition through review, tile publication and rollback. |
| 29-03 | Q3 2028 | Maps | Run performance and resilience tests on dense urban, rural, coastal and island samples. |
| 29-04 | Q3 2028 | Navigation | Benchmark candidate routing engines using the same representative network and route test cases. |
| 29-05 | Q3 2028 | Navigation | Define road access, vehicle restriction, toll, turn, direction and route feasibility test suites. |
| 29-06 | Q4 2028 | Maps | Begin a limited regional pilot only after explicit approval and all map pilot gates pass. |
| 29-07 | Q4 2028 | Maps | Collect and resolve pilot reports, geometry defects, rendering issues and data freshness problems. |
| 29-08 | Q4 2028 | Navigation | Build routing simulations over validated network subsets, using synthetic or approved reference journeys. |
| 29-09 | Q4 2028 | Navigation | Validate route feasibility before optimisation, including restrictions, vehicle profiles, toll rules and access windows. |
| 29-10 | Q4 2028 | Data operations | Establish repeatable update, rollback, provenance and stale-data handling for regional map datasets. |
| 29-11 | Q1 2029 | Maps | Consider regional beta expansion to additional areas only where the same quality gates pass. |
| 29-12 | Q1 2029 | Navigation | Test junction complexity, roundabouts, motorway interchanges, lane guidance availability and map-matching confidence. |
| 29-13 | Q1 2029 | Navigation | Test disruption and rerouting simulations, including closures, diversions, stale traffic and unavailable feeds. |
| 29-14 | Q1 2029 | Navigation | Validate toll and journey-cost calculations against dated legal rules and vehicle classes. |
| 29-15 | Q2 2029 | Maps | Conduct a regional beta quality review and publish accurate coverage and limitation reporting. |
| 29-16 | Q2 2029 | Navigation | Decide whether a restricted internal navigation alpha is justified by topology, legal data and simulation results. |
| 29-17 | Q2 2029 | Wiki | Review national content coverage, editorial backlog and source sustainability. |
| 29-18 | Q2 2029 | Integration | Validate cross-links between Wiki entities, map features, saved places and route destinations. |
| 29-19 | Q2 2029 | Annual review | Reassess stable-release and public-beta estimates. Record which regions, modes and capabilities remain excluded. |

### 2029–2030 — Mature core products and expand controlled Navigation testing

| ID | Target window | Workstream | Milestone and expected evidence |
|---|---|---|---|
| 30-01 | Q3 2029 | Maps | Expand validated regional coverage and improve update automation without weakening review controls. |
| 30-02 | Q3 2029 | Maps | Complete a stable-release assessment for the supported map scope. A national-complete claim is prohibited unless coverage evidence supports it. |
| 30-03 | Q3 2029 | Navigation | Complete the first full navigation simulation suite for the supported road network and vehicle profiles. |
| 30-04 | Q3 2029 | Navigation | Validate offline navigation, GPS degradation, map-matching recovery and route recalculation behaviour. |
| 30-05 | Q4 2029 | Navigation | Complete driver interaction, audio arbitration, accessibility and parked-versus-driving mode reviews. |
| 30-06 | Q4 2029 | Navigation | Validate traffic, closures, roadworks, weather and public transport feeds for source authority, freshness and operational status. |
| 30-07 | Q4 2029 | Navigation | Complete independent safety and legal review of the proposed closed-beta scope. |
| 30-08 | Q4 2029 | Navigation | Decide whether to begin a controlled closed beta. No real-world testing starts without explicit approval and safety gates. |
| 30-09 | Q1 2030 | Navigation | If approved, run a small closed beta restricted to validated routes, modes, vehicle profiles and geographic areas. |
| 30-10 | Q1 2030 | Navigation | Monitor route errors, missed manoeuvres, false restrictions, stale data, rerouting behaviour and incident reports. |
| 30-11 | Q1 2030 | Wellbeing | Validate non-clinical Journey Wellbeing features independently of medical-device integrations. |
| 30-12 | Q1 2030 | Health integration | Continue synthetic-data feasibility and platform eligibility work. Live medical integrations remain separately gated. |
| 30-13 | Q2 2030 | Navigation | Review closed-beta evidence and resolve blocking defects before considering wider access. |
| 30-14 | Q2 2030 | Integration | Test Wiki, Maps and Navigation hand-offs, account boundaries, saved places and shared preferences. |
| 30-15 | Q2 2030 | Operations | Review monitoring, incident response, backups, restore, release rollback, support capacity and operating costs. |
| 30-16 | Q2 2030 | Portugal coverage | Publish a product-by-product coverage and maturity report for mainland Portugal, the Azores and Madeira. |
| 30-17 | Q2 2030 | Annual review | Decide whether any product qualifies for stable release or public beta expansion. Record explicit owner decisions. |

### 2030 and later — Consolidation, wider coverage and conditional international work

| ID | Target window | Workstream | Milestone and expected evidence |
|---|---|---|---|
| 31-01 | H2 2030 | Portugal platform | Consolidate the stable capabilities of Wiki and Maps and any Navigation scope that has passed release acceptance. |
| 31-02 | H2 2030 | Portugal coverage | Prioritise remaining regional and island gaps using measured user value, source quality and maintenance cost. |
| 31-03 | H2 2030 | Mobility services | Expand public transport, parking, toll, charging and roadside-service coverage only where authorised data and operational ownership exist. |
| 31-04 | H2 2030 | Advanced systems | Select small, evidence-based pilots from the already documented advanced mobility systems. Each pilot needs a separate scope and approval. |
| 31-05 | H1 2031 | Navigation | Consider public beta expansion only if closed-beta evidence, support capacity, legal review and safety acceptance justify it. |
| 31-06 | H1 2031 | Portugal platform | Review the maturity of the integrated Portugal experience. Do not equate integration with complete geographic or data coverage. |
| 31-07 | H1 2031 | International research | Begin or continue Spain research only after the Portugal review confirms that doing so will not undermine core coverage and maintenance. |
| 31-08 | H1 2031 | International readiness | Establish Spain-specific authorities, source licences, road rules, transport operators, languages and cross-border requirements before any implementation proposal. |
| 31-09 | 2032 onward | International expansion | Evaluate each additional country independently. No country receives a release date until its source, legal, language, data and support requirements are assessed. |

### Recurring monthly and quarterly control points

These controls apply throughout the roadmap and are not separate feature promises:

- **Every month:** review completed work, blocked work, source changes, data freshness, defects, available time, costs, risks and the next month's priorities.
- **Every month during beta:** prepare a beta milestone report. Publish an update only when a useful, validated increment is ready.
- **Every quarter:** review scope, dependencies, geographic coverage, product maturity, quality evidence and the forecast release windows.
- **At each alpha, pilot, beta and stable transition:** record the exact scope, exclusions, evidence, known limitations, rollback plan and owner approval.
- **After a serious incident or material source/licence change:** reassess the affected release scope immediately rather than waiting for the next scheduled review.
- **At each year end:** replace estimates with evidence-based forecasts, preserve missed milestones as historical records and explain any material schedule change.

### Critical path and schedule dependencies

The main critical path is shared data governance and source rights, followed by a bounded Wiki implementation and validation. Maps has a separate path through licensed geographic sources, spatial data modelling, geometry validation and map rendering. Navigation depends on validated routable topology, legal restrictions, operational data and safety evidence. The three paths can overlap, but a downstream product cannot claim readiness while a required upstream gate remains open.

The accelerated dates assume sustained but variable high-intensity solo development, continued access to development tools within their weekly usage limits, no major licensing dispute, and access to suitable public or authorised data. They do not assume full-time availability or a team of specialists. The forecast must be recalibrated monthly against actual available time, tool capacity, source access and review workload. The quality gates must not be reduced to preserve dates.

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
