# Additional Mobility Services Specification: Part 6

## Additional mobility services and passenger tools

This specification consolidates new capabilities that were checked against the existing repository. It extends current journey costing, public transport, disruption intelligence, shared journey planning and parking requirements. It does not create additional top-level CMR products.

### Existing capability boundaries

The repository already requires:
- Fare comparison across single tickets, return tickets, passes, multi-operator products, 24-hour tickets, fare caps and integrated fares where supported.
- Student fare discounts only when eligibility is verified.
- Saved multi-stop journeys, conditional variants and shared routes or collaborative trip planning.
- Parking and charging locations, access details and tariffs.
- Public transport operator, route, timetable, station, stop, platform, disruption and accessibility data.
- Cross-border continuity as a future consideration.

The additions below must extend these capabilities rather than duplicate them. Shared journey coordination adds multi-person coordination from different origins; it does not replace saved routes or community route sharing. Parking and charging reservations add transactional booking, which is not implied by mapping availability or tariffs.

### 1. Transport Pass, Card and Ticket Wallet

CMR Navigation should provide an optional passenger wallet for transport cards, passes, subscriptions, stored-value products, prepaid journeys, single tickets, return tickets, day tickets, reservations and supplements.

The wallet must distinguish:
- The physical or digital support, such as a contactless card, smart card, app account, barcode, QR code or paper ticket.
- The fare product stored on or associated with that support.
- The passenger profile or eligibility category attached to the product.
- The operator, network, zones, routes, modes, dates and times for which the product is valid.
- The validation method and any required check-in/check-out action.

Users should be able to add products manually, scan or import supported ticket files, and connect official operator accounts only where an authorised integration exists. Do not claim that CMR can read, write, top up, emulate or validate a physical smart card unless the operator and card technology explicitly permit it.

Support Navegante as an initial researched example, including personalised and occasional cards, municipal and metropolitan passes, prepaid/zapping balances, stored tickets and multiple products on one card. Extend the data model to other Portuguese and international schemes, including Andante, CP cards and passes, regional and island passes, operator-specific cards, ferry products and future interoperable systems. Do not assume that these products are technically interchangeable.

For each stored product, record its issuer, product identifier, support identifier where appropriate, passenger category, coverage area, valid operators and modes, zones, validity start/end, calendar or rolling validity, remaining journeys or balance where officially accessible, transfer rules, supplements, restrictions, activation state, validation requirements, source and last verification.

Show users whether a product covers a proposed journey, which segments are covered, where an extra ticket or supplement is required, and whether a different fare product would be cheaper. Account for the user's existing passes before recommending new purchases. Do not count an expired, inactive, unverified or incompatible product as valid coverage.

Where official data and permissions allow, provide purchase, renewal, top-up, ticket retrieval or account linking through the operator's own authorised integration. Otherwise provide clear external purchase instructions and links, without pretending to complete a transaction. Preserve operator terms, payment security and consumer protections.

Ticket display must work offline after secure retrieval where the issuer permits it. Protect QR codes, barcodes, account identifiers and personal data. Prevent screenshots or cached copies from being presented as valid if the issuer uses dynamic credentials. Do not promise offline validity unless the issuer confirms it. Provide expiry reminders and low-balance alerts only when the relevant data is reliable and the user enables them.

Personalised cards and concession products are personal and non-transferable where their rules say so. Never encourage sharing or misuse. Do not infer age, disability, student status, residency or discount eligibility. Store only the minimum identity or eligibility information required, preferably as a user-confirmed eligibility state rather than copies of identity documents.

### 2. Travel Booking and Ticketing

Research authorised booking integrations for rail, bus, coach, ferry, flight and other passenger services. Support itinerary search, fare and availability comparison, booking hand-off or in-app booking where contracted, reservation references, tickets, changes, cancellations, refunds and disruption handling.

Distinguish itinerary planning from confirmed inventory. A route result is not a reservation. A fare estimate is not a quote. A booking is confirmed only after the provider confirms it. Display provider, fare conditions, baggage/bicycle rules, seat or berth assignment, change/refund restrictions, fees, payment currency and ticket delivery method.

Support through-ticketing and combined itineraries only where operators or authorised distributors recognise the combination and specify connection protection. Never imply that separate tickets form a protected connection. Preserve operator-specific terms and passenger rights.

