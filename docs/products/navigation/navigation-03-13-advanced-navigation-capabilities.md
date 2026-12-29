# Navigation Experience and Distribution Specification: Part 3

# CMR Navigation Experience, Traffic Signal Intelligence and App Distribution

**Status: Concept-stage product specification. This document does not authorise implementation, production data collection, APK publication or store submission.**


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

