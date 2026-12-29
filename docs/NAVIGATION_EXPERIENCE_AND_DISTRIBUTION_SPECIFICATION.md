# CMR Navigation Experience, Traffic Signal Intelligence and App Distribution

**Status: Concept-stage product specification. This document does not authorise implementation, production data collection, APK publication or store submission.**

## 1. Purpose and product priority

CMR Navigation is a central product and a major differentiator for Coiman Roads. Its interface must make complex road, traffic, transport and journey information understandable without distracting people or overwhelming the screen.

Design and review dedicated experiences for:
- Phones.
- Tablets and large-screen mobile devices.
- In-vehicle displays, including Android Auto, Android Automotive OS and Apple CarPlay where the relevant programme and entitlements permit.

The experiences should share a visual language and data model, but must adapt interaction, density, layout and available functions to each display and its safety constraints. A phone layout must not simply be stretched across a car display.

## 2. Traffic signal and speed-triggered signal intelligence

CMR must distinguish ordinary traffic signals from installations that use vehicle-speed detection or enforcement-linked signal control.

### Signal categories

Use separate, evidence-backed classifications:
- Ordinary fixed-time or actuated traffic signal.
- Adaptive/coordinated traffic signal.
- Vehicle-detection signal, where the detection mechanism is known.
- Speed-triggered red-light signal, where an approaching vehicle exceeding a configured threshold can cause or request a red phase.
- Red-light enforcement camera.
- Conventional speed enforcement camera.
- Average-speed enforcement section.
- Traffic-monitoring camera or sensor that is not confirmed as enforcement equipment.

Do not assume that all speed-triggered signals use the same control logic. A system may detect speed, request a phase change, enforce a speed limit or operate under a different local configuration. Record the verified behaviour rather than inferring it from appearance.

### Required record

Where reliable evidence exists, record:
- Stable feature ID, location and geometry.
- Road, carriageway, approach direction and affected lanes.
- Signal and detection system type, manufacturer/model only when documented.
- Applicable speed limit and verified trigger threshold, including units.
- Detection zone or measurement location only where lawfully and reliably documented.
- Whether exceeding the threshold can trigger a red phase, extend a red phase or activate another documented response.
- Signal timing plan, cycle and phase information only when published or authorised.
- Effective dates, operating schedule and temporary/out-of-service status.
- Source, licence, publication date, last verification, confidence and reviewer status.

A commonly encountered urban limit such as 50 km/h is not evidence that a particular signal uses a 50 km/h trigger. Never copy a generic threshold to nearby signals.

### Navigation behaviour

When approaching a verified speed-triggered signal, CMR may:
- Show the legal speed limit and a clear advance warning.
- Explain that the signal may change to red if the vehicle exceeds its verified threshold.
- Show the verified threshold only when it is different from, or useful alongside, the posted legal limit.
- Give an early, calm audio warning where enabled and lawful.
- Show signal timing or estimated waiting time only when reliable data supports it.

Warnings must encourage compliance with the posted limit and safe driving. They must not tell drivers to accelerate, brake harshly, race a signal, exploit detection zones or evade enforcement. Never promise that a signal will remain green or turn red at a precise moment.

If the system type, threshold or behaviour is uncertain, show only the verified road speed limit and a generic signal warning. Do not label an ordinary camera as a speed-triggered signal or enforcement camera.

### Signal waiting-time estimates

Keep these values separate:
- Published signal timing plan.
- Authorised live signal phase or countdown.
- Observed phase samples.
- CMR modelled waiting-time estimate.

Estimates must include method, confidence, sample period and last update. Use a range when precision is limited. Never invent a live countdown or assume a fixed cycle. If no reliable timing data exists, mark the waiting time unavailable or use a clearly labelled generic crossing estimate that is not presented as the signal's actual phase.

## 3. Navigation interface concepts and review

Prepare concept designs before implementation for phone, tablet and in-vehicle displays. The project owner must review and approve the concepts.

The concept set should show realistic navigation states, not only a static home screen:
- Route preview and route alternatives.
- Active navigation with next manoeuvre, lane guidance, ETA and distance.
- Speed-limit display and overspeed warning.
- Approach to a verified speed-triggered traffic signal.
- Estimated signal wait with clear uncertainty.
- Road closure, accident and public transport disruption alerts.
- Toll, fuel, charging, parking and total journey cost.
- Detailed junction, pedestrian crossing and station/parking access.
- Night mode and high-contrast conditions.
- Offline or degraded-data state.
- Voice guidance and minimal-interaction driving state.

