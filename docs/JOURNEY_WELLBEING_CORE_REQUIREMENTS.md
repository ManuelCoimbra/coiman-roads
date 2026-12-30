# Journey Wellbeing Core Requirements

**Status: Approved concept-stage requirements.** This documentation records approved concepts and candidate feature scope. It does not authorise implementation, background collection, external integrations, paid services, medical claims or release.

This file owns the core Journey Wellbeing requirements, design principles, comfort, rest, accessibility, platform support, evidence, approval gates and acceptance criteria. The separate catalogue contains the 100 approved concept-stage candidates.

## 1. Purpose and ownership

Journey Wellbeing improves the human experience of travelling by car and other supported modes. It brings together comfort, rest, entertainment, sensory accessibility, passenger needs, attention management and journey continuity.

This is a cross-product capability, not a sixth CMR product or a separate application. It connects CMR Navigation, Journey Intelligence, Entertainment and Audio Experience, Passenger Comfort Intelligence, Accessibility, Accounts, Notifications and Roadside Services.

Health monitoring and medical-device connectivity have a separate canonical owner in `HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`. This specification must not duplicate medical data models, clinical safety requirements or device integration contracts.

## 2. Design principles

- Improve comfort and reduce avoidable workload without claiming to improve driving skill or guarantee safety.
- Keep driving interaction minimal, predictable and voice-first where platform rules permit.
- Never require a driver to read, browse, type or configure features while moving.
- Prioritise navigation, hazard and emergency audio over entertainment and optional wellbeing content.
- Make personalisation explicit, optional, reversible and understandable.
- Do not infer emotion, fatigue, disability, health status or passenger needs from behaviour or biometrics.
- Treat user reports, modelled conditions, forecasts and verified observations as different evidence types.
- Use route-aware recommendations with clear detour, opening-hours, access and data-freshness information.
- Allow the user to decline, postpone or disable every non-essential prompt.
- Do not present a break, playlist, route or comfort setting as a substitute for adequate rest or safe driving decisions.

## 3. Rest, fatigue and recovery

Support configurable driving-time reminders, including a two-hour default proposal and user-selected alternatives. The reminder interval is a preference, not a legal rule or medical recommendation. Track driving time separately from total journey duration where reliable session data exists. Do not claim continuous driving detection if the platform cannot establish it.

Break recommendations may consider:
- Suitable motorway service areas, rest areas and other verified stopping places.
- Detour distance and time, direction of travel, access and safe entry/exit.
- Toilets, food, water, seating, walking space, showers, accessibility, fuel and charging.
- Opening hours, parking restrictions, vehicle suitability and source freshness.
- User preferences for short breaks, longer rests, overnight stops and frequent stops.

When a user reports sleepiness, impaired concentration or feeling unfit to continue, recommend stopping at the first safe and lawful location. Do not wait for a timer. Do not recommend continuing after a short break as proof of fitness to drive. Do not diagnose fatigue.

Walking-break suggestions may identify safe pedestrian areas at service locations. Stretching and exercise content is optional general information, not personalised medical advice. Nap and overnight-stop discovery must distinguish designated facilities from ordinary parking.

## 4. Entertainment and emotional experience

Connect to the canonical Entertainment and Audio Experience specification for:
- Authorised music-service hand-off and personal listening profiles.
- User-selected calm, energetic, familiar, quiet and low-stimulation audio settings.
- Podcasts, audiobooks and playback continuity.
- Local radio discovery.
- Passenger-controlled media and optional voting.
- Child-friendly audio and location-based audio guides.
- Scenic routes, cultural stops and local event discovery.

Music and mood research is mixed. Music can affect arousal, workload and emotional state, but no universal playlist or genre can be described as safer. Mood-based profiles must be user-selected, not inferred. Never automatically select intense or distracting audio based on speed, traffic or biometric signals.

Navigation and safety audio always takes priority. Use platform-supported audio focus, ducking, pause and resume. If an urgent alert cannot be made intelligible, reduce or pause entertainment. Do not promise that playback resumes successfully unless the platform confirms it.

## 5. Physical comfort and ergonomics

