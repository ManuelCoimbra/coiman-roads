# Provisional Roadmap

**Planning document only. It sets the order and conditions of work and releases, not predicted dates. Major phase transitions and releases require project-owner approval.**

## Development strategy

CMR Wiki, the shared data foundation and CMR Maps can be developed independently. CMR Maps will be an independent implementation using MapLibre and CMR-owned geographic data pipelines, not a port of the Flags Revamp renderer. FR completion is not a dependency. Selected FR source datasets and techniques may be reused after provenance, licensing, accuracy and suitability checks.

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

### Project start, release order and conditions

Active CMR project work began on **1 January 2027 at 13:00 WET (Europe/Lisbon)**.

This roadmap gives releases an order and conditions, not predicted dates. The next step starts when its conditions are met and the project owner approves it. The owner remains responsible for architecture, implementation decisions, review, testing and maintenance. The pace of software work does not shorten geographic data acquisition, source licensing, topology validation, legal modelling, regional coverage or navigation safety work.

| Release | Comes after | Related milestones | Expected scope |
|---|---|---|---|
| First active development cycle | Project start | 27-01 to 27-15 | Establish the working implementation plan, validate the shared data foundation, confirm the first bounded Wiki scope, and resolve the first implementation decisions. |
| CMR Wiki internal alpha | Explicit approval and completion of the bounded Wiki implementation (27-16), and the accessibility and security reviews (27-17, 27-18) | 27-19, 27-20 | Core article, source, search and editorial workflows using a small, reviewed dataset. |
| CMR Wiki limited pilot | The Wiki alpha gate is met (27-20), and the pilot plan is explicitly approved | 27-21 to 27-25 | A controlled Portugal pilot with explicit geographic and content coverage. |
| First public CMR beta | Pilot findings are addressed, and the beta readiness review passes (27-27) | 27-27 to 27-30 | Most likely a Wiki-led release, with clearly stated coverage and limitations. Other products are not prerequisites. |
| CMR Wiki stable release | The public beta, then editorial governance, source quality, correction workflows, accessibility and operational requirements pass | 28-19 | The Wiki without the beta label, for its stated coverage. |
| CMR Maps internal alpha | The separate Maps implementation gate (27-32) is approved, and the prototype meets its test criteria | 28-08 to 28-16 | Map rendering, core geographic pipelines and a bounded test area. |
| CMR Maps regional beta | The Maps internal alpha, a decision that it is ready for a regional pilot (28-20), and all map pilot gates | 29-01 to 29-15 | Validated regional coverage, expanding by area and data domain. |
| CMR Maps stable release | The regional beta and its quality review (29-15) | 30-01, 30-02 | A dependable map product with published coverage metrics. National completeness is not implied. |
| CMR Navigation internal alpha | Validated topology, legal data and simulation results justify it (29-16) | 29-04 to 29-16 | Routing and navigation simulations over validated networks, initially limited to suitable areas and modes. |
| CMR Navigation closed beta | The internal alpha, and topology, legal restrictions, operational data and safety gates pass (30-07, 30-08) | 30-09, 30-10 | Controlled real-world testing. |
| CMR Navigation public beta | Closed-beta evidence, support capacity, legal review and safety acceptance justify it | 31-05 | Wider access only for regions, modes and journeys that meet the stricter acceptance criteria. |
| Mature integrated Portugal platform | Wiki and Maps have stable capabilities. Navigation joins only with scope that has passed release acceptance. | 31-01, 31-06 | Progressive integration of Wiki, Maps, Navigation and shared capabilities. Coverage and maturity will vary by product and region. |

The order applies within each product. Wiki, Maps and Navigation have separate tracks, so the table does not rank one product's releases against another's. Other content-led experiences may progress when their source and editorial requirements are ready; they do not need to wait for Navigation. Set their place in the order when their first bounded scopes and acceptance criteria are defined.

Data licences, external provider access, geographic validation, available development time, platform approval and safety reviews may change the order. Review it at each monthly planning milestone and whenever scope, dependencies or available development capacity changes. Beta stages and stable releases still require the acceptance criteria and explicit approvals defined in this roadmap and `docs/MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md`.

## Detailed delivery plan

The release order, release conditions, critical path and recurring review controls are owned by this roadmap. The 100 parent milestones are maintained in seven indexes under [the detailed milestone register](DETAILED_MILESTONE_REGISTER.md). Each period index owns its parent IDs, their order, workstreams and expected outcomes, and links directly to the relevant task section. The 1,000 detailed tasks retain their original IDs, actions and completion evidence.

Load only the period index and parent task section relevant to the current work. Do not load all milestone periods or every task group by default.

## Parent milestone order

Years and months in milestone IDs, link names and file names are labels only. They are not predictions.

- [2027 Jan–Apr](planning/milestones/2027-Jan-Apr.md): 27-01 to 27-16
- [2027 Apr–Sep](planning/milestones/2027-Apr-Sep.md): 27-17 to 27-32
- [2027 Q3–Q4](planning/milestones/2027-Q3-Q4.md): 28-01 to 28-12
- [2028 Q1–Q2](planning/milestones/2028-Q1-Q2.md): 28-13 to 28-23
- [2028–2029](planning/milestones/2028-2029.md): 29-01 to 29-19
- [2029–2030](planning/milestones/2029-2030.md): 30-01 to 30-17
- [2030 onward](planning/milestones/2030-onwards.md): 31-01 to 31-09