### Phone experience

Prioritise clear next-turn guidance, speed-limit awareness, route progress, essential alerts and accessible touch targets. Secondary information such as full cost breakdowns, reports, route editing and detailed infrastructure inspection should be available without crowding the active driving screen.

### Tablet experience

Use the additional space for a larger map, route alternatives, side panels, journey costs, nearby infrastructure and multimodal context. Preserve a clear primary navigation hierarchy. Support landscape and portrait layouts where practical.

### Vehicle display experience

Prioritise glanceable information:
- Next manoeuvre and distance.
- Lane guidance.
- Current legal speed limit and current speed when available.
- Relevant verified signal or hazard warning.
- ETA and remaining distance.
- Essential route status.

Avoid dense menus, long text, complex filters, article reading, map editing and unnecessary touch interaction while driving. Use voice and approved system templates where supported. The car interface must adapt to the platform's permitted templates and interaction rules.

Concept art is for design review only. It must not be presented as a screenshot of a working product or as proof of platform approval.

## 4. Android Auto, Android Automotive OS and Apple CarPlay

Treat these as separate platform targets with separate technical and review requirements.

### Android

Research and follow the current Android for Cars App Library, navigation category, Android Auto and Android Automotive OS requirements. Validate supported templates, voice intents, turn notifications, lane guidance, ETA, instrument-cluster output, distraction rules, screen sizes and test procedures.

Use the Android Auto Desktop Head Unit and Android Automotive OS emulator for testing where applicable. Car-specific functionality may require a separate release and review cycle. Do not assume a normal Android phone APK automatically qualifies for Android Auto or Automotive OS.

### Apple

CarPlay requires the appropriate Apple entitlement and supported app category. Use the current CarPlay frameworks and system templates. Request the relevant entitlement early, then test on supported simulators and hardware. A normal iOS app submission does not automatically grant CarPlay availability.

### Store compliance

Store approval is never guaranteed by concept design. Recheck the current Google Play and Apple policies before every submission. Store metadata, screenshots and previews must represent features that actually exist in the submitted build.

Google Play restricts multiple apps with highly similar functionality and content. Apple's App Review Guideline 4.3 restricts creating multiple Bundle IDs for the same app. The preferred public-store direction is therefore one full CMR application with selectable product modules or editions, subject to final policy review.

## 5. Android APK distribution strategy

Before public store release, the project may distribute signed Android APK builds through the official CMR GitHub repository, subject to an approved release process.

Planned package experiences:
1. **CMR Complete:** all five product areas in one application.
2. **Single-product editions:** one APK for each of CMR Wiki, CMR Maps, CMR Navigation, CMR What If? and CMR Those Old Times.
3. **Curated combinations:** selected multi-product APKs for users who want a smaller set of product areas.

Do not assume that every mathematically possible combination needs a separate APK. Define a manageable, user-relevant set of combinations after reviewing package size, maintenance cost, update complexity and user demand.

### Build and release requirements

- Use reproducible build configurations and a documented variant matrix.
- Give each separately installable edition a stable application ID/package name.
- Use a consistent signing and update strategy. Builds intended to update one another must use compatible signing identity and package identity.
- Do not silently replace one edition with another or cause data loss during edition changes.
- Keep shared libraries and product modules consistent across editions.
- Make the included modules, permissions, data use, download size and limitations clear before installation.
- Publish version, build provenance, checksums, signing certificate fingerprint, release notes and supported Android versions.
- Provide a clear update and rollback policy.
- Keep test, preview and stable release channels distinct.
- Never ask users to disable Android security protections.
- Do not distribute unsigned or unverifiable production APKs.
- Review Android package visibility, deep links, shared storage, app links, notifications, background services and module dependencies for each edition.

APK distribution is Android-only. It does not apply to iOS.

## 6. iOS and public-store packaging

For iOS, prefer one CMR application with modular product access and a consistent account/data experience. Do not promise separate installable iOS variants equivalent to APKs.

Separate App Store listings or bundle IDs should be considered only if there is a substantial, independently useful product and a clear policy-compliant reason. Similar editions that merely remove modules create a risk under Apple's spam/repetitive-app rules and Google's repetitive-content rules.

The project owner must approve the final Android and iOS distribution matrix before release engineering begins.

## 7. Portable CMR Maps inside CMR Wiki

