# Additional Mobility Services Specification: Part 4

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


## 37. Mobility Accounts, Credentials, Permits and Vehicle Access

CMR should provide a unified way to understand and manage the external accounts, cards, tags, subscriptions, payment products, permits and authorisations that people use to travel, park, charge vehicles and access restricted areas. This capability extends the Transport Pass, Card and Ticket Wallet, vehicle profiles, journey costing, parking, charging, cross-border travel and legal road-rule intelligence. It is not a new top-level CMR product.

### 37.1 Credential categories

Keep these concepts separate in the data model:

- **Account:** a relationship with an operator, issuer, municipality, authority or service provider.
- **Physical or digital credential:** a card, transponder, RFID token, QR code, app credential, vehicle registration or other recognised identifier.
- **Fare or service product:** a pass, subscription, prepaid balance, ticket, discount plan or service bundle.
- **Permit or authorisation:** a legal or contractual permission for a person, vehicle or operator to use a defined place, facility, service or restricted area.
- **Payment method:** a bank card, direct debit, prepaid account, wallet or other payment instrument.
- **Vehicle association:** the vehicle, registration plate, vehicle class or fleet to which a credential or permit applies.

A credential does not automatically grant every service offered by its issuer. A vehicle registration does not itself prove a permit. A payment method does not prove access eligibility.

### 37.2 Toll products and electronic toll credentials

Research and support the distinct Portuguese toll products and systems, including:

- **Via Verde:** electronic toll identifier and subscription products. Service coverage depends on the selected plan and current terms. Services may include motorway tolls, participating car parks, street parking through the relevant app, fuel payment at participating Galp stations, public charging, the Setúbal–Tróia ferry and other listed services. Via Verde Cidade and Via Verde Mobilidade Pessoal have separate public-transport or urban-mobility scope. Never assume every Via Verde subscription includes every service.
- **ViaCard:** a separate prepaid Lusoponte bridge product for discounts on the 25 de Abril and Vasco da Gama bridges. It is not a national motorway toll transponder and is not interchangeable with Via Verde. A user may hold both. Support account balance, top-ups, eligible crossings, discount conditions, registration-plate recognition and manual-lane card presentation where the issuer confirms them.
- **CTT prepaid Via Verde identifier:** a prepaid toll product associated with a Portuguese registration plate. Its supported scope is motorway tolls; do not imply that it also pays for Via Verde parking or fuel services.
- **TollCard:** prepaid toll balance associated with a foreign registration plate. Record activation, validity, balance, eligible electronic toll roads and exclusions. The current CTT description excludes the Lusoponte 25 de Abril and Vasco da Gama crossings.
- **EasyToll:** registration-plate and bank-card association for eligible foreign-registered vehicles, with defined validity, fees and road coverage. The current PortugalTolls information excludes Lusoponte crossings.
- **Via Verde Go Toll and Go Toll & Beyond:** visitor-oriented products with different device, plate and service conditions. Record the current plan and applicable country/service coverage.
- **Other interoperable electronic toll devices and EETS services:** support only issuers and devices whose acceptance in the relevant country and toll network is confirmed.

For every toll product, capture issuer, account reference, credential type, associated registration plate, vehicle class, countries, road network, facilities, eligible lanes, validity dates, activation state, payment model, fees, balance where authorised, exclusions, roaming conditions, source and last verification. Keep the product's current terms versioned. Do not route a vehicle into an exclusive electronic lane unless its credential is confirmed as valid for that system, or the applicable payment alternative is clearly explained.

Compare products for a planned journey without assuming that one product covers every toll operator. Distinguish bridge concessions from national motorway networks. Show where a separate product or payment method is needed.

### 37.3 Parking permits and controlled-area access

Support municipal and private parking credentials as jurisdiction-specific products. Initial Portuguese research must include:

- **EMEL Dístico de Residente:** resident parking entitlement for eligible residents whose home is within a regulated limited-duration parking area. Record the assigned zone, neighbouring-zone permissions, associated vehicle, validity, eligibility evidence and current municipal rules. Do not imply that every Lisbon resident qualifies.
- **EMEL Dístico Verde:** Lisbon parking entitlement for qualifying fully electric vehicles. Treat it as a parking product, not a general circulation permit and not a ZER exemption. Verify the current tariff, eligible spaces, vehicle conditions and renewal rules before describing the benefit.
- **EMEL Dísticos de Acesso a Bairros Históricos and ZAAC access credentials:** distinguish resident, company, garage-holder, loading/unloading, visitor and exceptional social/humanitarian categories. Record the specific controlled area, access windows, maximum stay, parking entitlement, associated vehicle, access card or authorised Via Verde identifier, validity and conditions. An access authorisation is not necessarily a right to park without restriction.
- **Accessible parking card:** represent the nationally recognised parking card for persons with disabilities, including its person-centred nature and the vehicles in which the holder is travelling. Do not assume the credential belongs permanently to one vehicle or infer eligibility.
- **Other municipal resident, company, visitor, loading, unloading, school-street, taxi, TVDE, delivery, construction, event and restricted-street permits.** Research each municipality and competent authority independently.
- **Private car park subscriptions, season tickets, reserved spaces, workplace and campus parking permits, park-and-ride subscriptions and residential garage access.**

A permit record must state exactly what it authorises: access, stopping, loading, parking, reduced tariff, exemption, use of a reserved bay or another defined right. These rights must never be conflated.

### 37.4 Low-emission zones and vehicle circulation permissions

Build a jurisdiction-specific restriction and authorisation service that checks a confirmed vehicle profile against the exact legal rules for the route and travel time.

For Lisbon, research and model the Zona de Emissões Reduzidas (ZER) separately from parking permits:

- The municipality's published current third-phase description specifies restrictions on working days from 07:00 to 21:00.
- Zone 1, the Avenida da Liberdade/Baixa axis, is described as requiring Euro 3 or later for ordinary circulation.
- Zone 2 is described as requiring Euro 2 or later.
- The municipality lists special exceptions and special authorisations, including certain emergency and reduced-mobility vehicles, certified historic vehicles, qualifying resident vehicles, natural-gas and LPG vehicles, motorcycles and other specified categories.
- Separate authorisation routes exist for vehicles with approved emissions-reduction equipment and for temporary health-related access.
- Vehicle manufacture year and petrol/diesel fuel type are not sufficient to determine the exact Euro emissions class. Prefer the vehicle registration document or authoritative vehicle record.

These rules and exceptions must be rechecked against current municipal decisions and legal instruments before use. Store the applicable legal version, zone geometry, operating hours, vehicle category, emissions standard, exceptions, authorisation process, effective dates and source. Do not tell a driver that a permit is needed merely because the vehicle uses petrol. Do not treat an exemption as automatic when the municipality requires an application or supporting evidence.

Extend this system to other Portuguese restricted-access areas and, later, country-specific low-emission zones, environmental badges, urban access permits, congestion charges, road-use vignettes and cross-border vehicle restrictions. Never transfer one jurisdiction's rule to another.

### 37.5 Charging, fuel, parking and mobility service accounts

Support service credentials and subscriptions beyond tolls:

- Electric-vehicle charging cards and apps from CEME, PSME, charging operators and roaming providers. Record the networks, charging points, connectors, authentication method, contract, tariff, roaming partners and restrictions. Distinguish a card that grants access from the charging operator that owns the physical station.
- Mobi.E-connected and non-connected charging networks, including contract-based access and ad-hoc bank-card or QR payment where supported. Reflect regulatory transitions and service changes with effective dates. Do not imply that Mobi.E itself issues every charging card.
- Fuel-station accounts, fleet fuel cards, brand loyalty schemes, discounts, payment methods and vehicle/fuel restrictions.
- Parking applications and accounts, including Via Verde Estacionar, EMEL ePark and other municipal or private providers. Record supported municipalities, parking zones, payment rules, vehicle registration, session status and account restrictions.
- Ferry, bridge, tunnel, car park, airport, port, shared-mobility, bicycle and scooter subscriptions or access credentials.
- Public-transport operator accounts, fare cards, passes, subscriptions and stored-value products, including products that may be linked to Via Verde Cidade or other mobility bundles.

Never assume that a card or app works across all operators, even when a national network or roaming arrangement exists. Record the exact network and current contractual scope.

### 37.6 Vehicle and operator legal documents

Allow users to maintain a private, optional vehicle and mobility document register:

- Registration certificate and vehicle identity details.
- Mandatory motor insurance and policy validity.
- Periodic roadworthiness inspection and next inspection date.
- Vehicle tax and other recurring obligations where applicable.
- Road-use permits, exceptional transport authorisations and cross-border documents.
- Taxi, TVDE, commercial, freight and professional operator licences where relevant.
- Vehicle-specific environmental labels or access registrations in countries that require them.
- Rental, leasing, fleet and shared-vehicle agreements.
- Relevant manufacturer recalls and official safety notices.

CMR may provide reminders and links to competent authorities or insurers. It must not issue, renew, certify or legally validate documents unless an authorised integration and explicit project-owner approval exist. Do not store unnecessary identity, payment or document data. Protect sensitive files and provide export and deletion controls.

### 37.7 Journey eligibility and credential checking

Before presenting a route as usable, CMR should check the known vehicle and user credentials against relevant restrictions, where reliable data exists:

- Toll road and bridge payment compatibility.
- Vehicle class, dimensions, weight and axle restrictions.
- Low-emission zones and environmental labels.
- Resident, visitor, company and controlled-area access.
- Parking zone, permit, duration and payment eligibility.
- Charging network access and connector compatibility.
- Ferry and tunnel vehicle conditions.
- Professional vehicle and operator permissions.
- Cross-border toll, vignette and urban access requirements.

Show three distinct outcomes: confirmed compatible, confirmed incompatible, and unknown or unverified. Never convert missing credential information into assumed permission. Offer the official application or purchase channel when no authorised CMR integration exists.

### 37.8 Credential lifecycle and account security

Support manual entry first. Add document import, barcode/QR parsing, official account linking and live balance retrieval only where technically and legally authorised.

For each credential, support:
- Issuer and official product name.
- Credential and product identifiers, with sensitive values masked.
- Account owner and authorised users.
- Associated vehicle or registration plate, where applicable.
- Geographic, operator, service and facility coverage.
- Eligibility category and required evidence.
- Activation, validation and renewal conditions.
- Validity period, expiry and cancellation.
- Balance, remaining journeys or usage history only where authorised.
- Fees, payment model, discounts and exclusions.
- Source, terms version, last verification and confidence.

Provide expiry reminders, renewal links, account status, transaction imports and spending summaries where supported. Do not collect passwords, payment credentials, transponder secrets or dynamic ticket tokens in plain text. Use provider-authorised account linking and secure credential storage. Never emulate, clone, write to or bypass a physical card, transponder or access-control system.

### 37.9 Initial Portuguese research register

The first research register should include, at minimum:

- Via Verde and its current subscription variants.
- ViaCard and Lusoponte bridge discounts.
- CTT prepaid Via Verde identifiers.
- TollCard and EasyToll for foreign-registered vehicles.
- Other recognised EETS and interoperable toll issuers.
- EMEL resident, company, green and historic-area access permits.
- Lisbon ZER permissions and exemptions.
- National accessible parking cards.
- Municipal parking applications and permits.
- Mobi.E charging access, CEME/PSME contracts and ad-hoc payment.
- Navegante, Andante, CP and regional transport cards and passes.
- Ferry, bridge, tunnel, airport and port access products.
- Fuel-station and fleet payment products.
- Taxi, TVDE, freight, exceptional transport and professional permits.

This is a research scope, not a claim that every provider offers an API or permits account integration. Verify current products, terms, geographic scope, legal basis, technical access and data licences individually.

### 37.10 Ownership and overlap boundaries

- The Transport Pass, Card and Ticket Wallet remains canonical for passenger fares, travel cards, passes and tickets.
- This section is canonical for cross-domain accounts, vehicle credentials, toll products, parking permits, restricted-area access and vehicle-related authorisations.
- Journey Costs consumes verified toll tariffs, fees, subscriptions and payment coverage. It does not own credential issuance or legal eligibility.
- Parking Specification owns parking geometry, tariffs, restrictions and occupancy. This section owns the permit or account that grants a user a defined parking entitlement.
- Legal Road Rules Intelligence owns the authoritative legal-rule model. This section links a vehicle or user credential to those rules and does not replace legal interpretation.
- Vehicle Profiles own technical vehicle characteristics. This section links the vehicle to its external accounts, documents and authorisations.
- Do not duplicate account, vehicle, permit or legal-rule databases across products.

All account linking, payment, purchases, renewals, document storage, identity verification, live balance retrieval and external transactions require explicit project-owner approval, authorised provider access, security review, privacy review, legal review and a documented support model.