Do not store payment card details directly unless a separately approved compliant payment architecture exists. Prefer tokenised payment providers and operator-hosted checkout. Booking, payment, refunds and account integrations require legal, security, privacy, licensing and operational approval.

### 3. Passenger Rights Assistant

Provide source-backed guidance for passenger rights and disruption remedies across public transport modes and relevant jurisdictions. Help users identify potentially applicable rights, deadlines, refund or compensation routes, required evidence and the responsible operator or authority.

Allow users to save relevant ticket or booking references, disruption notices, receipts and correspondence voluntarily. Generate a draft claim or complaint using verified journey facts and the applicable rules. Clearly distinguish confirmed legal provisions, operator policy, potential eligibility and unresolved interpretation.

Never guarantee compensation, submit a claim without user approval, invent a delay or cause, or present legal advice as a binding determination. Record the jurisdiction, mode, operator, date of travel, applicable rule version, source and last verification. Escalate ambiguous or disputed cases to the operator or an appropriate qualified source.

### 4. Rural, Remote and Island Mobility

Extend public transport coverage beyond conventional fixed-route services. Research demand-responsive transport, community and municipal services, rural taxis, school transport where public information is available, community shuttles, seasonal services, inter-island ferries, island flights and mainland connections.

Represent booking requirements, reservation windows, service areas, operating days, seasonal calendars, minimum notice, eligibility, accessibility, luggage rules, fares, capacity limitations and service reliability. Distinguish public services from private or community services and show whether booking is mandatory.

Highlight places with limited service, long gaps, no evening return, seasonal suspension or weak first/last-mile connections. Suggest realistic alternatives without inventing a service or assuming a taxi is available. Include ferry and flight timetable changes, weather-related disruption and missed-connection implications where reliable sources exist.

Prioritise the Azores, Madeira and Porto Santo in the initial Portuguese research because island connectivity is part of the first geographical scope. Include rural mainland Portugal and remote settlements. Each operator and municipality requires separate source and service-coverage research.

### 5. Commercial and Freight Navigation

Research a separate professional routing profile for vans, delivery vehicles, buses and heavy goods vehicles. Capture vehicle dimensions, gross and axle weights, height, width, length, hazardous-goods classification where relevant, emissions class and other legally required vehicle attributes.

Routing must account for verified weight, height, width, length, axle, bridge, tunnel, dangerous-goods, environmental-zone, time-of-day, delivery-window and access restrictions. Include loading bays, delivery entrances, unloading rules, truck parking, rest facilities and legally required driver-rest planning where authoritative data and applicable law permit.

Do not assume that a road suitable for a passenger car is suitable for a lorry. Do not infer restriction exemptions. If a required vehicle attribute or restriction is unknown, identify the uncertainty and avoid presenting the route as confirmed suitable. Keep professional routing separate from ordinary passenger-car defaults. Obtain legal and industry review before operational use.

### 6. Mobility Hubs

Create structured records for interchanges and mobility hubs that combine multiple transport modes or services. A hub may include rail, metro, bus, coach, ferry, taxi/TVDE, car sharing, bike sharing, micromobility, parking, EV charging and pedestrian/cycle connections.

Map the hub's entrances, exits, boarding areas, transfer paths, facilities, accessibility, operating hours, service operators and internal levels. Link every service to its actual stop, platform, bay or pickup point. Show transfer time using mapped paths, not straight-line distance.

Where authorised live feeds exist, show shared vehicle availability, bicycle/scooter availability, car-share availability, parking occupancy, charging availability and service disruptions with timestamps. Distinguish a listed service from a currently available vehicle or space. Recommend hubs based on the complete journey, transfer reliability, accessibility, cost and walking distance.

### 7. Environmental Journey Intelligence

Offer optional estimates of journey emissions and energy use. Compare modes and route alternatives using transparent assumptions for vehicle type, fuel or electricity source, occupancy, distance, operating conditions and passenger count.

Distinguish direct vehicle emissions, electricity-related emissions and broader lifecycle estimates. Do not combine incompatible accounting boundaries. Show whether values are measured, operator-published, modelled or estimated from generic factors. Publish methodology, factor source, reference year, uncertainty and data coverage.