CMR Maps should be designed as a reusable map capability that can also appear inside CMR Wiki.

The Wiki may embed a map view for an article, place, road, station, junction, historical subject or infrastructure feature. The embedded view should:
- Reuse the same map component, styles, data sources and stable entity IDs.
- Open at the relevant location, extent, layer and selected feature.
- Support a compact embedded mode and a full map mode.
- Link map features to their Wiki articles and Wiki articles back to map features.
- Respect visibility, attribution, source licensing and data-quality labels.
- Preserve the distinction between operational, historical, proposed and hypothetical layers.
- Allow users to open the full CMR Maps experience without losing the selected context.

Do not build a second independent map database or fork the map implementation for Wiki. The map should be portable as a shared module or service, while each product controls its own presentation and permissions.

## 8. Approval gates

Project-owner approval is required before:
- Selecting the final signal warning and speed-triggered signal presentation.
- Treating a source as authoritative for signal thresholds, enforcement classification or live phase data.
- Implementing background location or vehicle-speed processing.
- Approving phone, tablet and vehicle-display concepts.
- Selecting APK editions, package IDs, signing and update policy.
- Publishing APKs or submitting to Google Play, Android Auto, Android Automotive OS, App Store or CarPlay.
- Choosing the shared map integration architecture or migrating existing map work.

This specification defines intended behaviour and review requirements. It does not authorise implementation or guarantee that any store or vehicle platform will approve the final product.

## 9. Intent-aware journeys and conditional intermediate stops

CMR Navigation must support journeys whose route and stop sequence depend on the driver's plans and travel context. A destination is not always the only meaningful point in a journey. Represent the purpose and conditions of intermediate stops so the system calculates the complete journey.

Allow drivers to save named journey plans with an origin, final destination and ordered intermediate stops. Each stop may have a purpose, such as passenger drop-off/pick-up, school, university, work, shopping, appointment, refuelling, charging or parking. Support optional arrival/departure windows, expected dwell time, days of week, date ranges, school-term dates where configured, vehicle, access point, side of road, stopping restrictions and mandatory/optional status.

Example: a recurring home-to-university journey has two variants. When the driver's sister is travelling, the route includes the school as a drop-off before continuing to the university. On other days, the route goes directly to the university. The driver can select the plan or confirm a suggested variant.

Let users define conditions and templates manually. With separate explicit opt-in, CMR may learn recurring stop sequences and suggest a likely plan. Suggestions remain editable and require confirmation when the context is uncertain. Never infer a passenger's identity from contacts, messages, microphones, cameras or other sensitive signals. Never silently add, remove or skip a mandatory stop based only on prediction.

Allow safe, low-distraction controls to add, remove, reorder, skip or complete stops during a journey. Recalculate ETA, costs, tolls, fuel/energy use, parking needs and disruption impact for the full sequence. Account for dwell time, opening hours and arrival windows only when reliable data or user settings exist. Keep the driver's stated stop purpose distinct from an automatically suggested purpose. Keep saved plans separate from automatic recurring-journey detection and disruption-alert consent.

The active route must identify the next stop and final destination. Do not expose passenger details on shared displays by default.

## 10. Petrol stations, fuel products and individual pump guidance

Represent petrol stations as detailed destinations with usable internal layouts. A station must not be treated as a single point when the driver needs a compatible fuel product and a specific pump area.

For each station, record where verified: stable ID, operator/brand, address, entrance/exit geometry, opening hours, operational status, fuel products and grades such as petrol 95/98 and standard or additivated diesel, price per litre, effective time, source, retrieval time, confidence, payment methods, self-service/full-service status, restrictions, vehicle access limits and facilities such as toilets, shop, air/water, car wash, AdBlue, LPG and EV charging. Record live queues and availability only when an authorised, sufficiently fresh source supports them.

Where reliable evidence exists, map individual pump islands and dispensers with stable IDs, available products and grades, nozzle positions, vehicle approach direction, usable sides, size constraints, internal one-way circulation, lanes, turning space, access/exit paths and verified out-of-service status. Do not infer individual pump layouts or nozzle assignments from aerial imagery alone. Mark incomplete internal layouts. Without verified pump-level data, recommend a station only and do not claim guidance to a specific pump.

Use the confirmed vehicle profile to filter compatible fuel products. If the required fuel specification is unknown, ask the driver to confirm it rather than guessing. Rank stations using compatibility, current price, estimated refuelling cost, route detour, expected arrival time, opening status, verified availability/queue, legal access, direction of travel and user preferences. Consider the correct side of divided roads and avoid impractical diversions.

