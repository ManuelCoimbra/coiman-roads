# Public Transport Service Data and Disruption Specification

**Status: Concept-stage requirements.** This documentation does not authorise map or navigation implementation.

This file owns public-transport subject coverage, operator data research, timetables, real-time information, service alerts and source validation.

## 4. Public transport as a first-class Wiki subject

Document rail, suburban rail, metro, light rail, trams, buses, coaches, ferries, river services, funiculars, cable cars and other passenger services where present.

Create linked records for:
- Operators and transport authorities.
- Networks, lines, routes, trips and service calendars.
- Stations, stops, platforms, entrances, terminals and interchanges.
- Timetables, fares, accessibility, service alerts and data feeds.

Every station and stop should have a structured record and map location. Give it a full Wiki article when it is popular, a major interchange, historically significant, architecturally notable, unusually designed or operationally complex.

Record official names and identifiers, operator, coordinates, entrances/platforms, served routes, directions, timetable links, accessibility, facilities, interchanges, history, operational status and sources. Do not merge nearby or opposite-direction stops just because their names are similar.

Operator articles should cover service area, network, history, official passenger information, accessibility, fares where verified, data feeds and known limitations.

In the pilot, the Wiki describes the service and links to the operator's official page. It shows no timetables, fares or alerts of its own. This limits what Wiki readers see. It does not remove the records above from the scope of this document.

## 5. Timetable and real-time information

Keep four data types separate:
1. **Scheduled service:** published timetable for a specific service date.
2. **Real-time prediction:** current estimated arrival/departure from an operator or authorised feed.
3. **Observed operation:** timestamped actual arrival, departure or passage.
4. **Service alert:** cancellation, disruption, diversion, closure or other notice.

Never display a scheduled time as live. Never display an estimate as an observed event. Every passenger-facing status must show its source and last update time.

### Source hierarchy

Prioritise:
1. Current official operator or competent transport authority source.
2. Official operator feeds and APIs, such as GTFS, GTFS Realtime, NeTEx or SIRI.
3. Official National Access Point or authority datasets, after checking publication and validity dates.
4. Authorised aggregators with known provenance and update behaviour.
5. Community reports as supplementary evidence only.

A third-party journey planner must not override a newer official operator update. If official sources conflict, record the conflict and timestamps. Do not silently choose a convenient result.

For CP and Fertagus, link to official journey-planning and live-information pages where available. Do not assume an interactive website can be scraped. Obtain an authorised feed, API, licence or permission before automated extraction where required.

### Standards and timetable validation

Prefer GTFS Schedule for routes, stops, trips, calendars and stop times. Use GTFS Realtime for Trip Updates, Vehicle Positions and Service Alerts where supplied. Evaluate NeTEx and SIRI where operators publish them.

Validate feed publisher, version, licence, service dates, timezone, identifiers, calendar exceptions, stop references and geometry. Evaluate schedules against the requested service date, including weekdays, weekends, public holidays, exceptional calendars and overnight services. Respect GTFS service times beyond 24:00 and the Europe/Lisbon timezone, including daylight-saving transitions.

A static GTFS feed provides scheduled data. It does not prove that live vehicle positions or delay predictions are available.

### Freshness and failure handling

Store separately:
- Scheduled time.
- Predicted time and prediction timestamp.
- Actual observed time and observation timestamp.
- Feed publication timestamp.
- Retrieval timestamp.
- Vehicle timestamp, where supplied.
- Source, identifier, feed age and validation state.

Follow current GTFS Realtime best practices. Baseline guidance recommends feed refresh at least every 30 seconds; Trip Updates and Vehicle Positions should generally be no older than 90 seconds, and Service Alerts no older than 10 minutes. These are recommended feed freshness targets, not a promise that every Portuguese operator supplies data at those intervals.

When a feed is stale, malformed, contradictory or unavailable, stop presenting it as live. Fall back to the last valid scheduled timetable, show that live data is unavailable or stale, and display the last successful update. Never extrapolate a delay indefinitely or interpret missing data as on time.

### Early, on-time and late status

