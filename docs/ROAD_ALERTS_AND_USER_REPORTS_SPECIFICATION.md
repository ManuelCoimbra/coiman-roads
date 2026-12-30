# Road Alerts and User Reports Specification

**Status: Concept-stage requirements.** This documentation preserves the approved concept scope. It does not authorise production integrations, background tracking, paid services or implementation.

This file owns the travel alert catalogue, road and public-transport event reports, report verification and moderation requirements.

## 7. Alert catalogue

Build a common alert framework with categories, severity, confidence, source, timestamp, affected geometry/service and user controls.

### 7.1 Road and driving alerts
- Posted speed limit change.
- Current speed above limit.
- Average speed projected to exceed the limit.
- Fixed speed camera and average-speed enforcement zone.
- User-reported mobile camera, clearly labelled and time-limited.
- Accident, stopped vehicle, debris, animal or object on road.
- Road closure, lane closure, roadworks and temporary traffic management.
- Congestion, queue, sudden braking or stopped traffic where reliable detection exists.
- Flooding, ice, snow, high winds, fire, landslide and other hazards.
- Toll, low-emission zone, restricted access or vehicle-class restriction.
- Fuel or charging station price change, closure or unavailable service.
- Parking availability or tariff restriction where reliable live data exists.
- Vehicle-specific efficiency advice, only when safe and legal.

### 7.2 Public transport alerts
- Strike, partial strike and minimum-service operation.
- Cancellation, delay, short-running and diversion.
- Signalling, power, rolling-stock or infrastructure failure.
- Platform, station, stop or interchange change/closure.
- Missed or at-risk connection.
- Replacement bus or alternative operator.
- Fare change, ticket validity or disruption-related refund information where officially supported.

### 7.3 Walking, running and cycling alerts
- Closed or inaccessible paths.
- Unsafe crossings, works and temporary diversions.
- Surface hazards, flooding, poor lighting or access restrictions where reliable.
- Route gradient and surface suitability.
- Running-specific pace and estimated arrival.
- Restrictions on pedestrian/cycle access.

### 7.4 General and user-personalised alerts
Users can select alert categories, severity thresholds, notification channels and quiet hours. Alerts must not distract drivers. Configure audible warnings to be concise, prioritise immediate safety and avoid repeated announcements for the same event.

## 8. Waze-style user reports

Provide a user-reporting interface for road and transport events, including:
- Accident.
- Stopped vehicle or obstruction.
- Hazard on road.
- Traffic or unexpected queue.
- Road closure or roadworks.
- Mobile camera report where lawful.
- Public transport delay, cancellation or disruption.
- Incorrect map, speed limit or service information.

Reports must include event time, approximate location, direction or affected service, category and optional evidence. Do not publish reporter identity or precise live location by default.

Use rate limits, reputation signals, corroboration, duplicate clustering, moderation, abuse reports and expiry/recheck rules. A single report may produce a clearly labelled provisional alert when useful. It must not silently become an official or confirmed fact. Show the source and age of reports. Do not let a malicious report silently close a road in routing.

Voice reporting and audio alerts may be explored, but any interaction while driving must minimise distraction and comply with applicable law. Prefer a small set of spoken commands and short confirmation prompts. Do not require typing while the vehicle is moving.