Estimate fuel quantity and total cost only when remaining fuel/range and consumption data support a useful estimate. Otherwise show the station and unit price without pretending to know the required quantity. Keep station prices, regional averages and stale prices distinct.

When pump geometry is verified, guide from the public-road entrance to a compatible pump area and then to the exit. Respect internal one-way circulation, barriers, pedestrian areas and vehicle dimensions. Never route through a pump island, building or restricted forecourt. Do not promise a specific free pump without a reliable live source. If occupancy is unknown, state that it is unconfirmed.

Fuel station and pump records require source, licence, geometry accuracy, verification date, operational validity, confidence and change history. Prefer official operator data, authorised feeds, licensed datasets and supervised field verification. Public visibility does not grant reuse rights.

## 11. Multilingual voice guidance and recorded voice packs

CMR Navigation must be designed for multilingual spoken guidance. The initial language plan should include:
- European Portuguese (pt-PT).
- English (en).
- Italian (it).
- Spanish (es).
- Brazilian Portuguese (pt-BR).
- Catalan (ca).
- French (fr).
- Indonesian (id).

The project owner can record original voice-over and navigation guidance assets for all eight languages. Label the English pack simply as English (en), not British English or another national English variant. The speaker's accent is individual and should be documented as speaker-specific pronunciation metadata rather than assigned a national dialect. Treat these recordings as first-party CMR voice packs, subject to recording, editing, pronunciation, terminology and quality review. Do not assume that one language's recordings can be reused for another language.

### Voice-pack structure

Keep each language pack independently versioned and include:
- Language and regional variant.
- Voice identity/name as approved by the speaker.
- Recording and pack version.
- Script ID and exact approved text for every recording.
- Audio file, format, sample rate, channel configuration and loudness metadata.
- Pronunciation notes for road names, place names, abbreviations, numbers, units, motorway identifiers, junctions and public transport terminology.
- Review status, recording date, editor and approval history.
- Licence, ownership and permitted distribution terms.

Use a consistent terminology database for manoeuvres, road classes, traffic conditions, warnings, station/platform guidance, fuel stops, costs and accessibility. Keep regional vocabulary distinct, especially European and Brazilian Portuguese. Use local number, distance, time, date and road-number reading conventions.

### Recording and runtime behaviour

Recorded audio should cover stable, frequently used guidance phrases and alerts. Dynamic content such as street names, distances, ETAs, prices, platform numbers and live disruption details may require text-to-speech or carefully assembled speech templates. Keep dynamic values separate from fixed recordings so the system can speak current data without requiring a new recording for every possible value.

Provide a consistent fallback when a phrase or pronunciation is unavailable. Never silently switch to a different language or dialect mid-instruction. Let users select voice language independently from interface language. Allow voice guidance to be muted, previewed and downloaded for offline use where licensing and storage permit.

For navigation, prioritise concise, timely instructions. Avoid overlapping spoken messages, unnecessary repetition and distracting detail. Allow users to configure guidance volume, frequency and alert categories. Vehicle-display voice behaviour must follow the relevant platform's safety and interaction requirements.

### Quality assurance

Review each language pack with native or suitably qualified reviewers before release. The project owner's recordings provide the source voice, but do not by themselves establish that every translation, local term or pronunciation is correct. Validate translations, natural phrasing, pronunciation, number reading, road-name handling, timing, intelligibility in vehicle noise and consistency with on-screen instructions.

Maintain separate approved scripts and review records for pt-PT and pt-BR. Do not label a language pack complete until its scripts, recordings, dynamic speech behaviour, fallback and QA have passed review.

No recording session, voice cloning, synthetic voice generation or external voice service is authorised by this specification. Any such use requires separate explicit approval from the project owner and appropriate consent and licensing.

## 12. Voice personalities, playful delivery and local content

Voice guidance must let users choose how the navigator communicates, independently of the selected language, voice recording and interface language. Treat personality as a presentation layer over approved navigation content. It must never alter manoeuvre meaning, road rules, distances, warnings, platform assignments or other factual instructions.

### Personality modes

