# Additional Mobility Services Specification: Part 2

## 26. Extensions to Existing Infrastructure Monitor

Infrastructure Lifecycle is an extension of the existing CMR Infrastructure Monitor, not a separate product or duplicate database. Where public, licensed or partner-authorised records exist, link an asset's lifecycle stages:
- Planning and project proposal.
- Environmental and statutory assessment.
- Procurement and contract milestones.
- Construction start, progress and completion.
- Commissioning and opening to traffic/passengers.
- Inspection, maintenance, rehabilitation and major modification.
- Temporary closure, permanent closure and decommissioning.

Record responsible authority, contractor or operator only where documented, project and asset identifiers, milestone dates, source, status, scope and confidence. Keep proposed and unbuilt works in CMR What If? until the normal operational verification process confirms completion and opening. Do not infer structural condition, compliance, project cost or contractor performance from incomplete public records. Preserve historical asset states and link them to CMR Those Old Times where relevant.


## 27. Mobility Policy Simulator

Extend CMR Journey Simulator and Mobility Observatory with evidence-based evaluation of proposed mobility policies. This is a policy-analysis capability, not a separate product or a traffic-control system.

Allow authorised analysts to define and compare scenarios such as:
- Changes to public transport frequency, operating hours, routes or fares.
- Parking tariffs, parking supply, loading rules and kerbside allocation.
- Toll changes, road pricing, low-emission zones and access restrictions.
- Pedestrianisation, cycle infrastructure, crossings, speed environments and junction changes.
- New transport services, service reductions, interchange improvements and mobility-hub proposals.

For each scenario, record the baseline date, geography, affected population and network, policy assumptions, implementation period, data sources, model version and uncertainty. Evaluate relevant outcomes such as journey time and reliability, access to essential services, public transport demand, transfers, traffic redistribution, accessibility, emissions, safety indicators and distributional effects across urban, rural and island communities.

Separate observed baseline data, modelled outputs, policy assumptions and hypothetical outcomes. Provide sensitivity analysis and alternative assumptions. Do not present model outputs as forecasts with certainty, claim causal effects without a defensible method, or publish individual travel histories. Compare scenarios with the same baseline and disclose missing data and model limitations.

This capability extends Journey Simulator, Mobility Observatory, Mobility Digital Twin and Environmental Journey Intelligence. It must reuse their models and avoid creating a parallel simulation engine.


## 28. Public Works Coordination

Extend Network Operations Intelligence, Live Disruption Intelligence and Infrastructure Lifecycle with a coordinated view of planned and active works affecting roads, rail, public transport, utilities and public space.

Where authorised records exist, link each work activity to its location, affected assets and network segments, responsible authority, utility or operator, contractor where documented, planned and actual dates, work windows, permits or notices, traffic-management plan, affected services, dependencies, status and source.

Identify possible clashes and cumulative impacts, including:
- Multiple works on the same corridor or connected detour routes.
- Road works overlapping with railway possessions, bus diversions or major events.
- Utility works that may reopen recently resurfaced streets.
- Conflicting closures, delivery access, emergency access or pedestrian diversions.
- Planned work windows that conflict with high-demand periods or critical public transport connections.

Show detected conflicts as candidates with the evidence and assumptions used. Do not imply that CMR coordinates, approves, schedules or controls contractors or public authorities. Do not expose confidential procurement, security or utility information. Official work schedules and operational notices remain authoritative. This is a coordination and impact-analysis view, not a replacement for authority work-management systems.


## 29. Road Design Review

Provide a structured review workspace for proposed or existing road designs, including junctions, roundabouts, interchanges, crossings, footways, cycleways, bus facilities, public-realm changes and traffic-management schemes.

Review criteria may include geometric continuity, lane transitions, turning movements, vehicle swept paths where valid inputs exist, pedestrian desire lines, crossing distance, cycle continuity, accessibility, visibility, signage, markings, public transport access, emergency access and consistency with applicable design guidance.

Compare design revisions and identify missing information, potential conflicts and questions for qualified reviewers. Every check must identify its source standard or guidance, jurisdiction, edition, applicability, assumptions and whether the result is an automated screening or a professional assessment.

