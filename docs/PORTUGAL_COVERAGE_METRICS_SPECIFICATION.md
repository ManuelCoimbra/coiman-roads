# Portugal Coverage Metrics Specification

**Status: Approved concept-stage requirements.** Coverage scores must not be published until the methodology and source completeness have been validated.

## 1. Purpose

Measure CMR's actual coverage across mainland Portugal, the Azores and Madeira. This specification complements the Portugal Coverage Plan and Territorial Data Inventory. It does not redefine the geographic scope or claim that all data is available.

## 2. Coverage dimensions

Measure coverage by:
- Geographic unit: NUTS regions where appropriate, districts where relevant, municipalities, parishes, settlements and islands.
- Transport mode: road, rail, public transport, walking, cycling, aviation, maritime, freight and parking.
- Entity type: networks, assets, stops, stations, entrances, services, operators and restrictions.
- Data quality: sourced, licensed, verified, provisional, disputed and unknown.
- Temporal quality: effective date, last verification, update cadence and freshness.
- Functional readiness: Wiki, map display, search, routing, accessibility and offline use.

## 3. Denominators and scope

Every percentage must identify its denominator, reference date, geographic scope, entity definition and exclusions. Do not calculate coverage from the number of records alone when the expected population is unknown. Use authoritative inventories or documented sampling frames where possible.

## 4. Completeness versus quality

Report completeness, positional accuracy, attribute accuracy, freshness, licence readiness and topology validation separately. A record existing in the database does not make it complete or verified. A high record count does not prove geographic coverage.

## 5. Geographic balance

Report mainland, each Azores island, Madeira and Porto Santo separately where sample sizes allow. Avoid national averages that hide islands, rural communities or underserved regions. Small-area statistics require privacy and disclosure review.

## 6. Functional coverage

A road may be documented in Wiki but not mapped at lane level or usable for navigation. Track these states independently. Similarly, a station record does not prove platform mapping, accessible paths or live service integration.

## 7. Sampling and confidence

For sources without a complete inventory, publish sampling method, sample size, confidence interval where appropriate and known bias. Mark estimates as estimates. Do not extrapolate urban completeness to rural or island areas.

## 8. Dashboard and publication

A coverage dashboard should show methodology, source dates, last calculation, missing domains, uncertainty and trend. Preserve historical snapshots so improvements and regressions can be compared.

## 9. Acceptance thresholds

Set thresholds by feature risk and use case. Navigation requires stricter topology, access and freshness thresholds than an encyclopaedia overview. Do not use one universal completeness percentage as a release gate.

## 10. Dependencies

Depends on Portugal Coverage Plan, Territorial Data Inventory, Data Foundation, Data Standards, QA and Mobility Data Quality Observatory.
## 11. Legal toll-benefit coverage

Track the geographic and legal coverage of Portuguese toll rules independently from road-network geometry and tariff completeness.

Coverage records must distinguish general toll-free sections, territorial resident/company exemptions, active vehicle-category exemptions, temporary vehicle-category suspensions, motorcycle discounts, bridge payment/frequency discounts, historical professional transport reductions and account-specific discounts. Report:
- Percentage of legally covered road sections with verified geometry.
- Percentage of active rules with an authoritative current legal source.
- Eligibility-area coverage and boundary-version date.
- Vehicle categories and professional activities for which eligibility has been validated.
- Effective-date, expiry and conditional-termination completeness.
- Tariff and discount calculation validation status.

Do not count an exemption as operationally supported merely because its law is documented. The required segment geometry, user/vehicle eligibility conditions, electronic-device enrolment process and current tariff logic must also be represented and tested. Track the A41/CREP heavy-vehicle exemption separately from the former temporary suspension, and track the A19/A8 classes 3 and 4 suspensions separately. Keep mainland and regional coverage separate where relevant. Preserve historical snapshots when legal scope changes.
