# Advanced Mobility Systems Specification

**Status: Concept-stage research. These capabilities do not authorise implementation, live data collection, partner integrations or operational control.**

This document records advanced capabilities reviewed against the existing CMR portfolio. They extend CMR Wiki, Maps, Navigation, What If?, Those Old Times, Infrastructure Monitor, Journey Simulator, Mobility Observatory and Open Ecosystem. They do not create additional top-level products.

## 1. CMR Mobility Digital Twin

Create a coordinated digital representation of the Portuguese mobility system by linking shared road, rail, public transport, pedestrian, cycling, parking, charging, place, weather, disruption and infrastructure datasets.

Distinguish three maturity levels:
- **Digital model:** a manually or periodically updated representation with no automatic connection to current operations.
- **Digital shadow:** a representation updated from one-way, authorised observations and feeds.
- **Digital twin:** a validated model with a maintained relationship to the physical system, including defined update, calibration and feedback processes. CMR must not use this label for a static map or an unvalidated simulation.

Potential capabilities include current and historical network states with source freshness, planned versus observed versus forecast conditions, simulations of closures and service changes, impacts on travel times and access to essential services, accessibility and emissions analysis, resilience scenarios, and reproducible authority/research workflows.

Use existing Journey Simulator, Infrastructure Monitor, Mobility Observatory and What If? components. The digital twin is an integration and modelling layer, not a second map or a new product. Start with small, well-understood pilot networks. Do not claim real-time accuracy where source coverage is incomplete. Never control traffic signals, barriers, vehicles or public transport operations.

## 2. CMR Network Change Intelligence

Create an evidence-led process for identifying possible changes to real-world transport infrastructure and keeping the CMR database current.

Potential inputs include revised official road, rail, administrative and transport datasets; authority notices; construction and planning records; operator notices; licensed publications; approved field surveys; user corrections; licensed imagery; authorised sensor observations; and differences between successive versions of authoritative datasets.

Detect candidate changes such as new roads, altered junctions, lane changes, changed restrictions, moved stops, renamed places, new bridges, closures, changed access and infrastructure removals.

Every candidate change must preserve the previous state and record source, capture time, effective date if known, geometry difference, confidence, affected entities and review status. Automated matching may suggest which records changed, but must not silently overwrite verified infrastructure. Require human review for safety-critical geometry, legal restrictions, complex junctions, level crossings, station access and routing connectivity.

Do not use imagery or third-party map tiles to derive geometry unless the licence explicitly permits it. Do not use face recognition, number-plate recognition or identity tracking. Publish correction history and allow disputed changes to retain competing evidence.

This complements source traceability and Infrastructure Monitor. It focuses on detecting and validating changes to the shared geographic database, rather than managing asset condition or maintenance.

## 3. CMR Climate and Network Resilience Atlas

Map how environmental hazards and long-term climate pressures may affect roads, railways, stations, public transport, pedestrian routes, bridges, tunnels, ports and other infrastructure.

Research authoritative datasets for river and surface-water flooding, coastal flooding and storm surge, wildfire exposure and smoke, landslides, erosion and subsidence, extreme heat, high winds, snow, ice, severe rainfall and documented long-term climate change.

Provide historical event layers, current warnings where authorised, scenario projections and infrastructure exposure analysis. Distinguish observed events, official warnings, modelled hazard zones and long-term projections. Store scenario, model, resolution, reference period, assumptions, source, uncertainty and update date.

Assess network consequences such as isolated settlements, loss of alternative routes, inaccessible emergency facilities, interrupted island connections and vulnerable transport hubs. Compare resilience options, redundancy and restoration priorities as analytical support for authorities and researchers.

Do not present a hazard map as a parcel-level safety guarantee. Do not predict an exact event or closure without evidence. Do not route through a known closure or advise users to enter hazardous areas. Keep emergency warnings and live incident records separate from long-term climate scenarios.

This extends Journey Simulator, Mobility Observatory and Infrastructure Monitor with a dedicated climate-risk and network-resilience view.

## 4. CMR Road Safety Observatory