Provide a considered set of selectable modes, with room for later additions:
- **Professional:** concise, neutral, precise and formal.
- **Casual:** relaxed, natural and conversational.
- **Playful:** occasional humour, wordplay and light teasing.
- **Friendly:** welcoming, warm and encouraging.
- **Minimal:** only essential manoeuvres and safety-critical alerts.
- **Enthusiastic:** energetic delivery without shouting or excessive excitement.
- **Local:** locally relevant expressions, place references and approved facts.
- **Custom:** user-adjustable combinations of delivery traits, humour frequency and local-content preferences.

The final names, descriptions and available controls require project-owner review. Users must be able to preview a mode before selecting it. Voice personality must be optional, with a neutral default and a quick way to return to standard guidance.

### Humour and interchangeable phrase variants

Playful mode may use jokes, puns, cultural references and light situational remarks when they fit the language, region and context. For example, a Brazilian Portuguese voice might use the wordplay “Vire à direita para Tomar (lá ele)” when navigating to Tomar. Treat this as an illustrative, optional line, not a required or universally appropriate phrase.

Every humorous or expressive line must have multiple approved alternatives, including straightforward non-joke variants. Track phrase IDs, language/locale, context, tone, content rating, approval status and usage history. Use rotation, cooldowns and repetition limits so the same joke does not recur on repeated journeys. Avoid repeating a line within a configurable period or journey. If no suitable unused line exists, use a clear ordinary instruction.

Humour must never:
- Replace, obscure, delay or change a navigation instruction.
- Interrupt urgent safety alerts, hazard warnings, emergency instructions or complex manoeuvres.
- Mock the driver, passengers, local residents or protected groups.
- Depend on stereotypes, political persuasion, insults or sexual content.
- Encourage speeding, risky manoeuvres or distraction.
- Assume that every user understands a regional reference.

Provide controls for humour frequency, local references and complete disablement. Suppress playful lines in serious or high-workload contexts, including complex junction approaches, immediate hazards, emergency diversions and repeated missed turns. Safety-critical guidance always takes priority.

### City and locality greetings

Where a journey enters a city, town, village or other mapped locality, the voice may optionally welcome the user or announce arrival. Examples include a short greeting, a locally relevant expression or a concise introduction to the place. Do not trigger a greeting at every administrative boundary or on every pass through the same locality.

Allow users to control whether greetings are enabled, how often they occur and whether they apply only to major destinations, first visits or selected places. Avoid exposing inferred visit history. Any first-visit logic must be optional, privacy-preserving and based only on data the user has agreed to retain.

### Local facts and cultural references

The voice may share one or two short facts about a city or locality when the user enables local content. Facts may cover history, architecture, geography, culture, transport or notable infrastructure. Keep each spoken fact brief and separate from turn-by-turn instructions. Offer further reading in CMR Wiki when the user is not driving.

Every fact requires a reliable source, date or period where relevant, editorial review, language/locale review and confidence status. Distinguish documented fact from disputed interpretation, legend or popular tradition. Do not present folklore as established history. Avoid sensitive or contentious topics unless they are relevant, well sourced and carefully contextualised.

Do not play a fact while the driver needs immediate attention for a manoeuvre, hazard, lane choice or complex interchange. Queue it for a safer moment or omit it. Avoid repeating the same fact during a journey or within a configurable cooldown period.

### Content selection and runtime controls

The voice content engine must select a phrase using the active language pack, personality, location context, journey state, safety priority, recent phrase history and user settings. Keep all navigation facts and action semantics in structured data; personality templates may only change approved wording and delivery.

Support:
- Personality selection independent of language and voice.
- Separate controls for humour, greetings and local facts.
- Frequency limits and phrase cooldowns.
- A neutral fallback for every optional expressive line.
- Offline availability for downloaded, approved phrase packs.
- User feedback for incorrect, repetitive, inappropriate or culturally unsuitable lines.
- Content versioning, source records and editorial review.

Dynamic names, road numbers, distances, times and other route values must retain their verified pronunciation and meaning across every personality. If a playful template cannot safely incorporate a dynamic value, use the standard instruction.

The project owner must approve the initial personality catalogue, example scripts, humour policy, city-content rules and frequency defaults before implementation or recording. Each language requires suitable linguistic and cultural review. A speaker's ability to record a language does not replace independent review of its idioms, jokes, facts or translations.

## 13. Advanced navigation capabilities

The following capabilities are approved as product requirements for planning and specification. Their inclusion does not authorise implementation, production integrations or data collection. Each capability must be researched, scoped, validated and prioritised before development.

