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

The strategic release forecasts, sequencing, critical path and recurring review controls are owned by this roadmap. The 100 parent milestones are maintained in seven period-specific indexes under [the detailed milestone register](DETAILED_MILESTONE_REGISTER.md). Each period index owns its parent IDs, target windows, workstreams and expected outcomes, and links directly to the relevant task section. The 1,000 detailed tasks retain their original IDs, actions and completion evidence.

Load only the period index and parent task section relevant to the current work. Do not load all milestone periods or every task group by default.

## Parent milestone schedule

- [2027 first half](planning/milestones/2027-H1.md)
- [2027 second half](planning/milestones/2027-H2.md)
- [2028 first half](planning/milestones/2028-H1.md)
- [2028 second half](planning/milestones/2028-H2.md)
- [2028–2029](planning/milestones/2028-2029.md)
- [2029–2030](planning/milestones/2029-2030.md)
- [2030 onward](planning/milestones/2030-onwards.md)

Parent target windows are estimates inherited by their detailed tasks. They are review points, not guaranteed completion dates. Parent IDs remain stable when target windows change. A milestone means its stated evidence or deliverable is ready for review. It does not authorise implementation, data acquisition, external integration, public testing or release. Work may be moved, split, repeated or dropped through an owner-reviewed roadmap update.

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

## Delivery phases

The release timeline in this roadmap and parent target windows in the period indexes are the schedule authority. The detailed milestone register contains task-level work and completion evidence. These phase labels provide orientation only; they do not create additional release commitments.

| Phase | Focus | Main requirement owners |
|---|---|---|
| 0 | Governance, source rights and shared data foundation | Data Foundation, Data Standards, Security and Research |
| 0.5 | Product foundations and release readiness | Architecture, UX, accessibility, testing, operations and MVP criteria |
| 1 | CMR Wiki foundation | Wiki editorial governance and shared data foundation |
| 2 | Portugal encyclopaedia and territorial coverage | Portugal coverage plan, Places and Territorial Context |
| 3 | Public transport, operator and mobility-source research | Places and Public Transport, Portugal inventories and Journey Costs |
| 4 | Historical and proposed infrastructure | Those Old Times and What If? |
| 5 | Independent CMR Maps architecture and data foundations | Map Specification, Data Foundation and Technology Stack |
| 6 | Approved CMR Maps implementation and validation | Map Specification and data-quality requirements |
| 7 | Detailed Portugal geometry, topology and field validation | Map, signage, parking and data standards |
| 8 | CMR Navigation research and controlled development | Navigation, Routing, Journey Costs and Live Disruption |
| 9 | Advanced mobility and analytical capabilities | Additional Mobility Services and Territorial Context |
| 10 | Spain research and conditional expansion | Internationalisation and country-specific source/legal review |
| 11 | Further international research and expansion | Country coverage plans and owner-approved legal/data reviews |

Research, documentation and architecture evaluation may proceed where their dependencies permit. Implementation, integrations, data acquisition, pilots and releases retain their separate approval gates.

## Dependencies and non-negotiable sequencing

- CMR Data Foundation precedes production data modelling across products.
- CMR Wiki and CMR Maps are independent product tracks built on the shared CMR Data Foundation.
- CMR Maps depends on approved data sources, licences, MapLibre platform validation, geographic pipeline readiness and explicit implementation approval. It does not depend on FR completion.
- Detailed routing depends on validated CMR network topology and mode-specific quality thresholds.
- Navigation launch depends on reliable map coverage, routing, operational data and safety review.
- Historical and hypothetical infrastructure must remain separate from operational routing at every stage.

## Aviation data research and integration

Aviation coverage is a cross-cutting research stream within the existing products. Research Portuguese aerodrome and heliport inventories, official aeronautical information, airport operators, passenger flight data, regional and island air links, airport ground access and source licences. This research can proceed independently of CMR Maps implementation. Map use of aviation datasets still requires source, licence, geometry and safety review. Do not begin flight-feed integrations, licensed indoor mapping or operational aviation functions without separate approval and safety review. See [section 38, Aviation and Aerodrome Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## Whole-network, territorial and intermodal coverage

CMR coverage includes roads, railways, public transport, aviation, ports, ferries, walking, cycling, micromobility, parking and logistics, together with the territorial context that affects access: land use, buildings, essential services, utilities at safe public levels, environment, hazards, population, housing, employment, industry, agriculture, tourism, public spaces and planning.

For Portugal, maintain linked coverage inventories for transport facilities, services, interchanges, public destinations and relevant territorial datasets across mainland Portugal, the Azores, Madeira and Porto Santo. Use the coverage matrix in the Territorial Context and Essential Services specification. Track source rights, update frequency, geographic completeness and confidence by domain. Prioritise door-to-door connectivity, essential-service access and resilience. Keep sensitive infrastructure out of public detail.

Each transport mode has its own authority, operating rules, geometry, access controls, data quality and implementation gates. Research and documentation may proceed independently of map implementation. CMR Maps retains separate architecture, source, licence, validation and project-owner approval gates.

## Environmental and specialist mobility research integration

Integrate the ten recently reviewed research areas into their existing owners rather than creating new standalone systems: air quality, transport noise, pedestrian thermal comfort and shade, drainage and flooding, roadside vegetation, school streets, cycling-network quality, shared micromobility, urban freight consolidation and ferry reliability.

This work belongs within the existing environmental, infrastructure, navigation, public-transport reliability, freight and territorial-context phases. Research and documentation may proceed independently of CMR Maps implementation. Any map integration remains subject to data-foundation, licence, validation and project-owner approval gates. Consult [section 22, Environmental Exposure and Specialist Mobility](data/portugal/specialist-mobility-and-environmental-exposure.md#22-environmental-exposure-roadside-assets-and-specialist-mobility) for the source register. Do not treat research inclusion as approval for automated collection, paid feeds, partner integration or production deployment.


## Entertainment, culture and audio discovery

Add the entertainment and audio experience as a cross-product capability, not a prerequisite for the core mapping or navigation engine. Early work is limited to the canonical data model, source and rights register, event discovery requirements, provider capability assessment and user-experience design. Later work may add authorised provider hand-off, original or licensed audio guides, radio directories and road-trip experiences after platform, accessibility, privacy and legal validation.

Prioritise Portuguese event and cultural coverage using sources with clear reuse terms. Validate source coverage across mainland Portugal, the Azores and Madeira. Do not assume a national feed is complete. Streaming playback, paid provider APIs, content hosting, public performance, offline distribution and ticket transactions remain separate approval gates. Navigation safety and vehicle-platform restrictions apply throughout.

## Journey wellbeing and health integration

Add Journey Wellbeing as a cross-product capability spanning rest and fatigue preferences, passenger comfort, sensory accessibility, entertainment, attention management and journey continuity. Use `docs/JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md` as its canonical owner.

Add Health and Medical Device Integration as a separate cross-product capability for authorised health data, chronic-condition support, medical-device notifications, medication organisation, mental wellbeing and the Driver Health Audio Bridge. Use `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md` as its canonical owner.

These capabilities may be researched and designed alongside the existing products. Initial technical feasibility should use synthetic health data and validate the audio bridge before any live medical-device integration. Manufacturer access, platform eligibility, privacy, security, accessibility, clinical and regulatory reviews are prerequisites for higher-risk work. Concept approval does not authorise production integrations, background collection or release.
