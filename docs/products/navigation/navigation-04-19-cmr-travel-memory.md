# Navigation Experience and Distribution Specification: Part 4

# CMR Navigation Experience, Traffic Signal Intelligence and App Distribution

**Status: Concept-stage product specification. This document does not authorise implementation, production data collection, APK publication or store submission.**


## 19. CMR Travel Memory

CMR Travel Memory is an optional personal travel journal. Users may manually save completed journeys, roads, municipalities, stations, destinations, photographs, notes and favourite routes. The feature may provide personal summaries such as distance travelled, places visited and transport modes used, provided the underlying data is available and the calculation method is clear.

Manual entry must work without background tracking. Automatic journey recording, location history and route reconstruction require separate explicit opt-in, clear retention periods and privacy review. Provide controls to inspect, edit, export, pause and delete records. Minimise precise location retention, protect shared-device privacy and never sell journey histories or use them for advertising. Do not expose home, school, workplace or recurring routines by default.

Travel Memory must remain distinct from operational Navigation history, recurring-journey detection, disruption alerts and community contributions. A private travel record must never become public map data without a separate deliberate contribution action and review.


## 20. CMR Open Ecosystem and developer interfaces

CMR should plan a documented, permission-aware interface for external applications, researchers and public-interest projects to use approved CMR data and capabilities.

Potential interfaces include:
- Versioned read APIs for places, roads, infrastructure, public transport and historical records.
- Routing and journey-estimate APIs when the relevant services are mature.
- Map embedding components and SDKs.
- Downloadable data snapshots and documented export formats.
- Stable entity identifiers, change feeds and deprecation policies.
- Developer documentation, examples, sandbox data and service-status information.

Do not promise unrestricted or free access before hosting, capacity, abuse prevention, support, licensing and sustainability have been assessed. Apply source licences and attribution to every exported dataset and API response. Protect personal, restricted, security-sensitive and commercially licensed information. Use authentication, scoped permissions, rate limits, versioning, audit logs and clear service limits where appropriate. Public APIs must not expose individual journey histories or private user reports.

The project owner must approve API terms, data licences, availability commitments, quotas, authentication and operational costs before public launch.


## 21. CMR Cooperative Mobility and connected infrastructure research

Research future integration with connected vehicles and roadside infrastructure, including vehicle-to-infrastructure and vehicle-to-network information, where standards, hardware, operators and legal permissions support it.

Potential use cases include receiving authorised signal phase and timing information, road hazard messages, work-zone warnings, temporary restrictions, road weather observations and infrastructure status. Evaluate relevant standards and deployments before selecting technologies. Treat vehicle-provided information as untrusted until validated and authenticated.

CMR must not assume that ordinary traffic signals broadcast data, that vehicles expose a particular interface, or that a public feed exists. Do not issue control commands to vehicles or infrastructure. Do not build automated driving or safety-critical control functions under the Navigation product. Any future integration requires threat modelling, authentication, integrity checks, latency/failure analysis, privacy review, interoperability testing and approval from relevant infrastructure and vehicle operators.


## 22. CMR Mobility Observatory

CMR Mobility Observatory is an optional research and public-information capability using aggregated, appropriately anonymised mobility and infrastructure data to describe accessibility and transport patterns.

Potential analyses include:
- Public transport and road connectivity by locality.
- Access to essential services within defined travel-time ranges.
- Differences between peak and off-peak journey times.
- Service coverage, frequency and interchange quality.
- Accessibility gaps and step-free network coverage.
- Road, pedestrian and cycling network continuity.
- Changes in mobility access over time.
- Differences between urban, suburban, rural and island communities.

Use official statistics, open datasets, operator information and properly licensed aggregate datasets wherever possible. Distinguish observed measurements, modelled accessibility and statistical estimates. Publish methodology, geographic resolution, reference periods, coverage gaps and uncertainty. Avoid claims about individual behaviour or small groups. Apply privacy thresholds and aggregation safeguards to prevent re-identification. Do not create individual movement profiles or sell mobility analytics.