Allow per-journey, per-person and return-trip comparisons where supported. Do not label an option as environmentally best when key inputs are missing. Environmental estimates must not override safety, accessibility or legal restrictions.

### 8. Shared Journey Coordination

Extend existing saved journeys and collaborative route planning with a private multi-person coordination workspace. Participants may contribute different origins, destinations, arrival deadlines, transport modes, pickup points and optional stops. CMR may compare meeting points, shared legs, staggered departures and pickup sequences.

Support invitations and access controls, participant approval, itinerary versions, agreed changes, shared ETA and optional expense splitting. Clearly identify who can see each location, destination and journey detail. A participant must be able to leave or revoke access.

Do not expose a participant's live location by default. Use manually shared locations or short-lived live sharing with explicit consent and expiry. Do not infer relationships or passenger identity. Keep group coordination separate from public community posts and public route reviews.

### 9. Parking and Charging Reservations

Extend existing parking and charging maps with reservations only where the operator provides an authorised booking service. Support search, availability, compatible vehicle/connector, access restrictions, price, booking window, duration, payment, confirmation, cancellation, refunds and entry instructions.

For charging, distinguish a reservable charging session from a live connector status and from an estimated availability prediction. For parking, distinguish a guaranteed reserved space from general occupancy information. Show the operator's cancellation and no-show rules.

Do not claim a space or charger is reserved until the operator confirms the transaction. Route users to the correct entrance and, where supplied by the operator, the reserved area or bay. Do not invent bay-level availability. Payment and reservation integrations require separate approval.

### 10. Cross-Border Travel Intelligence

When international coverage is approved, provide jurisdiction-specific travel requirements for each country and each mode. Research speed limits, road rules, toll systems, electronic toll registration, environmental zones, vehicle equipment, winter requirements, vehicle restrictions, public transport fares and passes, ticketing, emergency numbers, ferry and rail connections, currencies and relevant border or customs requirements.

Show the country and jurisdiction to which each rule applies, its effective date, official source and last verification. Distinguish national rules from regional or municipal rules. Do not assume Portuguese rules apply in Spain or any later country. Highlight cross-border toll and ticket compatibility, roaming or payment constraints where verified. Legal requirements must be checked against current official sources before being shown as current.

### 11. Journey Companion and Pickup Coordination

Provide an optional companion view for people travelling together or waiting for a passenger. The traveller can share a selected journey, ETA, arrival status, pickup point and relevant disruption information with chosen recipients.

Support one-time links or authenticated invitations with clear permissions, expiry and revocation. Allow the traveller to share ETA without sharing continuous location. Provide pickup coordination for stations, airports, campuses, hospitals and other mapped destinations, using verified entrances and pickup zones.

Do not make journey sharing public by default. Do not expose a full journey history or passenger details on shared vehicle displays. Live location sharing requires a separate explicit action, a visible active state and automatic expiry.


## 40. Roadside asset and access-environment extensions

Extend Infrastructure Monitor and the shared map model to support roadside drainage and vegetation assets where authoritative inventories exist.

Drainage records may include asset type, location, catchment or connected road segment, responsible maintainer, inspection and maintenance dates, reported blockage, condition evidence and source. Link drainage assets to flood-prone locations and verified road impacts without treating a mapped flood-risk area as a current road closure. Separate observed flooding, official warnings, historical flood extent and modelled risk.

Vegetation records may include tree or vegetation type where known, roadside location, responsible authority, inspection or pruning history, maintenance status and verified effects on signs, sight lines, crossings, lighting or road access. A tree inventory does not establish that visibility is obstructed. Obstruction claims require dated evidence and a suitable review process.

Both domains must preserve asset ownership, source licence, inspection provenance, temporal history and confidence. Do not publish sensitive infrastructure details or infer structural condition from incomplete records. These extensions do not replace road-authority asset-management systems.

## 41. Portuguese toll exemptions, professional reductions and temporary suspensions

CMR must represent Portuguese toll benefits as separate legal rule types connected to the existing toll credential, vehicle, organisation, road-segment and journey-cost models.

### 41.1 Alentejo resident and company exemption

Under Article 203 of Law 73-A/2025 and Ordinance 131/2026/1, eligible natural persons must reside in the statutory area and eligible legal persons must have their registered office there. Working in Alentejo alone does not qualify.

