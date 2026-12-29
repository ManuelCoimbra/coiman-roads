# Live Disruption Intelligence and Personal Journey Alerts

**Status: Concept-stage requirements. This document does not authorise production integrations, background tracking, map implementation or navigation implementation. All integrations require source, licence, privacy and security review.**

## 1. Purpose

CMR Navigation must understand the current and planned operational state of roads and public transport. Routing based only on static road geometry and published timetables is insufficient.

The system should detect, verify, classify and communicate disruptions using:
- Official road and transport authority information.
- Operator websites, applications, APIs and authorised data feeds.
- Publicly available news and publisher feeds where use is permitted.
- Weather, emergency and civil-protection information where relevant.
- Voluntary reports submitted by CMR users.
- AI-assisted correlation, classification, summarisation and impact analysis.

The system must distinguish confirmed facts, official forecasts, credible reports and AI-generated assessments. AI must never invent an incident or present an unverified claim as confirmed.

## 2. Disruption coverage

### 2.1 Roads
Cover, where sources provide sufficient detail:
- Full and partial road closures.
- Accidents and vehicles obstructing the carriageway.
- Roadworks, lane closures and temporary traffic management.
- Congestion and unusual traffic conditions.
- Flooding, landslides, fallen trees, fires, strong winds, snow and other hazards.
- Bridge, tunnel, ferry and access restrictions.
- Special events, demonstrations and planned traffic restrictions.
- Toll, access and vehicle-class restrictions that affect route feasibility.

Each incident should identify the affected road or segment, direction and carriageway where known, affected lanes or access points, geographic extent, start time, expected end or review time, severity, source, confidence and last verification.

### 2.2 Public transport
Cover rail, suburban rail, metro, light rail, tram, bus, coach, ferry and other supported modes:
- Strikes, partial strikes and minimum-service plans.
- Cancellations, short-running, diversions and replacement services.
- Delays and unreliable headways.
- Signalling, power, rolling-stock and infrastructure failures.
- Station, platform, stop and interchange closures.
- Timetable changes, engineering works and planned service reductions.
- Missed connections and disruption propagation across transfers.

An incident should reference affected operators, lines, routes, trips, stops, stations and service dates wherever possible. Distinguish an operator-wide notice from a disruption affecting only selected trips or sections.

### 2.3 Planned and unexpected incidents
Support advance notices published days or weeks before an event, as well as incidents discovered while they are happening. Planned notices must have a validity period and must be rechecked before the affected journey.

## 3. Source collection and source hierarchy

Use official and authorised sources first. Potential Portuguese sources include:
- Infraestruturas de Portugal traffic-control information and road alerts.
- Road concessionaires and motorway operators.
- GNR, PSP, ANEPC and competent municipal authorities.
- CP service warnings and real-time train information.
- Fertagus official notices and authorised live-information services.
- TML and Carris Metropolitana open data and service alerts.
- Carris, Metropolitano de Lisboa, Metro do Porto, STCP, Transtejo Soflusa and other operators.
- Portuguese National Access Point and official transport datasets.
- Official weather and civil-protection services.

Research each source independently. Record its authority, coverage, format, licence, update cadence, publication timestamp, retrieval timestamp, permitted retention and redistribution, reliability history and known gaps.

Source preference:
1. Current official authority or operator alert/feed.
2. Authorised official API or real-time feed.
3. Official website or application notice.
4. Competent emergency or municipal authority.
5. Reputable news publisher with clear attribution and publication time.
6. CMR user reports with evidence and corroboration.
7. AI inference based on multiple independently sourced signals.

This is a preferred evidence hierarchy, not a rule to discard a credible eyewitness report. User reports may provide the first warning, but must be labelled unconfirmed until corroborated. A newer official correction must update or supersede earlier information.

Do not scrape sites, bypass access controls or republish protected content without permission. Prefer APIs, RSS/Atom feeds, open data, licensed news feeds and written agreements. Store concise factual metadata and links where full-text reuse is not permitted.

## 4. AI monitoring and event processing