Provide transparent Safe System analysis using authorised collision datasets, traffic exposure, road design, speed environments, pedestrian and cycling infrastructure, junction geometry and other relevant evidence.

Potential analysis includes collision patterns by location, road type, junction, time period and road-user category where lawful; severity and frequency trends adjusted for traffic exposure when reliable denominators exist; risk patterns affecting vulnerable road users; infrastructure characteristics associated with recurring collision patterns; changes before and after documented interventions; and gaps in safe crossings, continuous footways, protected cycling routes, lighting and accessible design.

Publish definitions, geographic resolution, observation period, source, sample size, exposure method, uncertainty and known reporting bias. Suppress small counts or precise locations where disclosure could identify individuals. Distinguish correlation from causation. Do not label a road or community unsafe from incomplete data, rank individual drivers or infer blame.

Recommendations must be evidence-based and reviewed by qualified road-safety professionals before being presented as engineering advice. The Observatory supports research and public-interest analysis. It does not replace official collision statistics, road-safety audits or engineering assessments.

This is a dedicated road-safety analytical domain within CMR Mobility Observatory, not a new top-level product.

## 5. CMR Field Survey and Evidence Studio

Provide a structured tool for authorised contributors and project reviewers to collect, validate and submit field observations about roads, signs, crossings, stops, stations, parking, accessibility and infrastructure condition.

Support offline survey packages for low-connectivity areas, structured forms matched to CMR feature types, optional photographs and measurements, direction and geometry, GPS accuracy and manual position correction, draft/submitted/reviewed/accepted/rejected/disputed states, duplicate detection, task assignment, review queues and correction history.

Separate a field observation from an official inspection, legal record or engineering certification. Contributors need clear permissions and must not enter restricted sites. Strip unnecessary image metadata and provide privacy guidance. Do not collect identifiable faces, vehicle registration plates or private property interiors unless there is a documented lawful basis and explicit approval. Do not publish raw evidence automatically.

This extends community corrections, Infrastructure Monitor and data verification. It must not become an uncontrolled editing route into verified maps.

## 6. CMR Infrastructure Carbon and Circularity Ledger

Extend Infrastructure Lifecycle and Environmental Journey Intelligence to the environmental impact of building, maintaining, operating and retiring transport infrastructure.

Where reliable environmental product declarations, project records or engineering quantities exist, record construction materials and quantities, embodied carbon and energy with declared system boundaries, construction transport and machinery impacts, maintenance and replacement cycles, reuse and recycled content, repairability and end-of-life treatment, and operational energy where measurable and relevant.

Allow comparison of documented project alternatives and lifecycle scenarios. Keep measured quantities, supplier declarations, generic factors and modelled estimates separate. Avoid false precision and double counting. Do not rank contractors or projects without comparable scope and independently reviewed methodology.

Link records to relevant infrastructure assets and CMR What If? project alternatives. This is infrastructure lifecycle analysis, not a duplicate of per-journey vehicle emissions estimates.

## 7. CMR Federated Mobility Data Exchange

Research a federated approach for sharing approved mobility datasets between CMR, public authorities, transport operators, researchers and other data holders.

Allow each data owner to retain control over source systems and define dataset discovery, permitted purposes, users, geographic scope, retention, licences, attribution, onward-sharing rules, authentication, authorisation, audit, revocation, API and metadata standards, schemas, identifiers, versioning, data quality, freshness and service levels.

Prefer interoperable standards and existing European/National Access Point and mobility data-space infrastructure where suitable. Do not assume a data space grants access to restricted data or overrides operator licences. Do not centralise personal or commercially sensitive data without a documented need and legal basis.

This extends CMR Open Ecosystem. Open APIs expose approved CMR services; federation coordinates access to datasets that remain under the control of external data owners. It is an architecture capability, not a new consumer product.

## Shared safeguards and delivery approach