Use the operator's published punctuality definition and tolerance when available. Do not assume an alert threshold is the same as an official punctuality definition. CP, for example, documents different delay-alert thresholds for urban and long-distance services.

For a predicted or observed stop event:
- **Early:** earlier than schedule beyond the operator's stated tolerance.
- **On time:** within the operator's stated tolerance.
- **Late:** later than schedule beyond that tolerance.
- **Cancelled:** cancellation confirmed by an authoritative update.
- **Unknown:** no sufficiently fresh and reliable operational information.

If the operator publishes no tolerance, do not claim the service is officially on time. Show a numerical difference such as "2 min earlier than scheduled" or "6 min later than scheduled". If CMR introduces a category, label it as a CMR estimate and document its threshold.

For future stops, show predictions. For past stops, show actual time only when supplied or reliably observed. A vehicle position alone does not prove that it served a stop.

Passenger displays should show scheduled and predicted times separately, delay/early difference, cancellation or disruption, platform/stop bay only when sourced, operator, source type and last update. Never imply precision beyond the feed's actual update rate.

## 6. Service alerts and live disruption intelligence

Public transport records must connect to a wider CMR live disruption system. Track strikes, minimum-service plans, cancellations, delays, signalling and infrastructure failures, diversions, replacement services, station/stop closures, engineering works and timetable changes. Link each alert to the affected operator, line, route, trip, station, stop and service date wherever possible.

Keep these information types distinct:
- Published timetable for the relevant service date.
- Real-time prediction from an operator or authorised feed.
- Observed arrival/departure or vehicle movement.
- Official operator/authority service alert.
- News report.
- User-submitted report.
- AI-generated assessment based on cited evidence.

An alert must include source, publication time, retrieval time, event time where known, last verification, validity period, affected services, confidence and status. A single user report can produce a provisional, clearly labelled warning, but must not be presented as confirmed. Corroborate reports, detect duplicates, preserve conflicting evidence and recheck incidents before marking them resolved.

AI may extract and correlate incidents from authorised sources, identify affected services and explain likely journey impact. It must not invent a delay, cancellation, cause, reopening time or affected route. Do not scrape operator websites or news content without permission. Use official feeds, APIs, open data or licensed sources.

Navigation must use current service alerts and sufficiently fresh predictions when checking transfer feasibility. If live information is stale or unavailable, state that clearly and fall back to the published timetable without implying that the service is on time.

See docs/LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md for source hierarchy, user reports, incident lifecycle, route impact, recurring journeys, privacy and consent requirements.

## Portugal operator research matrix

Research each operator individually. Initial candidates include CP, Fertagus, Carris Metropolitana/TML, Carris, Metropolitano de Lisboa, Metro do Porto, STCP, UNIR, Transtejo Soflusa, Transportes Colectivos do Barreiro, Metro Transportes do Sul, regional and island operators in the Azores and Madeira, and other municipal, intermunicipal and private operators.

For each, record whether CMR can access:
- Official scheduled timetable.
- Static GTFS, NeTEx or equivalent.
- GTFS Realtime Trip Updates.
- Vehicle Positions.
- Service Alerts.
- SIRI or another real-time API.
- Official live website/app information only.
- No reliable current source.

Also record current URLs, licence, permitted use, geographic and route coverage, update cadence, last verified date, known gaps and contact/permission status. Do not claim real-time availability without verifying the actual current feed.

Research leads already identified:
- CP has an official real-time information service on its website and app, including service status, delay alerts and platform information.
- Carris Metropolitana publishes GTFS and an open API with network, planned schedules, service alerts and equipment data. Its public coverage page lists Service Alerts and Vehicle Positions, but does not list Trip Updates as available in that snapshot.
- Metropolitano de Lisboa publishes GTFS and an API for waiting times, stations and line status.
- The Portuguese NAP describes STePP as a source of public transport stops and routes, with planned timetable availability evolving.
- A public TML coverage page lists scheduled GTFS for CP and several operators, while showing real-time availability as TBD for many.
- Fertagus publishes an official timetable and journey-planning page. A public real-time API has not yet been verified.

These findings are research snapshots, not permanent guarantees. Recheck sources before integration.