Detailed tasks inherit the order of their parent milestone. Parent IDs remain stable when the order changes. A milestone means its stated evidence or deliverable is ready for review. It does not authorise implementation, data acquisition, external integration, public testing or release. Work may be moved, split, repeated or dropped through an owner-reviewed roadmap update.

### Recurring monthly and quarterly control points

These controls apply throughout the roadmap and are not separate feature promises:

- **Every month:** review completed work, blocked work, source changes, data freshness, defects, available time, costs, risks and the next month's priorities.
- **Every month during beta:** prepare a beta milestone report. Publish an update only when a useful, validated increment is ready.
- **Every quarter:** review scope, dependencies, geographic coverage, product maturity, quality evidence, and the order and conditions of releases.
- **At each alpha, pilot, beta and stable transition:** record the exact scope, exclusions, evidence, known limitations, rollback plan and owner approval.
- **After a serious incident or material source/licence change:** reassess the affected release scope immediately rather than waiting for the next scheduled review.
- **At each year end:** compare effort estimates with recorded evidence, preserve unfinished milestones as historical records and explain any material change to the order.

### Critical path and dependencies

The main critical path is shared data governance and source rights, followed by a bounded Wiki implementation and validation. Maps has a separate path through licensed geographic sources, spatial data modelling, geometry validation and map rendering. Navigation depends on validated routable topology, legal restrictions, operational data and safety evidence. The three paths can overlap, but a downstream product cannot claim readiness while a required upstream gate remains open.

The order assumes solo development with variable available time, continued access to development tools within their usage limits, no major licensing dispute, and access to suitable public or authorised data. It does not assume full-time availability or a team of specialists. Review the order and the effort estimates monthly against actual available time, tool capacity, source access and review workload. The quality gates must not be reduced to move faster.

## Delivery phases

The release order in this roadmap and the milestone order in the period indexes are the planning authority. The detailed milestone register contains task-level work and completion evidence. These phase labels provide orientation only; they do not create additional release commitments.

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

Treat aviation as a cross-product research stream. The [Aviation Coverage Plan](AVIATION_COVERAGE_PLAN.md) owns Portuguese facility inventories, source research and access checks. [Map Specification](MAP_SPECIFICATION.md) owns map representation; [Navigation](NAVIGATION_EXPERIENCE_AND_DISTRIBUTION_SPECIFICATION.md) owns passenger journey use. Research may proceed independently of Maps. Protected aeronautical material, external feeds, licensed indoor mapping and operational aviation functions require source, licence, safety and separate approval reviews.

## Whole-network, territorial and intermodal coverage

CMR covers road, rail, public transport, aviation, ports, ferries, walking, cycling, micromobility, parking and logistics, together with relevant territorial context: land use, buildings, essential services, public utilities at safe levels, environment, hazards, population, housing, employment, industry, agriculture, tourism, public spaces and planning.

The [Portugal Coverage Plan](PORTUGAL_COVERAGE_PLAN.md) owns geographic targets. [Places and Public Transport](PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md), [Territorial Context](TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md), [Map Specification](MAP_SPECIFICATION.md) and [Additional Mobility Services](ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md) own detailed domain requirements. Track source rights, update frequency, coverage and confidence by domain. Preserve mode-specific authorities, geometry, access rules and quality gates. Keep sensitive infrastructure out of public detail.

## Environmental and specialist mobility research integration

The research scope includes air quality, transport noise, pedestrian thermal comfort and shade, drainage and flooding, roadside vegetation, school streets, cycling-network quality, shared micromobility, urban freight consolidation and ferry reliability. [Section 22, Environmental Exposure and Specialist Mobility](data/portugal/specialist-mobility-and-environmental-exposure.md#22-environmental-exposure-roadside-assets-and-specialist-mobility) is the canonical Portuguese source register. Detailed requirements remain with the relevant territorial, map, disruption and mobility specifications.

Research and documentation may proceed independently of Maps. Map integration requires data-foundation, source-rights, validation and project-owner approval. Research inclusion does not authorise automated collection, paid feeds, partner integration or production deployment.

## Entertainment, culture and audio discovery

Entertainment and audio is a cross-product capability, not a prerequisite for core mapping or navigation. [Entertainment and Audio](ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md) owns product requirements; [section 24, Entertainment, Cultural Events and Audio Sources](data/portugal/legal-tolls-and-audio.md#24-entertainment-cultural-events-and-audio-sources) owns the Portuguese source inventory.

Prioritise sources with clear reuse terms and verify geographic coverage. Streaming playback, paid APIs, content hosting, public performance, offline distribution and ticket transactions retain separate approval gates. Navigation safety, accessibility, privacy and vehicle-platform restrictions apply.

## Journey wellbeing and health integration

[Journey Wellbeing](JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md) owns cross-product comfort, fatigue, accessibility and journey-continuity requirements. [Health Integration](HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md) separately owns authorised health data and medical-device boundaries.

Research and design may progress alongside the products. Early technical feasibility should use synthetic health data. Live medical-device integrations and personal or health-data processing require separate source, manufacturer, privacy, security, clinical, platform and regulatory reviews. Concept approval alone does not authorise production integrations, background collection or release.