Do not certify a design, declare legal compliance, replace a road-safety audit or provide construction approval. Do not invent sight-distance values, design speeds, vehicle envelopes or engineering thresholds. Access to paid or restricted standards requires appropriate licences. Safety-critical findings require qualified professional review.

This is a review capability linked to What If?, Infrastructure Project Observatory and Infrastructure Design Archive. It is not a new map renderer or an engineering certification service.


## 30. Emergency and Evacuation Planner

Extend Emergency Mode, the Climate and Network Resilience Atlas and Journey Simulator with planning tools for civil protection authorities and other authorised organisations.

Potential scenarios include wildfire, flood, coastal inundation, landslide, severe weather, infrastructure failure and loss of critical transport links. Analyse affected settlements, road and pedestrian access, bridges, tunnels, rail and ferry dependencies, hospitals, shelters, assembly points, evacuation zones, route capacity assumptions, accessibility needs and potential isolation.

Support authority-defined scenarios, phased evacuation assumptions, alternative routes, transport-resource assumptions, shelter capacity records and time-dependent network closures where reliable inputs exist. Identify communities with limited evacuation options and critical dependencies. Preserve scenario versions, assumptions, source timestamps, uncertainty and responsible authority.

This capability is for preparedness and analytical planning. It must not issue public evacuation orders, replace official civil-protection instructions, dispatch emergency services, promise route safety or direct people into an active hazard. During an incident, official instructions and emergency-service information take precedence. Do not publish sensitive facility vulnerabilities, protected assembly details or security-sensitive operational plans.


## 31. Legal Road Rules Intelligence

Create a versioned, source-backed knowledge layer for road rules, traffic regulations and vehicle restrictions. It supports Navigation, Commercial and Freight Navigation, Cross-Border Travel Intelligence, What If? and the Wiki.

Represent each rule with:
- Issuing jurisdiction and competent authority.
- Legal instrument, article or official notice and exact source.
- Rule type, affected road or geographic area and spatial scope.
- Applicable road users, vehicle classes, dimensions, weights, emissions classes or passenger categories.
- Direction, time, date range, weekdays, seasonal conditions and exceptions.
- Publication, adoption, effective, expiry and supersession dates.
- Enforcement or operational status where officially documented.
- Interpretation status, reviewer, last legal verification and known ambiguity.

Distinguish binding legislation, official traffic orders, authority notices, operator conditions, advisory guidance and CMR interpretation. Preserve the exact version that applied on a journey date. Model temporary restrictions and local exceptions without allowing a national default to override a more specific valid rule.

Navigation may use only rules whose source, scope, effective date and applicability are sufficiently verified. Unknown legal applicability must remain unknown and must not be silently treated as permission. Do not present legal interpretation as legal advice. Require qualified legal review for ambiguous or high-impact rules. Research each country and jurisdiction independently. Do not assume Portuguese rules apply in Spain or elsewhere.

Use applicable European data standards and National Access Point datasets where available, including DATEX II and TN-ITS for relevant road status, infrastructure, regulations and restrictions. Standards improve exchange; they do not replace the underlying legal source.


## 32. Infrastructure Project Observatory

