# Navigation Experience and Distribution Specification: Part 2

# CMR Navigation Experience, Traffic Signal Intelligence and App Distribution

**Status: Concept-stage product specification. This document does not authorise implementation, production data collection, APK publication or store submission.**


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