### Advanced road guidance
- Intelligent lane guidance using verified lane topology, permitted movements, lane-use restrictions, temporary layouts and route-specific lane selection. Explain lane changes early and avoid last-second instructions.
- Advanced roundabout guidance with entry lane, permitted exits, lane markings, exit position and signalling guidance where supported by local rules.
- 3D previews for complex junctions, interchanges, tunnels, multi-level roads and difficult merges. Preserve real geometry and vertical separation.
- Road-sign matching that compares verified signs with the road database, including destinations, road identifiers, exit numbers, restrictions and temporary signs. Record sign direction, visibility, date and source.
- Early guidance for merging lanes, acceleration/deceleration lanes, lane drops and complex splits.
- Warnings for narrow roads, difficult passing, steep gradients, sharp bends, poor surfaces, low bridges, width/height/weight restrictions and tunnel restrictions.
- Road-surface condition and lighting information where verified. Do not infer safety from incomplete coverage.

### Smarter journey planning
Offer route preferences including fastest, cheapest, simplest, scenic, least stressful, most reliable, fewest difficult manoeuvres and fewest transfers. Let users avoid or prefer motorways, tolls, ferries, unpaved roads and other defined road classes.
- Scenic routing may include documented viewpoints, coastal and mountain roads, with user-controlled detour limits.
- Optimise optional stops while preserving mandatory stops, order constraints, arrival windows and user instructions.
- Weather-aware routing may account for verified heavy rain, wind, fog, snow, flooding, fire and other relevant conditions.
- Compare departure times and estimate arrival windows using transparent traffic, timetable and disruption assumptions.
- Support preferences for simpler junctions, better-lit roads and access to services, only where suitable data exists.
- Do not label a route safe or guarantee arrival. Explain material trade-offs and uncertainty.

### Destination and arrival intelligence
Guide users to the correct building entrance, public entrance, accessible entrance, delivery entrance, drop-off point, pick-up point, taxi/TVDE location or other permitted access point. Consider road side, dividers, legal stopping restrictions and access hours.
- Support indoor navigation in mapped shopping centres, airports, hospitals, major stations and other approved venues.
- Support parking-site navigation by level, ramp, entrance, exit, pedestrian path and destination connection. Individual parking-space guidance requires authorised, fresh occupancy data.
- Guide pedestrians from a parking location or transport stop to the actual destination entrance.
- Store venue access restrictions and opening hours with source and freshness.
- Never route through private, closed or restricted areas without explicit authorised access data.

### Driving assistance and road awareness
Provide verified, timely warnings for hazards, emergency-related closures, weather, poor visibility, recurring road risks, wildlife crossing areas, school zones, work zones and vehicle restrictions.
- Present a pre-departure journey risk overview based on documented hazards, weather, works and transport disruptions. Explain its inputs; do not reduce it to an unsupported safety score.
- Suggest rest stops on long journeys using user preferences and available facilities. Do not diagnose fatigue or imply that a recommendation guarantees alertness.
- Maintain lawful, non-distracting interaction. Never encourage unsafe manoeuvres or enforcement evasion.

### Public transport and multimodal improvements
- Protect planned connections by recalculating alternatives when delays or cancellations make a transfer infeasible.
- Notify users of verified platform, bay, stop and boarding-position changes.
- Estimate interchange walking time using mapped indoor/outdoor paths, vertical movement, accessibility and operator-published minimum connection times.
- Show occupancy only when an operator or authorised provider supplies sufficiently fresh data.
- Support carriage/boarding-position information only when officially published and applicable to the selected service.
- Recommend park-and-ride, bike/scooter connections and alternatives after the last scheduled service where reliable availability and timetable data exists.
- Compare integrated fares, ticket validity, zones, transfers and passenger categories using current official fare rules.
- Include accessible connections, lift/escalator outages and replacement services.

### Personalisation and accessibility
Provide separately configurable profiles for driving, cycling, walking, running and public transport. Support preferences such as avoiding stairs, steep gradients, narrow pavements, poorly lit paths, busy intersections and inaccessible infrastructure. Offer larger text, high contrast, simplified guidance, visual-only guidance, adjustable notification intensity and appropriate accessibility output. Do not infer disability or personal needs; users configure their own preferences.

### Community features
Allow reports and corrections for road hazards, surface damage, obstacles, transport disruptions and infrastructure errors. Support shared routes, collaborative trip planning, saved route collections, and community photographs where lawful.
- Community submissions remain attributed by source class, timestamp, location precision and verification status.
- Apply duplicate detection, rate limits, moderation, abuse reporting, expiry and corroboration.
- A user report must not silently overwrite authoritative data. Keep public identity and precise contributor location private by default.
- Shared journey plans must let users control what personal details are visible.

