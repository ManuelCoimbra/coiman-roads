# Testing, Acceptance and Quality Assurance Specification

**Status: Approved concept-stage requirements.** This defines quality gates, not a claim that tests or infrastructure already exist.

## 1. Purpose

Provide repeatable evidence that CMR features meet functional, geographic, operational, accessibility, privacy and security requirements before release.

## 2. Test strategy

Use layered testing: unit, component, contract, integration, end-to-end, regression, performance, accessibility, security, data-quality, geographic and operational recovery tests. Every test must have an owner, purpose, expected result and reproducible environment.

## 3. Geographic and topology tests

Validate coordinate reference systems, geometry validity, positional accuracy, topology, level separation, one-way direction, turn restrictions, barriers, access permissions and connectivity. A geometric crossing must not create an invalid connection. Test bridges, tunnels, roundabouts, motorway ramps, railway crossings, station pathways and ferry/flight transfer boundaries.

## 4. Routing and transport tests

Maintain reference journeys for every supported mode and representative region. Test closures, restrictions, vehicle profiles, service calendars, timetable exceptions, time zones, DST, transfers, missed connections, stale real-time feeds, fare calculations and route alternatives.

A confirmed closure must never be traversed. Unknown access must not be treated as permission. A historical or What If? segment must never enter active routing.

## 5. Data and provenance tests

Check mandatory source fields, licences, publication and retrieval dates, effective periods, confidence, verification state, stable IDs, history and lineage. Test duplicate records, source conflicts, schema drift, partial imports and rollback.

## 6. User experience and accessibility tests

Test primary journeys on each supported platform and screen size. Include keyboard, screen reader, text scaling, contrast, reduced motion, touch target and alternative map access. Validate loading, offline, stale-data, permission-denied and provider-failure states.

## 7. Security and privacy tests

Test authentication, authorisation, session handling, input validation, rate limits, secret exposure, dependency risks, data export and deletion. Verify consent defaults and ensure private travel data cannot appear in public outputs.

## 8. Performance and resilience tests

Measure startup, search, route calculation, map rendering, memory, battery, storage, network use and recovery. Test weak connectivity, provider outage, corrupted cache, interrupted download and backup restoration.

## 9. Acceptance criteria

Every feature specification must include:
- Preconditions and supported scope.
- Main success paths.
- Failure and degraded paths.
- Data and licence assumptions.
- Measurable quality thresholds.
- Required human review.
- Known limitations.
- Test evidence and owner sign-off.

Thresholds must be set from user needs, risk and measured baselines. Do not invent universal numerical targets before benchmarking.

## 10. Defect severity and release blocking

Classify defects by user impact, safety, legal exposure, data integrity, privacy and availability. Critical routing, privacy, security, legal-access and data-corruption defects block affected releases. Record accepted exceptions, mitigation and expiry.

## 11. Traceability

Link requirements to tests, results, defects and release decisions. Keep test datasets licensed and reproducible. Separate synthetic test data from real personal information.

## 12. Dependencies

Applies to every product and shared service. Security verification should reference OWASP ASVS where applicable; web accessibility testing should reference WCAG 2.2.