Support:
- Pre-drive user-configured comfort checklists.
- Optional posture and movement reminders at suitable stops.
- Walking routes within verified service areas.
- User-selected seat and comfort preferences.
- Optional discomfort check-ins when parked.
- Frequent-stop planning.
- Road-surface comfort preferences and reduced-vibration routing where reliable road-condition evidence exists.
- Post-journey walking and recovery suggestions as general information.

Do not infer pain, posture, injury or mobility limitation. Do not prescribe stretches or exercise for a medical condition. Distinguish measured road-surface conditions from user reports and modelled comfort scores.

## 6. Cabin, weather and environmental comfort

Potential information includes forecast heat, cold, sun glare, sunrise and sunset, outdoor air quality, pollen, wildfire smoke, road noise and weather exposure. Cabin temperature, ventilation, CO2 and noise data may be used only when a compatible sensor or vehicle interface provides it with clear measurement provenance.

Do not imply that outdoor measurements describe cabin conditions. Do not claim that a route avoids an exposure unless the available spatial and temporal data supports that claim. Environmental risk information must show coverage, resolution, timestamp and uncertainty.

## 7. Food, hydration and essential facilities

Support route-aware discovery of:
- Drinking water and refill points.
- Toilets and accessible toilets.
- Food stops and user-selected dietary filters.
- Meal-stop planning and estimated duration.
- Showers, washing facilities and pharmacies.
- Essential retail and user-selected supplies.
- Service gaps where the next suitable facility is distant.

Do not infer dietary suitability, allergy safety, stock availability or medical suitability from a venue category. Preserve operator, opening-hours, source and verification details.

## 8. Passengers, families and pets

Support separate passenger preferences, child-friendly facilities, playgrounds, family break planning, passenger-controlled entertainment, pet-friendly stops, pet break planning and passenger comfort reports.

Passenger profiles must not silently become driver profiles. Child data requires guardian controls and privacy review. A passenger may request a stop without exposing private health or accessibility details to other occupants.

## 9. Sensory accessibility and motion comfort

Support user-selected:
- Motion-sickness-friendly route preferences where route characteristics are known.
- Passenger mode with reduced visual motion and optional screen-free information.
- Quiet journey and low-stimulation modes.
- Predictable voice guidance and adjustable speech rate.
- Sensory preferences and accessible rest-stop filters.
- Simpler junctions and reduced last-minute lane changes where routing data supports them.

Do not guarantee prevention of motion sickness. Do not instruct a driver to look at a screen, horizon marker or moving visual aid. Passenger-only features must be clearly separated from driver interaction.

## 10. Low-stress route and journey planning

Potential features include lower-complexity junction preferences, early lane guidance, predictable route choices, scenic decompression stops, avoided-road preferences, arrival and parking preparation, journey buffers and low-stress departure suggestions.

Traffic frustration and stress must not be inferred from steering, acceleration, voice, facial expression or biometric signals. The user may select a preference or voluntarily report a condition. Route ranking must explain trade-offs and must not hide material safety, legal or time information.

## 11. Driver attention and interaction quality

Support context-aware notification suppression, announcement workload management, one-command media controls, voice repetition, concise next-step queries, low-pressure missed-turn recovery, configurable instruction timing, passenger-operated route editing and simplified driving interfaces.

A missed turn must trigger clear recovery instructions, not blame or repeated alerts. Passenger-operated editing must be distinguishable from driver input. Voice recognition errors must not cause silent route changes or unintended calls.

## 12. Arrival and journey continuity

Support parked-vehicle memory, parking expiry reminders, accessible return-to-car guidance, optional journey summaries, post-journey comfort check-ins, saved journey preferences, favourite rest stops, shared journey handover, break history and optional journey feedback.

Location and journey history are sensitive. Store locally where practical, synchronise only with explicit consent and provide deletion and retention controls. Do not track vehicle location continuously by default.

## 14. Evidence and limitations

Research on music and driving reports mixed effects that depend on task, music characteristics, driver and context. CMR must not claim that a genre, tempo or playlist improves safety universally.

Research supports considering movement and breaks for discomfort during long seated journeys, but it does not establish a universal medical break prescription for every person. Portuguese road-safety guidance commonly recommends breaks around every two hours; professional driving-time law is a separate regime and must not be applied to ordinary private motorists.