Extend CMR What If?, Infrastructure Lifecycle and Mobility Observatory with a public, evidence-led record of transport infrastructure projects and their documented progress. [What If?](../../WHAT_IF_SPECIFICATION.md#one-project-record) owns the one record of an unbuilt project. The observatory adds progress and public evidence to that record and does not keep a second one.

Where public and licensed records exist, capture project identity, location, scope, sponsoring authority, responsible entities, public consultation, environmental assessment, approval decisions, funding and budget figures, procurement notices, contract awards, planned milestones, actual milestones, construction progress, delays, modifications, cancellation, commissioning and opening.

Keep announced estimates, approved budgets, tender values, awarded contract values, revised costs and final expenditure distinct. Record currency, price base, VAT treatment where known, source date and whether a figure is planned, awarded, revised or final. Do not infer expenditure, completion percentage, reasons for delay or contractor performance from sparse reporting.

Link each project to What If? alternatives and dated infrastructure states. Only verified completed and operational assets may enter CMR Maps and active routing through the normal validation process. Preserve source conflicts and project status history. Do not publish confidential bids, personal data or unsupported allegations.

This is a research and transparency view, not an authority procurement platform or a replacement for official project reporting.


## 33. Community Planning and Public Consultation

Extend existing community corrections, What If? feedback and shared mobility contributions with a structured participation workflow for proposed local changes.

Potential subjects include junction redesigns, crossings, pavements, cycle routes, bus stops, parking, public transport changes, accessibility barriers and public-space projects.

Support clearly labelled proposals, map-based comments, optional evidence, consultation opening and closing dates, responsible authority, official consultation documents, submission channels, response status and links to published decisions. Distinguish individual opinion, community-submitted evidence, CMR moderation, official consultation submissions, authority responses and final decisions.

Do not imply that a CMR comment is an official submission unless an authorised process confirms receipt. Do not claim to represent a community or measure public consensus from voluntary platform users. Provide moderation, abuse reporting, accessibility and privacy controls. Minimise personal data and avoid publishing sensitive home or routine locations. Keep authority decisions authoritative and preserve the consultation record and applicable dates.

This capability extends existing community features and What If? rather than creating a separate social network.


## 34. Mobility Dependency Analysis

Extend Mobility Observatory, Urban Mobility and Essential-Services Explorer and the Climate and Network Resilience Atlas with network-dependency analysis.

Identify places and services that rely on a single bridge, road, ferry, rail connection, interchange or access path. Evaluate consequences of losing a link, including isolation, detour distance, additional travel time, reduced access to hospitals, schools, employment, shops and public services, and loss of accessible alternatives.

Analyse redundancy, alternative paths, service frequency, time-of-day coverage, seasonal dependencies and island or rural connectivity. Where suitable data exists, compare ordinary conditions with defined closure, disruption or hazard scenarios.

Publish the network model, service assumptions, population reference date, geographic resolution, source coverage and uncertainty. Distinguish a graph-theoretic single connection from a verified real-world service dependency. Do not infer that a community is completely isolated when unrecorded private or informal alternatives may exist. Avoid exposing individual household movements or vulnerable-site security details.

This is a specialised analytical view, not a duplicate routing engine or a new top-level product.


## 35. Infrastructure Design Archive

Extend CMR Those Old Times, Infrastructure Lifecycle and the source archive with a structured collection of historical and current design evidence.

Where lawful and available, catalogue engineering drawings, original plans, tender designs, as-built plans, junction revisions, bridge and tunnel drawings, signage plans, construction photographs, technical reports and later modification records.

Record creator, authority, project and asset identifiers, document date, revision, scale, coordinate reference, geographic coverage, document status, source, licence, access restrictions, digitisation method and known gaps. Link each document to the relevant infrastructure entity and dated project or asset state.

Allow comparison between original proposal, approved design, as-built evidence and later modifications. Distinguish a design drawing from proof that the design was constructed. Do not publish restricted security plans, personal information or copyrighted documents without permission. Do not derive precise operational geometry from a drawing until scale, coordinate reference, revision and construction status have been checked.

This is an evidence and archival capability. It does not replace Those Old Times or create a separate historical map.


## 36. Mobility Data Quality Observatory

Extend CMR Data Foundation and Network Change Intelligence with continuous, measurable assessment of CMR's own datasets and approved external feeds.

Evaluate separate dimensions, including geographic coverage, feature completeness, attribute completeness, positional accuracy, topology and connectivity, temporal freshness, source reliability, licence status, verification state, conflicting values, schema validity and update latency.

Examples include missing road links, disconnected pedestrian paths, implausible junction connections, absent accessibility attributes, stale public transport timetables, contradictory platform information, expired restrictions, unverified speed limits, incomplete station facilities and feeds that stop updating.

Generate prioritised review tasks based on user impact, safety relevance, uncertainty, geographic coverage and source age. Track issue creation, assignment, investigation, resolution and regression. Preserve the evidence and exact dataset version that triggered each finding.

A quality score must never hide its component measures or imply that an unreviewed dataset is reliable. Missing data must not be scored as confirmed absence. Do not automatically rewrite authoritative or verified records to satisfy validation rules. External data quality must be assessed within its licence and permitted-use conditions.

This is a governance and quality-control capability within the shared data foundation, not a public rating of authorities or operators.

