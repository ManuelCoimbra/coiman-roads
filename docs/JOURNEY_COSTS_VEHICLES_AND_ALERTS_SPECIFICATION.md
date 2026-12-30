# Journey Costs, Vehicle Profiles and Travel Alerts

**Status: Concept-stage requirements. This document does not authorise production integrations, background tracking, paid services or implementation of enforcement-camera features.**

## 1. Purpose

CMR Navigation should compare journeys by travel time, total monetary cost, reliability, accessibility and user preferences. Cost is a core routing dimension, not an optional estimate shown after route selection.

Initial priorities:
1. Private car.
2. Public transport, especially multimodal journeys in Portugal's AML.
3. Walking and running.
4. Cycling and micromobility.
5. Taxi and TVDE services.
6. Other country-specific and future modes.

A journey may combine modes. The user must be able to compare fastest, cheapest, lowest-cost-per-person, lowest-emission where reliable data exists, and balanced options.

## 2. Journey cost engine

Calculate and itemise all applicable costs, with source, timestamp, assumptions and confidence.

### 2.1 Private car
- Tolls, including entry/exit, vehicle class, payment method and time-dependent or concession-specific rules.
- Fuel, including fuel type, litres consumed, station price and estimated refuelling cost.
- Electric charging, including energy, time, session, operator, roaming, idle/occupancy and applicable taxes or fees.
- Parking, including tariff zone, duration, operating hours, maximum stay, resident restrictions and private-car-park prices.
- Ferry or vehicle transport charges where applicable.
- Optional vehicle wear estimate only if the user enables it and the methodology is transparent.

Show one-way and return cost. Where useful, show per-person cost based on passenger count. Distinguish unavoidable route costs from optional costs such as parking.

### 2.2 Public transport
Calculate the fare for the actual operator, zones, route, travel date, passenger category, discount entitlement, ticket medium and transfer rules. Consider:
- Single tickets, return tickets, passes, multi-operator products and 24-hour tickets.
- Fare caps and integrated tickets where officially supported.
- Free or discounted travel eligibility only when the user has configured the relevant entitlement.
- Reservations, supplements, luggage, bicycle or other additional charges where applicable.
- Different fare products for the same journey and the break-even point between them.

Do not assume that the cheapest single ticket is the cheapest option for a user's full day or month. Compare the user's existing pass or stored fare products where the user has supplied them.

### 2.3 Walking and running
Normally show zero direct fare. Allow optional user-defined costs such as paid access, lockers or transit connections. Running and walking must have separate pace and accessibility assumptions. Do not treat running as merely faster walking.

### 2.4 Taxi and TVDE
Where legally and technically available, estimate fare ranges using authorised provider APIs or published tariff structures. Include base fare, distance, duration, booking fees, tolls, surge/dynamic pricing and waiting time where exposed. Label estimates clearly and never present a quote as a guaranteed final fare.

### 2.5 Cost transparency
Every result should show:
- Total estimated cost and currency.
- Itemised components.
- Cost per person where applicable.
- One-way and return totals.
- Data source and last update.
- Whether the value is exact, quoted, tariff-derived or estimated.
- Assumptions and excluded costs.

Do not mix current prices with stale tariffs without an explicit stale-data label. If a cost cannot be established, show it as unknown rather than zero.

## 3. Price and tariff data sources

For Portugal, research and prioritise:
- Toll concessionaires and official toll calculators/tariffs.
- DGEG fuel-price publications and authorised station-level price datasets.
- Mobi.E and charging-point operators for charging prices and availability.
- ERSE and electricity suppliers for relevant household or contract tariffs when users choose home charging estimates.
- Official public transport operators, TML and the National Access Point for fares and fare products.
- Municipalities and parking operators for on-street and off-street tariffs.
- Licensed taxi/TVDE providers or published regulated tariffs.

For each source record coverage, licence, update cadence, validity period, vehicle class or fare assumptions, API/feed access, permitted retention and last verification. Use APIs and licensed/open datasets where possible. Do not scrape or redistribute protected content without permission.

Prices are time- and location-sensitive. Store effective-from and effective-until dates, retrieval time and source publication time. Retain historical prices for journey-cost history, clearly labelled by date. Never silently substitute a national average for a local station or parking tariff.

## 4. Vehicle profiles

Allow users to create one or more vehicle profiles. The profile should include:
- Manufacturer, model, model year and generation.
- Exact trim and engine/motor variant where known.
- Fuel or energy type, transmission and drivetrain where relevant.
- Official or user-entered consumption/efficiency figures.
- Tank or usable battery capacity when relevant.
- Optional vehicle class for toll calculation, including height/axle/category requirements where applicable.
- Optional user-specific efficiency calibration.

Do not require a VIN. Do not infer an exact engine or trim from model and year alone. Ask the user to confirm ambiguous variants. Store only information needed for estimates.