- A6, from the A2/A6/A13 junction to Caia: eligible territory is Alto Alentejo and Alentejo Central (NUTS III).
- A2, from the A2/A6/A13 junction to Almodôvar: eligible territory is Baixo Alentejo and Alentejo Litoral (NUTS III).
- The applicant must have an electronic toll-service contract and request association of the on-board device with the exemption.
- The application requires vehicle registration evidence, or the prescribed leasing documentation.
- Approval takes effect on the application date and remains valid for one year. Evidence must be resubmitted annually before expiry.
- The vehicle must use electronic toll lanes on the affected sections.

The exemption is tied to qualifying residence or registered office, the vehicle and its enrolled electronic device. It is not a general discount for employees, visitors or all vehicles travelling in Alentejo.

Official legal sources:
- https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096
- https://diariodarepublica.pt/dr/detalhe/portaria/131-2026-1078137066

### 41.2 General toll-free sections

Law 37/2024, amended by Law 73-A/2025 from 1 January 2026, abolishes tolls on legally designated sections of A4, A13, A13-1, A22, A23, A24 and A28. The A25 is toll-free across its entire length from 1 January 2026. A28 coverage is limited to Esposende–Antas and Neiva–Darque.

CMR must use the legal segment scope, not a motorway-wide label where the law only names selected sections. These exemptions apply to road users generally and do not require a resident credential.

Legal sources:
- https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2024-875716621
- https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096

### 41.3 Temporary heavy-vehicle suspensions on A19 and A8

Article 204 of Law 73-A/2025, clarified by Law 6/2026, suspends toll collection for heavy vehicles in toll classes 3 and 4 on:
- A19 between São Jorge and Leiria Sul.
- A8 between Leiria Sul and Pousos.

The suspension remains conditional on completion of the study concerning traffic effects around the Batalha Monastery. It is not a general exemption for light vehicles or all sections of either motorway. Preserve the exact segment geometry, statutory vehicle classes, study status and conditional end event.

Legal sources:
- https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096
- https://diariodarepublica.pt/dr/detalhe/lei/6-2026-1058701611

### 41.4 A41/CREP heavy-vehicle toll exemption

Decree-Law 155-A/2026 establishes a toll exemption on all sub-sections of the A41/IC24 CREP in the Freixieiro (A28/A41) to Ermida (A41/A42) and Ermida (A41/A42) to Picoto (IC2) sections.

It applies to heavy vehicles with at least three axles and a height, measured vertically at the first axle, of at least 1.1 metres. It entered into force on 15 September 2026.

This regime replaced the temporary A41 suspension under Article 204 of Law 73-A/2025. The earlier suspension ceased when Decree-Law 155-A/2026 entered into force. Keep the current exemption distinct from the former temporary suspension and from the separate VCI heavy-goods-vehicle circulation restriction.

Legal source: https://diariodarepublica.pt/dr/detalhe/decreto-lei/155-a-2026-1153967375

### 41.5 Motorcycle toll discount

Via Verde class 5 motorcycles receive a 30% discount against the class 1 tariff on toll concessions across Portugal, except the Vasco da Gama Bridge. The discount requires a Via Verde identifier and applies only in automatic toll lanes, not manual lanes. Lusoponte confirms the 30% class 5 discount on automatic lanes at the 25 de Abril Bridge.

Sources:
- https://www.viaverde.pt/particulares/apoio-ao-cliente/perguntas-frequentes/perguntas-frequentes?faqId=111&themeId=224
- https://www.viaverde.pt/particulares/apoio-ao-cliente/perguntas-frequentes/perguntas-frequentes?faqId=305&themeId=224
- https://www.lusoponte.pt/25-de-abril/informacoes-gerais

### 41.6 Lusoponte bridge frequency and payment discounts

Treat Lusoponte discounts as payment-product and crossing-frequency rules, not as residence-based exemptions.

At the time of this review, the 25 de Abril Bridge schedule included ViaCard discounts of 10% for crossings 1–12, 70% for crossings 13–70 and 100% from crossing 71 in the same calendar month. ViaCard ECO offered 15%, 80% and 100% respectively. Via Verde offered 0%, 70% and 100% for the same crossing bands.