### Travel experience modes
Consider Road Trip Mode, Tourist Mode, Historical Mode, Discovery Mode, Local Mode, Night Mode Plus, Relaxed Mode, Driving Practice Mode and Offline Explorer.
- Road Trip Mode plans longer journeys with optional attractions and rest stops.
- Tourist and Discovery modes surface verified attractions and points of interest.
- Historical Mode links current routes to CMR Those Old Times, with date-specific historical context kept separate from active routing.
- Local Mode provides approved local context and city introductions.
- Night Mode Plus prioritises relevant visibility, lighting and available services where data supports it.
- Relaxed Mode favours user-selected simpler roads and junctions.
- Driving Practice Mode offers additional advance guidance but does not replace a qualified instructor or override road rules.
- Offline Explorer uses downloaded, dated data and clearly marks information that cannot be refreshed.

## 14. CMR Journey Intelligence

Plan a unified Journey Intelligence capability that evaluates the complete planned journey before departure and monitors relevant changes during travel. It should combine route geometry, traffic, road restrictions, weather, public transport, stops, vehicle profile, costs, accessibility preferences and disruption intelligence.

Before departure, summarise expected arrival, major risks and uncertainties, cost breakdown, stop sequence and relevant alternatives. During travel, monitor only the data and location permissions necessary for the active journey. At decision points, explain meaningful alternatives and their estimated time/cost trade-offs. When conditions change, recalculate the remaining journey and explain the reason.

All estimates must expose their assumptions, source freshness and confidence. Unknown data remains unknown. Do not imply certainty, guarantee safety or make autonomous changes to mandatory stops. The driver remains in control.

## 15. Student Mode

Student Mode is a dedicated navigation profile for recurring journeys to school and university. It must support two distinct configurations: School and University. Both can support public transport and car travel, but their defaults, assumptions and available planning detail differ.

### School configuration
- Public transport is the default planning mode.
- Car journeys may be offered when the journey is realistic, legally accessible and useful for the configured circumstances, such as a parent/guardian drop-off or collection.
- Do not assume that a school student drives or has access to a vehicle.
- Support school start/end times, weekdays, term dates, holidays, special schedules and user-defined arrival buffers.
- Support walking connections, bus/train/metro services, transfers, school entrances, permitted drop-off/pick-up areas and relevant access restrictions.
- Allow a parent/guardian or student to configure the journey, subject to age-appropriate privacy and account controls.
- Avoid exposing a minor's routine, school location or live location to other users. Sharing must be explicit, limited and revocable.

### University configuration
- Support public transport and car travel as first-class alternatives.
- Provide more complete car planning, including vehicle profile, fuel/energy, tolls, parking costs and availability where authorised, campus entrances, parking permits/restrictions, drop-off points and walking routes from parking to the faculty/building.
- Support campus-specific maps, building entrances, timetables, class locations and configurable walking time between classes where the user supplies or authorises the information.
- Support variable weekly schedules, examination periods, holidays, internships and irregular campus attendance.
- Do not assume that every university student owns a car. Present car travel only when the user confirms access and the route is feasible.

### Shared Student Mode behaviour
- Let users save home-to-school/university plans and multiple variants for different weekdays, terms, schedules and transport modes.
- Support arrival deadlines, departure recommendations, buffer time, recurring stops and optional intermediate stops.
- Use official school/university calendars and transport operator data where authorised and available. User-entered schedules must be clearly distinguished from official data.
- Detect timetable or disruption changes only from reliable sources and show when information was last checked.
- Recalculate the full journey when a bus, train or connection is delayed, cancelled or missed.
- Include fares, student discounts, passes, zones and ticket validity only when current official rules and eligibility are verified. Never assume eligibility from Student Mode alone.
- Allow the user to compare public transport and car journeys by total time, cost, reliability, accessibility and walking distance.
- Provide a low-distraction arrival mode and optional notifications before departure.
- Support manual configuration without continuous background tracking. Automatic recurring-pattern detection requires separate explicit opt-in.
- Provide controls to pause, edit and delete schedules and saved destinations. Apply data minimisation and age-appropriate privacy safeguards.
- Keep School and University configurations distinct. Users may switch or maintain more than one profile where appropriate.