For combustion vehicles, estimate fuel use by road segment and speed profile, considering vehicle-specific efficiency curves where reliable data exists, road type, gradient, traffic, stop/start behaviour, load and weather only where supported. For electric vehicles, estimate energy use with speed, gradient, temperature and vehicle-specific efficiency where reliable data exists.

A vehicle profile must distinguish manufacturer figures, independent test data, modelled estimates and the user's measured consumption. Allow calibration from voluntary fuel purchases, charging sessions or trip totals. Do not claim precise vehicle physics when only generic data is available.

## 5. Segment-level speed and efficiency profile

With explicit opt-in, CMR may learn the user's typical speed and energy/fuel consumption on different road segments or road classes. The purpose is to improve ETA and cost estimates, not to encourage speeding.

Requirements:
- Use legally compliant speed limits and vehicle restrictions as hard constraints.
- Record speed distributions by segment and time context only when necessary and consented.
- Distinguish free-flow observed speed from congestion and from the legal speed limit.
- Do not use a user's historical speeding behaviour as a recommended target.
- Explain that vehicle consumption often changes with speed and driving conditions, using calibrated estimates rather than universal claims.
- Offer an efficient-speed suggestion only when it remains within the legal limit and safe conditions.
- Compare the estimated time and fuel/energy cost of legal alternatives.
- Provide controls to inspect, pause, reset and delete learned profiles.
- Prefer on-device aggregation and short retention of raw location/speed traces.

## 6. Speed-limit and enforcement awareness

CMR may provide safety-oriented speed information:
- Posted speed limits and their effective location/direction.
- Temporary speed restrictions and variable limits.
- Fixed speed cameras and average-speed enforcement sections where publication and reuse are lawful.
- School zones, roadworks, dangerous bends and other context-specific restrictions where reliable.
- A current-speed display and configurable overspeed warning.
- Average-speed monitoring over the full enforcement section.

For average-speed sections, calculate the vehicle's elapsed time and average speed across the complete section, accounting for the legally applicable limit and any known limit changes. Warn early if current driving makes it likely that the average will exceed the limit. The advice must be to reduce speed safely and remain within the applicable limit for the rest of the section.

Never recommend briefly slowing down to manipulate an average-speed measurement, then accelerating above the limit. Never provide tactics for evading, defeating or exploiting enforcement systems. Do not imply that a short speed reduction erases earlier speeding. If the section's legal limit or measurement boundaries are uncertain, do not calculate a definitive enforcement result.

Fixed and average-speed camera records must be sourced, dated, direction-specific and verified. Do not imply that a camera is active unless this is confirmed. Mobile camera reports are temporary, uncertain user reports unless confirmed by an authorised source. Their presentation must comply with local law and must never encourage speeding between enforcement points.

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

## 9. Route comparison and total journey value

Allow comparison by:
- Fastest.
- Cheapest.
- Lowest total cost including tolls, fuel/charging and parking.
- Public transport fare.
- Lowest walking/running time.
- Fewest transfers.
- Most reliable based on evidence.
- Balanced time and cost.

For car routes, show the cost effect of toll avoidance and legal speed choices. A route that avoids tolls may consume more fuel or time; display the trade-off. For public transport, compare available fare products and disruption risk. For multimodal journeys, include access/egress, transfers, parking at stations and first/last-mile cost where data exists.

Do not optimise only for money. Let the user set priorities and constraints. Never recommend illegal speeding, unsafe driving or access through a closed/restricted road to save time or money.

## 10. Consent and privacy

Vehicle profiles are optional. Learned driving patterns, speed histories, travel routines and location traces require clear purpose and appropriate consent.

- Manual vehicle entry must work without location tracking.
- Learning segment-level speed/efficiency profiles must be separately opt-in.
- Explain exactly which location, speed and vehicle data is collected and why.
- Prefer on-device processing and aggregated segment statistics.
- Do not retain continuous raw traces longer than necessary.
- Provide review, pause, reset, export and deletion controls.
- Do not expose individual driving profiles to other users.
- Do not sell driving or journey profiles or use them for advertising.
- Complete GDPR/privacy impact assessment before background collection.
- Do not use personal driving data to train models unless separately and explicitly authorised with a lawful basis.

## 11. Accuracy, freshness and evaluation

For each price, tariff, speed limit, camera, incident and estimate, record source, effective date, retrieval time, confidence and verification state. Measure stale-price rate, fare calculation accuracy, toll calculation accuracy, fuel/energy estimate error, ETA error, alert precision, false-positive reports and notification usefulness.

Display uncertainty and ranges when exact calculation is not possible. A live station price, charging tariff, parking occupancy or TVDE quote must never be shown as current if the source is stale.

## 12. Portugal-first implementation research