AI may:
- Monitor authorised feeds and indexed news sources.
- Detect likely road, rail and public-transport incidents.
- Extract location, direction, time, duration, affected services and source.
- Translate and normalise notices while retaining the original source.
- Detect duplicate reports and cluster references to the same event.
- Compare reports with operator alerts, traffic observations and user submissions.
- Estimate which road segments, routes, stops and transfers may be affected.
- Summarise the incident in plain language.
- Recommend checking alternatives and calculate alternative journeys using validated operational data.

AI must not:
- Invent closure points, reopening times, delay values or affected services.
- Treat an article's publication time as the incident start time without evidence.
- turn speculation or a single uncorroborated post into a confirmed incident.
- silently overwrite an operator's current service status.
- claim an incident has ended solely because a news article is old.
- issue an alternative route that violates road restrictions or uses unverified infrastructure.

Every AI-produced assessment must retain its supporting source references, timestamps, confidence, model/task provenance where appropriate and human-review state for high-impact cases.

## 5. Incident record and lifecycle

A common incident record should include:
- Stable incident ID and incident type.
- Transport mode and affected operator/authority.
- Affected road segments, directions, lanes, routes, trips, stops and stations.
- Geometry or location with an accuracy/uncertainty field.
- Start time, detection time, expected end, review time and actual resolution time where known.
- Severity and practical impact.
- Status: reported, unverified, corroborated, officially confirmed, active, partially resolved, resolved, expired, rejected or disputed.
- Evidence class: official, authority, operator, news, user report or AI assessment.
- Source URL/ID, publisher, original publication time, retrieval time and last checked time.
- Confidence, corroboration count and contradictory evidence.
- User-facing summary and language.
- Change history and reason for every status transition.

Keep the incident's event time separate from publication and retrieval times. Do not automatically expire a serious incident without a recheck. If an update becomes stale, label the information as stale or status unknown rather than assuming normal operation.

Deduplicate reports by location, time, event type and affected service. Preserve independent evidence links even when reports are merged.

## 6. User reports

Allow users to report:
- Road closures, accidents, hazards, queues and temporary restrictions.
- Train, bus, metro or ferry delays, cancellations, crowding and service interruptions.
- Incorrect operator information or a disruption that has not yet appeared in official channels.

A report should capture only the information needed: event type, approximate location or selected road/stop, time observed, direction/service, optional short description and optional photo. Explain what location and media data will be collected before submission.

Support report states such as submitted, awaiting corroboration, corroborated, official confirmation received, rejected and expired. Ask other users nearby or travelling on the affected service to confirm only when useful and with appropriate notification controls.

Safeguards:
- Rate limits, spam detection and duplicate clustering.
- Abuse reporting and moderation.
- Evidence and source provenance.
- Protection against malicious false closures and coordinated manipulation.
- No public display of a reporter's identity or precise live location by default.
- Retention limits for raw submissions and media.
- A correction and appeal process.

A user report can trigger a provisional warning when the potential risk is significant, but the interface must clearly say it is user-reported and unconfirmed. Never let an unverified report silently block all routes.

## 7. Disruption confidence and presentation

Keep severity and confidence separate. A potentially dangerous incident can be high severity but low confidence.

Suggested confidence states:
- **Officially confirmed:** current operator or competent authority confirmation.
- **Corroborated:** multiple independent reliable sources agree.
- **Reported:** one credible source or user report, not yet corroborated.
- **Uncertain:** sources conflict or location/time is unclear.
- **Stale:** evidence has not been refreshed within the source-specific freshness target.
- **Resolved:** authoritative or sufficiently strong evidence supports resolution.

Display the source, last update and confidence in incident details. Use wording that distinguishes confirmed closure from a possible obstruction or reported delay. Visual indicators must not rely on colour alone.

## 8. Routing and journey impact

When an active or planned incident affects a route:
- Recalculate the route using the affected road or service constraints.
- Exclude confirmed closed segments and unavailable services.
- Consider direction, time window, vehicle restrictions and partial closures.
- Recalculate multimodal transfer feasibility when a delay or cancellation affects a connection.
- Show the reason for an alternative and identify which incident caused it.
- Show the data timestamp and confidence used for the recommendation.
- Offer a route that avoids a merely reported incident only when safe and reasonable, while explaining the uncertainty.
- Never route through a closed, abandoned or unverified road or station.

Road traffic estimates, public-transport predictions and scheduled timetable values must remain separate inputs. An alternative must not be presented as guaranteed.