At the time of this review, the Vasco da Gama Bridge ViaCard schedule offered 5% on weekdays from 07:00 to 10:00, 10% on weekdays from 10:00 to 07:00, and 10% at weekends and on public holidays. ViaCard ECO offered 10%, 20% and 20% respectively. The motorcycle 30% Via Verde discount does not apply on this bridge.

Retrieve and version the current concession schedule, vehicle class, payment product, crossing count and time band for each estimate. Do not assume that ViaCard, Via Verde or their discount rules are interchangeable.

Sources:
- https://www.lusoponte.pt/25-de-abril/informacoes-gerais
- https://www.lusoponte.pt/vasco-da-gama/informacoes-gerais
- https://www.lusoponte.pt/viacard

### 41.7 Professional transport reductions: historical tariff regime

Ordinance 418/2023 defined reductions for qualifying class 2, 3 and 4 vehicles assigned to professional goods transport or public/contracted passenger transport on specified motorway sections. It provided an underlying 65% reduction and an additional 40% discount on the resulting toll amount during weekday nights (20:00–07:59), Saturdays, Sundays and national public holidays. It required an electronic toll device and prescribed proof of the qualifying transport activity.

The Ordinance's listed sections are covered by subsequent toll abolition measures under Law 37/2024 and its 2026 amendment. Do not present this as a current saving or calculate a discount on a section where toll collection has been abolished. Retain the regime for historical journey reconstruction and recheck its scope if toll collection is reintroduced or the regulation is amended.

Legal source: https://diariodarepublica.pt/dr/detalhe/portaria/418-2023-229857694

### 41.8 Shared rule and credential requirements

Each benefit record must include:
- Legal basis and current consolidated version.
- Benefit type and whether it is permanent, time-limited or conditional.
- Eligible person, organisation, vehicle category and professional activity.
- Geographic eligibility boundary and exact road-segment geometry.
- Required electronic toll provider, device and enrolment state.
- Supporting evidence and renewal interval.
- Effective dates, time windows, public holidays and conditional termination events.
- Normal tariff, reduction formula, residual charge and exclusions.
- Source publication date, last verification and confidence.

The toll credential model must distinguish device ownership from benefit eligibility. A valid electronic toll device does not itself establish entitlement to a regional or professional exemption. CMR may store a user's declared eligibility and verification status, but must not claim official approval unless the provider or competent authority confirms it.

The Journey Costs specification owns calculation and price presentation. The Routing and Journey Engine applies verified rules to candidate routes. The Portugal Territorial Data Inventory maintains the legal and geographic source register. Do not create duplicate toll-account or eligibility databases.
### 41.9 Scheduled 2027 correction for Moura and Barrancos

The approved OE2027 amendment 2140C moves Moura and Barrancos from the A2 exemption area to the A6 exemption area, with the change scheduled for 1 January 2027. Until the final budget law and consolidated Article 203 are available in the Diário da República, CMR must mark this as approved and scheduled, not as an already active eligibility rule. Preserve the former boundary version for journeys before the effective date.

Parliamentary amendment: https://app.parlamento.pt/webutils/docs/doc.pdf?Fich=92029537-54fd-48b9-8e5a-67e61385dcfe.pdf&Inline=true&path=6148523063484d364c793942556b356c6443397a6158526c63793959566b6c4a544556484c3039464c7a49774d6a63794d4449324d5441774f433951515338354d6a41794f54557a4e7930314e475a6c4c545134596a6b744f475531595330324e3255324d544d344e57526a5a6d55756347526d



## Entertainment, media and audio experiences

CMR may provide an integrated discovery and listening experience connected to journeys, places, culture and local events. The canonical requirements are in `docs/ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md`.

This domain includes authorised music-service hand-off or integrations, podcast and audiobook discovery, local radio directories, original or licensed location-based audio guides, and discovery of concerts, festivals, cinema, theatre, exhibitions, sport and other public leisure events. Reuse the shared place, event, account, notification, map, journey and data-provenance models. Do not create a separate event-location or user-identity database.

Media providers, event publishers and rights holders remain authoritative for catalogue availability, playback entitlement, ticket inventory, event changes and commercial terms. A CMR listing or outbound link does not imply a booking, ticket reservation, playback entitlement or licence. Provider integration, paid access, public performance, hosting, caching and offline distribution require separate legal and project-owner approval.