Prioritise:
- Mainland Portugal, Azores and Madeira.
- AML first for integrated public transport, CP, Fertagus, Carris Metropolitana, Metro de Lisboa, Carris and ferry services.
- Toll tariffs and vehicle classes across concessionaires.
- DGEG fuel data and station-level prices.
- Mobi.E charging costs and charging point tariffs.
- Municipal on-street parking datasets, including EMEL, plus private car parks.
- Official fare products and validity/transfer rules for operators.
- Official speed-limit, camera and enforcement-zone information where publication and reuse are lawful.

Spain follows the first Portugal update. Reassess local toll, fuel, charging, fare, parking, privacy and enforcement rules independently for each country.

## 13. Approval gates

The project owner must approve data providers, licences, vehicle-efficiency methodology, alert catalogue, user-report moderation, speed-camera data policy, voice interaction, personal data processing and production integrations. Automatic speed-profile learning and background location processing require a separate privacy and security approval.

This document defines intended product behaviour. It does not authorise production implementation, paid API use, background tracking or any enforcement-evasion functionality.

## 14. Conditional multi-stop journeys

Journey costing and vehicle-efficiency calculations must support complete journeys with multiple ordered stops. Drivers may have different recurring plans for the same origin and destination depending on passengers, day, purpose or other conditions.

A saved plan may include passenger drop-offs/pick-ups, school, university, work, shopping, appointments, refuelling, charging and parking. Each stop can have a purpose, optional time window, expected dwell time, access point and mandatory/optional status. For example, a home-to-university trip may include a school drop-off on days when a family member travels with the driver. On other days, the driver may go directly to the university. Let the driver save both variants and select or confirm the appropriate one.

Recalculate the complete journey's ETA and arrival windows, distance, tolls, fuel/energy use by segment, refuelling/charging needs, parking and public transport costs, disruption exposure, transfer feasibility and total cost. Include dwell time. Keep the driver's stated stop purpose distinct from an automatically suggested purpose. Automatic pattern learning requires separate explicit opt-in, must remain reviewable and editable, and must not silently add or remove stops. Never infer passenger identity through contacts, messages, microphones or cameras.

## 15. Petrol station and pump-level fuel data

Fuel-cost routing must use station-level prices and, where verified, individual pump data. A petrol station is a structured destination, not merely a point on the road network.

For each station, capture operator, location, entrance/exit, opening hours, operational status, fuel products and grades, price per litre, payment methods, service model, access restrictions and facilities. Distinguish grades and formulations such as petrol 95/98 and standard or additivated diesel where sold.

Where reliable data exists, map individual pump islands and dispensers, stable IDs, products/grades per dispenser, nozzle positions, vehicle approach direction, internal circulation, one-way lanes, restrictions and out-of-service status. Do not infer pump-specific product availability from a station's general product list.

Use the confirmed vehicle profile to exclude incompatible fuel products. Recommend stations using compatibility, current verified price, estimated refuelling cost, route detour, expected arrival time, opening status, access and user preferences. Consider the correct side of divided roads and legal access. Show unit price, source and freshness. Do not present an old price or regional average as the current station price.

Calculate precise refuelling quantity or total only when remaining fuel/range and consumption data support it. Unknown fuel availability or pump occupancy must remain unknown. If pump-level geometry is verified, route from the station entrance to a compatible pump area and then to the exit using internal circulation. Do not claim a pump is free without a fresh authorised availability source. Keep pump-level guidance unavailable where geometry or product assignments are unverified.

Every station, product, price and pump record requires provenance, licence, effective date, retrieval time, verification status, confidence and update history. Prefer official operator data and authorised or licensed feeds. Do not scrape protected sources.
## 16. Transport pass and ticket wallet

The optional passenger wallet must model the support separately from the fare product. A support may be a physical smart card, app account, QR/barcode or paper ticket. A product may be a monthly pass, zone pass, prepaid balance, stored-value/zapping product, single/return/day ticket, subscription, reservation or supplement.

For every product, verify issuer, operator coverage, modes, zones, route restrictions, passenger category, validity dates, activation and validation rules, transfer conditions, balance/journey count where authorised, source and freshness. Compare the user's existing valid products against the full planned journey before recommending a purchase. Show uncovered segments and required supplements. Never assume that a card or pass works across operators merely because the same physical support can store multiple products.