## 23. Cross-feature boundaries and delivery safeguards

- Journey Simulator scenarios must never be confused with live incidents or operational routes.
- Infrastructure Monitor observations must never be presented as certified inspections unless the source is an authorised inspection record.
- Travel Memory is private by default and separate from community map editing.
- Open Ecosystem interfaces expose only approved, licensed and privacy-safe data.
- Cooperative Mobility is research and authorised data integration, not vehicle control or autonomous driving.
- Mobility Observatory uses aggregated data and published methodology, never individual journey trails.
- All six capabilities are approved at concept and requirements level. Each requires its own data, legal, privacy, security, safety, operational and cost assessment before implementation.

## Additional passenger services, transport wallet and trip coordination

Follow `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`. Navigation planning should account for the user's saved transport cards, passes, subscriptions, stored-value products, tickets, reservations and supplements. The wallet must distinguish card/support from the fare product and validate coverage by operator, mode, zone, route, date, time, passenger category and transfer rules. Include Navegante and other regional/operator schemes without assuming they are interoperable. Do not claim physical-card reading, top-up or validation without authorised technical access.

The same specification defines authorised booking and ticketing, passenger-rights guidance, rural and island mobility, freight routing, mobility hubs, emissions estimates, multi-person journey coordination, parking/charging reservations, cross-border travel rules and private journey-companion sharing. These extend existing journey costing, Student Mode, shared route planning, public transport, parking and disruption intelligence. These concepts are approved at concept and requirements level. Implementation, account connections, purchases, payments, reservations, location sharing and external integrations require separate project-owner approval and the necessary provider, legal, privacy and security reviews.

## Additional Navigation capability extensions