Reuse stable identifiers, source records, temporal history, geometry and verification workflows defined by CMR Data Foundation. Begin with research and small pilots. A sophisticated label does not prove that underlying data is complete or current. Keep observed, official, modelled, predicted, reconstructed and hypothetical information distinct. Require source rights, privacy review, security assessment and owner approval before external data collection or partner access. Keep human review for safety-critical changes and public-facing operational decisions. Publish limitations and uncertainty alongside outputs. Do not let analytical or hypothetical layers alter operational networks without normal verification.

## Aviation infrastructure and regional connectivity analysis

Where source coverage and licences permit, the Mobility Digital Twin, Mobility Observatory, Climate and Network Resilience Atlas, Infrastructure Monitor and Mobility Dependency Analysis may include aerodromes, heliports, airport ground access, regional air links and island connectivity. Analyse public-service connectivity, resilience, accessibility, infrastructure lifecycle and dependencies without exposing sensitive operations or inferring flight safety. Keep passenger flight schedules separate from operational airspace and aircraft movement data. See section 38 of the Additional Mobility Services specification.

## Whole-system mobility and territorial analysis

Advanced CMR systems should assess transport and the wider territorial systems that shape access and resilience. Where reliable and licensed data exists, include land use, buildings, essential services, public utilities at safe levels of detail, environmental systems, hazards, population and housing statistics, employment, industry, agriculture, tourism, public spaces and planned development. Analyse how these factors interact with transport availability, infrastructure dependencies, climate exposure, service access and regional inequality. Preserve source, resolution, methodology, effective date and uncertainty. Do not expose sensitive utility or emergency infrastructure or infer individual characteristics. The canonical cross-sector model is in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Whole-system mobility and territorial analysis: cross-sector scope

Advanced CMR systems should assess transport alongside the wider territorial systems that shape access and resilience. Where reliable and licensed data exists, include land use, buildings, essential services, public utilities at safe levels of detail, environmental systems, hazards, population and housing statistics, employment, industry, agriculture, tourism, public spaces and planned development. Analyse how these factors interact with transport availability, infrastructure dependencies, climate exposure, service access and regional differences. Preserve source, resolution, methodology, effective date and uncertainty. Do not expose sensitive utility or emergency infrastructure or infer individual characteristics. The canonical cross-sector model is in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

Advanced CMR systems should assess the connected mobility ecosystem rather than treating roads as the only network. Where reliable and licensed data exists, include rail, public transport, airports, aerodromes, scheduled passenger flights, ports, ferries, walking, cycling, micromobility, freight and intermodal transfer points.

The Mobility Digital Twin may represent cross-mode dependencies and transfers. The Climate and Network Resilience Atlas may assess island isolation, airport and port disruption, surface access and alternative connections. The Mobility Observatory may analyse access to healthcare, education, employment, tourism and essential services across urban, rural and island regions. Infrastructure Monitor may cover public-facing asset lifecycle records for airports, aerodromes, ports and interchanges. All outputs must distinguish measured, authority-reported, modelled and inferred information, publish methodology and uncertainty, and avoid sensitive operational data.

## Environmental exposure, infrastructure and active-mobility analysis

The Climate and Network Resilience Atlas, Mobility Observatory and Infrastructure Monitor may incorporate the following connected analysis domains:

- Street-level air-quality exposure, with clear separation between official station observations, forecasts and spatial models.
- Strategic and municipal transport-noise exposure, preserving Lden/Lnight definitions, map edition and reference year.
- Pedestrian heat and shade analysis, using appropriately resolved weather, building, canopy and solar inputs.
- Drainage asset coverage and its relationship to observed flooding, flood-risk mapping and road-network vulnerability.
- Roadside vegetation maintenance and verified visibility or access impacts.
- Cycling-network continuity and traffic-stress analysis using a published, reproducible methodology.
- School-street access and time-dependent restrictions as inputs to network accessibility analysis.
- Ferry reliability and island-connectivity dependencies across mainland, Azores and Madeira.

These are analytical extensions of existing systems, not separate digital twins, observatories or map databases. Each result must identify source, reference period, model version, geographic and temporal resolution, assumptions, uncertainty and validation status. Preserve observed baselines separately from modelled or hypothetical outputs. Do not claim causation, engineering certification or operational status without adequate evidence.