Motion sickness, sensory needs, air quality, heat, noise and sleep are individual and context-dependent. Use measured data and user preferences, not inferred diagnoses.

## 15. Platform support

| Capability | Phone | Tablet | Car interface | Web | Desktop |
|---|---|---|---|---|---|
| Journey wellbeing configuration | Full | Full | Parked or approved limited controls | Full | Full |
| Break reminders | Full | Full | Concise audio/approved alert | Full | Full |
| Rest-stop discovery | Full | Full | Voice-safe/approved concise flow | Full | Full |
| Media hand-off | Platform-supported | Platform-supported | Platform-supported | Provider-dependent | Platform-supported |
| Passenger profiles | Full | Full | Passenger device or approved flow | Full | Full |
| Detailed comfort history | Full | Full | Not while moving | Full | Full |
| Sensory/accessibility settings | Full | Full | Limited driving-safe settings | Full | Full |

Platform-specific permissions, app categories, vehicle policies and entitlements must be verified before implementation. A generic Android Auto or CarPlay health/comfort dashboard must not be assumed to be eligible.

## 16. Dependencies and approval gates

- Navigation and journey timing: Navigation Experience and Routing.
- Rest stops and facilities: Additional Mobility Services.
- Audio providers and content: Entertainment and Audio Experience.
- Passenger comfort: Passenger Comfort Intelligence in Additional Mobility Services.
- Medical data and condition-specific requirements: Health and Medical Device Integration.
- User preferences and synchronisation: Accounts and Personalisation.
- Alerts: Notifications and User Preferences.
- Accessibility: Accessibility and Inclusive Design.
- Privacy and retention: Security, Privacy and Account Governance.
- Evidence and freshness: CMR Data Foundation and Data Standards.

The project owner has approved these concepts at requirements level. Each implementation milestone, provider integration, personal-data processing, background collection, paid service, medical claim and public release requires separate assessment and approval.

## 17. Acceptance criteria

- No detailed browsing or configuration is required while driving.
- Navigation, hazard and emergency instructions retain audio priority.
- Every recommendation shows relevant detour, access, opening-hours and source-freshness information where available.
- User preferences are optional, editable and removable.
- No emotion, fatigue, pain, disability or medical condition is inferred.
- Missing or stale data is never presented as confirmed availability.
- Driver and passenger contexts are clearly separated.
- All health-specific functions follow the Health and Medical Device Integration specification.
- The experience remains usable when optional permissions, providers or data sources are unavailable.

## 18. Research references

The following sources inform the initial research. They do not establish a universal medical recommendation or prove that a particular CMR feature improves safety.

### Driving breaks and fatigue
- Guarda Nacional Republicana, road-safety advice. Recommends stopping for 10–15 minutes every 2–3 hours, leaving the vehicle and moving; advises stopping and sleeping when necessary: https://www.gnr.pt/Cons_PrevRodoviaria.aspx
- European Union, Regulation (EC) No 561/2006, Article 7. The 4.5-hour driving-time break requirement applies to drivers and operations within the regulation's scope. It must not be presented as the rule for every private motorist: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/
- European Commission, driving and rest-time rules: https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en

### Music and driving
- Systematic review and meta-analysis of music while driving, discussing effects on arousal and mental workload: https://pmc.ncbi.nlm.nih.gov/articles/PMC10790125/
- Meta-analysis of music and driving performance: https://www.sciencedirect.com/science/article/pii/S1369847818305060
- Research on relaxing music, driving anger and physiological measures: https://onlinelibrary.wiley.com/doi/10.1002/hfm.21031

### Physical comfort and cabin conditions
- Study comparing walking and seated breaks for discomfort during prolonged driving: https://pubmed.ncbi.nlm.nih.gov/28802463/
- Study of post-driving discomfort and gait after a two-hour simulated drive: https://pubmed.ncbi.nlm.nih.gov/34960585/
- Research on in-vehicle CO2 accumulation and ventilation: https://pubmed.ncbi.nlm.nih.gov/28873666/
- CDC travel guidance on motion sickness: https://wwwnc.cdc.gov/travel/page/motion-sickness

Use the original publication and its limitations when making product claims. A research finding from a simulator, small sample or specific population must not be generalised into a universal driver-safety claim.