## 9. Consent-based usual journeys

CMR may offer optional personal journey memory to warn users about recurring journeys. It is disabled by default and requires explicit, informed consent.

Support two separate modes:
1. **Manually saved journeys:** the user enters origin, destination, mode, usual days and departure/arrival window.
2. **Automatic journey suggestions:** the user separately opts in to on-device or account-based detection of recurring journeys. Do not infer consent from ordinary navigation use.

The user must be able to:
- Review, edit, pause and delete saved journeys.
- Choose which days and time windows matter.
- Choose transport modes and acceptable alternatives.
- Set alert lead time, quiet hours and disruption severity.
- Disable automatic detection while keeping manually saved journeys.
- Export or delete the stored journey profile.
- Withdraw consent at any time without losing unrelated CMR functionality.

Collect the minimum data needed. Prefer local processing and storage where practical. If synchronisation is offered, encrypt data in transit and at rest, restrict staff access, document retention and deletion, and never sell journey histories or use them for advertising. Do not expose home/work locations or movement patterns to other users.

Do not retain a continuous location trail merely to identify a recurring journey. Where automatic detection is approved, derive a recurring route profile from the minimum necessary observations and discard raw location traces promptly under a clearly documented retention policy. The exact design requires a privacy impact assessment and project-owner approval.

## 10. Day-before and same-day notifications

For a consented usual journey, CMR should check known planned disruptions the previous day and send an alert when the disruption is likely to affect the user's selected time window.

The alert should state:
- The saved journey and affected section.
- The disruption, source and confirmation state.
- The relevant date and time window.
- Whether it is planned or unexpected.
- Expected impact and uncertainty.
- Suggested alternatives and their estimated time/cost where reliable data exists.
- When the information was last checked.

Send a day-before alert only when the evidence is sufficiently relevant and useful. Recheck the incident on the travel day and before departure. Send updates when the situation materially changes, such as a new closure, cancellation, worsening delay, revised reopening estimate or restored service.

Avoid alert fatigue. Deduplicate notifications, group related incidents and respect quiet hours. Allow urgent safety alerts to use a separately configurable policy. Never promise that a route will remain clear.

## 11. Privacy, security and governance

Personal journey profiles and location histories are sensitive behavioural data. Before implementation:
- Complete a GDPR and privacy impact assessment.
- Define lawful basis, explicit consent wording, purpose limitation and retention periods.
- Minimise location precision and raw trace retention.
- Provide access, correction, export, deletion and consent withdrawal.
- Separate account identity from incident reports where possible.
- Apply encryption, access controls, audit logs and breach procedures.
- Review processor, hosting, analytics and notification providers.
- Do not use personal journey histories to train models unless separately and explicitly authorised with a lawful basis.
- Do not sell or share individual journey histories with advertisers or unrelated third parties.

Security and privacy review is mandatory before any background location collection or recurring-route detection is enabled.

## 12. Reliability and operational metrics

Measure:
- Source polling success and feed age.
- Time from official publication to CMR detection.
- Time from first user report to corroboration.
- False-positive and false-negative rates.
- Duplicate incident rate.
- Incorrectly unresolved or prematurely expired incidents.
- Accuracy of affected-road and affected-service matching.
- Alert usefulness, dismissal and opt-out rates.
- Alternative-route feasibility and actual travel-time error where measurable.

Do not optimise only for speed. A fast false alert can cause users to miss a train or take an unsafe detour.

## 13. Portugal-first research plan

Prioritise AML because of its complex road and public transport network. Research:
- IP and motorway concessionaire traffic restrictions.
- CP Lisboa urban services and strike/minimum-service notices.
- Fertagus service notices, real-time train positions and arrival predictions.
- Carris Metropolitana/TML schedules, alerts and vehicle data.
- Metropolitano de Lisboa, Carris, Transtejo Soflusa and other relevant operators.
- Official emergency, police, municipal and civil-protection alerts.
- Licensed and permitted news feeds covering road and transport incidents.

Then expand the source matrix to the rest of mainland Portugal, the Azores and Madeira. Spain is the next planned country after the first Portugal update and requires a separate source, legal and operator assessment.

## 14. Approval gates