Student Mode must not assume a user's age, school enrolment, university enrolment, vehicle ownership, passenger identity or eligibility for discounted fares. Ask for confirmation where a required fact is unknown. School mode must prioritise realistic public transport and safe drop-off planning; University mode must offer a fuller car-planning experience without making car ownership the default.

## 16. Feature lifecycle and implementation gates

All capabilities in sections 11–13 are concept-stage requirements. Before implementation, create feature-level specifications with user stories, data dependencies, coverage expectations, privacy assessment, safety analysis, accessibility requirements, test cases, failure states and measurable acceptance criteria. Prioritise core reliability, accurate data and safe interaction over feature count. Project-owner approval remains required for architecture, production data access, background processing, user profiling, external integrations and release.

## 17. CMR Journey Simulator

CMR Journey Simulator is a planning and comparison environment, not a replacement for live navigation. It lets users test alternative journey conditions before choosing a plan.

Support simulations for:
- Different departure times and arrival deadlines.
- Alternative routes, modes and vehicle profiles.
- Toll avoidance, fuel/energy choices and parking options.
- Adding, removing or reordering optional stops.
- Different dwell times and opening-hour constraints.
- Public transport timetable changes, missed connections and service disruptions.
- Hypothetical road closures or incidents, clearly labelled as scenarios rather than current events.
- Weather scenarios only when supported by a documented forecast or a clearly labelled user-defined assumption.

For every simulation, show assumptions, data timestamps, uncertainty and comparable outputs: travel time, arrival window, distance, itemised cost, transfers, walking distance, accessibility constraints and reliability indicators where evidence supports them. Keep simulated conditions separate from current operational status. Never present a hypothetical closure, delay or route as a live fact.

Where users later choose to compare predictions with completed journeys, make that comparison optional and privacy-preserving. Do not retain precise location traces by default. Use actual journey outcomes only with explicit consent and explain the limits of comparing estimates with observed results.

## 18. CMR Infrastructure Monitor

CMR Infrastructure Monitor is a cross-product capability for documenting the condition, inspection and maintenance history of physical transport infrastructure. It complements CMR Maps and CMR Wiki; it is not an assumption that CMR has authority to inspect or certify infrastructure.

Potential asset classes include roads, pavements, bridges, viaducts, tunnels, retaining structures, railway infrastructure, traffic signals, crossings, signage, bus stops, cycle infrastructure and public parking facilities.

Where reliable and lawfully reusable information exists, records may include:
- Asset identity, type, owner or responsible authority where known.
- Construction, opening, modification and closure dates.
- Inspection events, inspection authority and publication date.
- Published condition assessments and their rating methodology.
- Maintenance, repair and renewal works.
- Defects or damage reports, with location, observation time, evidence and status.
- Temporary restrictions and operational consequences.
- Source, licence, confidence, review history and next known inspection date.

Keep official inspections, authority statements, contractor information, field observations, photographs and community reports as distinct evidence classes. A user report may create a provisional observation, never an official engineering assessment. Do not invent structural condition, load capacity, safety status or maintenance priority. Do not publish sensitive security or operational details. Any professional asset-management use requires separate authority agreements, validated workflows and liability review.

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


## Shared map appearance during navigation

CMR Navigation must use the shared CMR Maps cartographic theme system defined in `docs/MAP_SPECIFICATION.md`. Navigation must not introduce a separate, conflicting map palette.

- Use the pitch-black `#000000` map canvas in the default dark map theme, with road colours adjusted for clear hierarchy and contrast.
- Use the toasted-white warm off-white map canvas in the default light map theme. The initial `#F2E8D5` value remains subject to validation.
- Support system, scheduled and manual theme selection, plus an optional map-specific theme independent of the application appearance.
- Keep the active route, current position, next manoeuvre, lane guidance, road labels, speed-limit information and critical alerts legible in both themes.
- Use restrained translucent or transparent map controls where contrast and touch-target requirements remain satisfied. Avoid large fixed bright overlays that remain in one position throughout navigation.
- Keep traffic, hazard, closure and route semantics consistent across themes. Never rely on colour alone for a safety-relevant state.
- Preserve the map theme during route recalculation, screen transitions, orientation changes and supported vehicle-display transitions.
- Validate the active-navigation layout on OLED/AMOLED and LCD displays, in daylight and low-light conditions.

The AMOLED-aware palette is a display-design choice, not a guarantee against burn-in or image retention. Navigation must retain the shared map specification's accessibility and validation requirements.
