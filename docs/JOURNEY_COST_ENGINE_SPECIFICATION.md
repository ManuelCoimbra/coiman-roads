# Journey Cost Engine Specification

**Status: Concept-stage requirements.** This documentation preserves the approved concept scope. It does not authorise production integrations, background tracking, paid services or implementation.

This file owns the shared journey-cost calculation model, price provenance, multimodal comparison and journey-level cost acceptance requirements. Vehicle profile details, alerts, payment products and specialist cost domains have separate owners.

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

## 19. Full multimodal cost comparison

Total journey costs should include passenger flight and ferry fares where reliable current prices or authorised quotes exist. Separate base fare, taxes and mandatory charges, baggage, seat selection, payment fees, airport or port transfers, parking, rental vehicles, tolls and ground transport. Show currency, passenger category, fare conditions, baggage assumptions, quote time, validity and whether the price is indicative, quoted or booked. Compare the complete door-to-door cost across available modes, not only the price of an individual flight or surface leg.

Never estimate an unavailable airfare or ferry fare as zero. Do not imply that a displayed fare is still purchasable after its quote validity expires. Keep ticket purchase and booking confirmation within authorised provider integrations.

## 20. Journey costs and essential destinations

Journey planning may target healthcare, education, employment, civic services, shopping, tourism, recreation, public events and other essential destinations. Where relevant, include verified parking tariffs, access charges, public transport fares, tolls, charging/fuel costs and booking fees. Do not estimate service eligibility, appointment cost or benefits unless an authorised source provides the applicable information. Link destination records and territorial context through the canonical specification in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.