The detailed requirements for Airport and Port Companion, Passenger Comfort Intelligence, Stop and Station Quality Intelligence, End-to-End Accessibility Journey Assurance, Roadside Assistance, Specialist Private Vehicle Navigation, Advanced EV Journey Intelligence, Kerbside Intelligence, Event Mobility, Emergency Mode and Roadside Services Directory are defined in `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.

These capabilities must reuse the shared road, place, station, stop, parking, vehicle, disruption, journey and accessibility data. Do not create parallel databases or imply live availability without an authorised, fresh source.

Infrastructure Lifecycle extends CMR Infrastructure Monitor. Public Transport Reliability Observatory is a dedicated analytical view within CMR Mobility Observatory. Urban Mobility and Essential-Services Explorer is a traveller-facing view over shared CMR routing and geography. Network Operations Intelligence is a restricted professional workspace for authorised partners, not a public traffic-control interface.

These capabilities are approved at concept and requirements level. Implementation remains separately gated. Emergency Mode must never replace emergency services or delay a call. Accessibility Journey Assurance must identify incomplete links and must not guarantee a journey when any required segment is unknown. Specialist vehicle and EV guidance must expose missing vehicle or infrastructure data rather than assert route suitability or energy certainty.


## Aviation and airport journeys

Navigation supports ground access to airports and aerodromes, including correct terminal, entrance, drop-off, pickup, parking, rental-car return, public transport stop and accessible route. Flight legs may be included in multimodal itineraries using authorised schedules and flight status, with protected connections distinguished from self-transfers. Airport indoor navigation requires licensed, verified maps and must respect public, airside and restricted boundaries. Do not provide pilot navigation, flight paths, approach guidance, aircraft performance advice or operational flight-safety decisions. Flight status, gates, baggage and check-in information must come from authorised, fresh sources. See section 38 of the Additional Mobility Services specification.


## Whole-journey aviation and intermodal planning

Treat an airport journey as a complete door-to-door itinerary. Compare access by car, public transport, walking, cycling, taxi/TVDE, rental vehicle and other available modes. Include flight legs as scheduled passenger services only when authorised data exists. Connect flight arrival and departure to ground transfers, terminal changes, baggage collection, check-in and boarding deadlines, accessibility assistance, parking, pickup, drop-off and onward connections. Distinguish protected connections from self-transfers and separate tickets. Display transfer buffers and uncertainty without guaranteeing that a connection will be made.

Air routes are not road-network edges. CMR Navigation provides ground guidance to public airport entrances, terminals, parking, rental-car areas and transport interchanges. It does not provide pilot navigation, flight paths, approach or departure instructions, altitude recommendations or aircraft performance guidance. Use official airline and airport information for passenger-facing status, and leave gates, baggage belts or other live details unknown when no current authorised feed supplies them.


## Territorial destination context

Navigation destination records should use the canonical place, service, access, environment and opening-information model in `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`. Guide users to verified public entrances and access paths for essential services, public buildings, campuses, workplaces, tourism and recreation destinations. Do not infer access rights or personal eligibility.


## Feature-level platform support for environmental and specialist mobility capabilities

The platform model remains defined by this specification. The following matrix clarifies how the newly documented capability extensions should be exposed across existing CMR clients. “Car companion” means concise, driving-safe information only. Detailed analysis and editing must not be presented for interaction while driving.

| Capability | Phone | Tablet | Car display | Web | Desktop |
|---|---|---|---|---|---|
| Air-quality exposure | Full | Full | Relevant route or destination alert | Full | Full |
| Environmental-noise exposure | Full | Full | Optional route preference summary | Full | Full |
| Pedestrian thermal comfort and shade | Full | Full | Relevant walking-transfer summary | Full | Full |
| Drainage assets and flood impacts | Full | Full | Verified hazard and closure alerts | Full | Full |
| Roadside vegetation management | Full | Full | Verified obstruction alerts | Full | Full |
| School streets and school access | Full | Full | Active access restrictions | Full | Full |
| Cycling-network quality | Full | Full | Relevant road-sharing context | Full | Full |
| Shared micromobility operations | Full | Full | Nearby legal transfer or parking context | Full | Full |
| Urban freight consolidation | Full | Full | Commercial routing and delivery access | Full | Full |
| Ferry reliability | Full | Full | Sailing and connection status | Full | Full |

“Full” describes the intended product capability on that form factor, not a promise that every source or function is available on every device. Source coverage, permissions, hardware capability, user role and operational context still apply. Android Auto, Android Automotive OS and Apple CarPlay must follow their respective platform interaction and distraction rules. Do not expose professional asset editing, complex map analysis or administrative workflows on a moving-vehicle display.



## Media controls and road-trip audio

Navigation clients may expose safe controls for the user's authorised media service, including play or pause, skip, resume and return to the navigation experience where supported by the operating system and provider. Prefer native system media sessions and provider hand-off over building a CMR streaming player. Respect platform rules for Android Auto, Android Automotive OS and CarPlay.

Navigation guidance has priority over entertainment audio. Safety-critical manoeuvres, hazard alerts and emergency instructions must remain intelligible. Apply configurable ducking or pause behaviour where platform APIs permit. Never allow entertainment controls or visual browsing to distract a driver. Detailed browsing, queue management, event discovery and guide selection belong in parked or passenger contexts.

Road-trip experiences may connect scenic routes with verified viewpoints, heritage places, local events and optional audio guides. Location-triggered playback must be opt-in, explain its trigger radius and behaviour, avoid repeated interruptions, and stop or defer when navigation or safety context requires. Offline audio is limited to content whose rights explicitly permit local storage and offline playback.


## Journey wellbeing and health information while driving

Navigation may connect to Journey Wellbeing for configurable break reminders, suitable rest-stop discovery, sensory preferences, passenger comfort, low-stress routing and optional journey recovery features. Health information while driving is owned by `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`.

The proposed Driver Health Audio Bridge must use authorised source data, concise user-configured announcements and platform-supported audio focus or ducking. Source-originated urgent alerts must remain distinguishable from CMR reminders. Navigation, hazard and emergency audio retains priority. Do not assume a dedicated health dashboard is eligible for Android Auto, Android Automotive OS or CarPlay. Do not require visual interaction while moving.

The two linked specifications own the detailed feature inventories, safety boundaries, evidence limitations and acceptance criteria.


