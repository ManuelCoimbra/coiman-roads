# Additional Mobility Services Specification: Part 4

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