Navegante is an initial example, not a universal model. Support other schemes such as Andante, CP cards and passes, and regional/island operator products through a flexible issuer/product model. Keep card ownership, discount eligibility and identity data minimal. Do not infer concession eligibility. Do not read, emulate, top up or validate physical cards without explicit technical authorisation and an approved integration. See `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.
## 17. Toll, payment and vehicle-access compatibility

Journey costing and vehicle routing must consume the credential and permit records defined in [Mobility Accounts, Credentials and Permits](domains/mobility/mobility-04-37-mobility-accounts-credentials-permits-and-vehicle-ac.md#37-mobility-accounts-credentials-permits-and-vehicle-access).

For toll estimates, distinguish:
- Via Verde electronic toll identifiers and the services included in the user's current subscription.
- ViaCard prepaid discounts for the Lusoponte 25 de Abril and Vasco da Gama bridges. ViaCard is separate from Via Verde and does not provide general motorway toll interoperability.
- CTT prepaid Via Verde identifiers and their toll-only service scope.
- TollCard and EasyToll products for eligible foreign-registered vehicles, including their activation, fees, validity and Lusoponte exclusions.
- Via Verde visitor products and recognised interoperable/EETS devices.

Check the user's actual product, vehicle registration, vehicle class, road operator, bridge concession, country and eligible lane before treating a toll as covered. Show separately the gross toll, discount, account debit, administrative fee and any subscription cost when reliable tariffs exist. Do not assume a Via Verde identifier covers ViaCard discounts or vice versa.

For vehicle routing, check applicable low-emission zones, restricted urban areas, resident/company/visitor access permits, parking entitlements, loading permissions and professional vehicle authorisations. Use the exact vehicle emissions class and legal vehicle category. Do not infer Euro class from fuel type or registration year when an authoritative record is available or required.

Keep permit compatibility separate from route geometry and parking availability. A valid parking permit does not prove a space is available. A controlled-area access permit does not necessarily grant parking. Unknown credential status must be shown as unknown, never as permission.

See [Mobility Accounts, Credentials and Permits](domains/mobility/mobility-04-37-mobility-accounts-credentials-permits-and-vehicle-ac.md#37-mobility-accounts-credentials-permits-and-vehicle-access) and docs/PARKING_SPECIFICATION.md.

## 18. Airport and aviation journey costs

Extend full-journey cost comparison to include flight fares and fees only when a current provider quote or authorised fare source exists. Separate airfare, baggage, seat selection, airport transfers, parking, rental vehicles, tolls, public transport and other charges. Distinguish an indicative fare from a live quote and a confirmed booking. Include regional and inter-island flights in multimodal comparisons where schedules and fares are reliable. Never estimate an unavailable airfare as zero. See [Aviation, Aerodromes and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## 19. Full multimodal cost comparison

Total journey costs should include passenger flight and ferry fares where reliable current prices or authorised quotes exist. Separate base fare, taxes and mandatory charges, baggage, seat selection, payment fees, airport or port transfers, parking, rental vehicles, tolls and ground transport. Show currency, passenger category, fare conditions, baggage assumptions, quote time, validity and whether the price is indicative, quoted or booked. Compare the complete door-to-door cost across available modes, not only the price of an individual flight or surface leg.

Never estimate an unavailable airfare or ferry fare as zero. Do not imply that a displayed fare is still purchasable after its quote validity expires. Keep ticket purchase and booking confirmation within authorised provider integrations.

## 20. Journey costs and essential destinations

Journey planning may target healthcare, education, employment, civic services, shopping, tourism, recreation, public events and other essential destinations. Where relevant, include verified parking tariffs, access charges, public transport fares, tolls, charging/fuel costs and booking fees. Do not estimate service eligibility, appointment cost or benefits unless an authorised source provides the applicable information. Link destination records and territorial context through the canonical specification in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.
## 21. Portugal toll benefits and legal rule consumption

The authoritative Portuguese legal source register is [section 23, Portuguese Toll Rules](data/portugal/legal-tolls-and-audio.md#23-portuguese-toll-exemptions-reductions-and-temporary-suspensions). It owns the legislation, exact affected road sections, eligibility conditions, effective dates, conditional expiry events and source references. Update legal evidence there after verifying the current published law and official provider terms. Do not duplicate statutory summaries or tariff values in this specification.

The Journey Costs engine consumes the versioned legal rules and calculates their effect on a complete journey. For each affected segment, retain the rule identifier and version, travel date and time, segment geometry, direction, vehicle class, user or organisation eligibility, credential and enrolment state, required evidence, standard tariff, benefit calculation, residual charge, fees and verification status.

Support distinct rule families for general toll abolition, territorial residence or registered-office exemptions, professional transport reductions, temporary vehicle-category suspensions, vehicle-class discounts and payment-product or crossing-frequency discounts. Apply rules only to eligible segments and periods, in the legally prescribed order. Do not stack benefits unless the source law or concession terms explicitly allow it.

If eligibility or evidence is unknown, mark the benefit as unverified and retain the standard-cost scenario. Show the normal tariff, applicable benefit and final estimated charge separately. Preserve historical rule versions so saved journey estimates can be reproduced for their original travel dates.

The Routing and Journey Engine must consume the same canonical rule records before route scoring. This specification owns journey-cost calculation and presentation, not the underlying legal source register.