The project owner must approve:
- Source providers and automated collection methods.
- News monitoring providers and permitted content retention.
- Incident confidence and severity rules.
- User-reporting and moderation policies.
- Privacy design and retention periods.
- Any automatic or background location processing.
- Consent wording and notification defaults.
- Production integration and operational responsibilities.

This specification defines intended behaviour. It does not authorise implementation, paid API use, background tracking or collection of personal location data.

## Planned works coordination

Where authorised schedules and notices exist, link roadworks, railway possessions, utility works, public-transport changes and major events to affected network entities and time windows. Identify possible spatial and temporal conflicts, overlapping detours, access impacts and service dependencies as review candidates. Preserve the originating authority/operator notice, planned and actual dates, retrieval time, status and confidence. CMR must not imply that it approves, schedules or controls works. Official authority and operator notices remain authoritative. Do not expose confidential utility, procurement or security-sensitive operational information.

Emergency and evacuation planning may reuse disruption, climate and network data for preparedness scenarios. During an active incident, official civil-protection instructions take precedence. CMR analysis must not issue evacuation orders or promise that a route is safe.

## Aviation and airport disruption coverage

Extend disruption intelligence to passenger-facing flight and airport events from authorised sources, including delays, cancellations, diversions, terminal or gate changes, airport closure, published runway or facility restrictions, baggage disruption and airport ground-access problems. Preserve airline, airport, authority, news and user-report provenance as separate evidence classes. Distinguish scheduled, predicted, confirmed and observed states. Recalculate the complete journey when a flight or its ground connection changes. Never turn aviation notices into pilot instructions or flight-safety assessments. See section 38 of the Additional Mobility Services specification.

## Cross-mode disruption coverage

The disruption model must cover the complete journey across roads, rail, metro, bus, coach, ferry, passenger aviation, walking and cycling connections. Include flight cancellations, delays, diversions, airport and terminal closures, ferry cancellations, port restrictions, missed intermodal connections and disruption to airport or port ground access when authorised sources provide the information.

A disruption to one mode may make a connection in another mode infeasible. Recalculate the complete itinerary while distinguishing protected connections from separate-ticket self-transfers. Keep official operator status, authority notices, forecast impact, news reports, user reports and AI inference separate. Never infer that a flight or ferry is operating normally because no alert is available.

## Cross-sector disruptions affecting mobility

Extend incident correlation to public-facing disruptions outside transport when they materially affect journeys or access to essential destinations. Examples include power failures affecting traffic signals, railway systems, lifts, charging networks or public lighting; water or infrastructure failures causing road closures; severe weather and environmental events; public-building or campus closures; major public events; and confirmed telecommunications outages that affect passenger information or emergency communications. Only include incidents from competent authorities, operators or sources whose use is permitted. Keep the underlying utility or facility incident separate from its verified mobility consequences. Never expose sensitive network topology, control systems, vulnerabilities or operational telemetry. Do not infer a utility outage from a service failure alone. Record affected area, source, issue time, retrieval time, confidence, confirmed impact and expiry or recheck time. The wider territorial domain model is defined in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Environmental and infrastructure-related mobility impacts

Extend disruption detection and routing impact analysis to verified road-flooding, drainage failure, vegetation obstruction and weather-related access events. Keep the underlying hazard or asset report separate from its confirmed effect on a road, path, stop or service. A flood-risk polygon, drainage asset, tree inventory or weather forecast does not by itself establish an active disruption.

For each operational impact, retain the affected network entity and direction where known, event and detection times, expected review or end time, source, confidence, evidence class and last verification. Distinguish official warning, modelled hazard, user report, observed condition and authority-confirmed closure. A stale report must become stale or unknown, not silently remain active or be treated as resolved.

## Ferry and maritime passenger disruptions

Apply the existing public-transport incident lifecycle to passenger ferries and other supported maritime services. Cover cancellations, delays, timetable changes, terminal closures, berth changes, weather restrictions and missed connections where official or otherwise authorised sources provide evidence. Link incidents to the operator, route, sailing, terminal and affected connections where identifiers exist.

Recalculate multimodal journeys when a ferry disruption affects road, rail, bus, walking or island connections. Distinguish scheduled departure, predicted departure, observed movement and confirmed operator status. Absence of an alert does not establish that a sailing is operating normally. Keep official operator notices authoritative and retain the original publication and retrieval timestamps.
