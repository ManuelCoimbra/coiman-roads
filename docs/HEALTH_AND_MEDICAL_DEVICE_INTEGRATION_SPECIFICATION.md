# Health and Medical Device Integration Specification

**Status: Approved concept-stage requirements.** This document records approved concepts and candidate requirements. It does not authorise medical-device integrations, clinical functionality, personal-data collection, background processing, paid services or release.

## 1. Purpose

Define a manufacturer-independent health integration capability for CMR, with particular attention to information access during journeys. It should help users access authorised health information and device alerts through safe, low-distraction channels without repeatedly handling a phone.

The first motivating use case is continuous glucose monitoring for a driver using a compatible CGM and insulin pump. The same architecture may support other chronic conditions, mental health preferences, medication routines, wearables, care partners and passengers.

This is a cross-product capability, not a sixth CMR product. Its canonical requirements live here and connect to Navigation, Journey Wellbeing, Entertainment and Audio, Notifications, Accessibility, Accounts and Security.

## 2. Non-medical purpose and strict boundaries

CMR is not a medical device, clinical decision-support system, diagnostic service, treatment system or replacement for a manufacturer's primary medical display unless a future separately approved regulatory programme explicitly changes that intended purpose.

Initial scope is limited to:
- Presenting authorised measurements and notifications from their original source.
- Communicating source, units, measurement time, reception time and freshness.
- User-configured reminders and personal organisation.
- Helping users locate relevant facilities and plan journeys around user-entered needs.
- Providing safe audio and accessibility options.
- Sharing selected information with explicitly authorised care partners.

Do not:
- Recommend or calculate medication, insulin or treatment doses.
- Change pump, sensor, inhaler, cardiac-device or other medical-device settings.
- Diagnose, predict or interpret a medical condition.
- Claim that a user is medically fit to drive.
- Replace a device's primary display, alarms, confirmatory tests or instructions.
- Suppress, downgrade or reinterpret manufacturer-defined urgent alerts.
- Present stale, missing, estimated or third-party-derived values as current verified measurements.
- Promise that a notification will always be delivered or heard.

Any future function that interprets physiology, predicts a clinical event or informs diagnosis or treatment requires a separate intended-purpose assessment, clinical evidence, regulatory classification and explicit owner approval.

## 3. Driver Health Audio Bridge

The first technical feasibility study should be a source-independent audio and notification bridge.

It should:
- Receive authorised health observations or alerts from a supported phone integration.
- Preserve the original source and event identity.
- Announce only user-selected information and event categories.
- Use platform-supported audio focus, ducking, pause and resume.
- Keep navigation, hazard and emergency instructions at higher priority.
- Avoid requiring the driver to open CMR or another application while moving.
- Offer concise and expanded spoken formats, with the expanded form limited to safe contexts.
- Allow the user to configure announcement frequency, quiet periods and duplicate suppression.
- Clearly announce when data is delayed, unavailable or disconnected.
- Provide no guarantee that the car audio system, phone, network or platform will deliver an alert.

The initial demonstrator should use a test data source and synthetic readings. Real medical-device data must not be used in a road test until integration, safety, privacy and manufacturer requirements have been reviewed.

## 4. Health observation and provenance model

Each observation or alert must preserve, where supplied:
- Canonical CMR source and device identifiers.
- Manufacturer, product and model.
- Original application or authorised integration.
- Original source event identifier.
- Measurement type and original value.
- Original unit and any explicitly documented conversion.
- Measurement time, source publication time and CMR reception time.
- Device status, connection status and source-reported quality.
- Whether the value is measured, calculated, predicted, manually entered or relayed.
- Original alert priority and category.
- Data freshness and expiry rules.
- Permission scope and consent record.
- Transformation history and software version.

Do not infer a measurement time from reception time. Do not silently convert units or round away clinically relevant precision. Preserve original payloads only where permitted and necessary, with strict retention controls.

Use explicit states such as current, delayed, stale, unavailable, disconnected, permission revoked, source error and unknown. A missing reading is not a normal reading. A missing alert is not proof that no event occurred.

## 5. Integration architecture

Use adapters behind stable CMR contracts. Potential integration paths include:
- Manufacturer-supported APIs and SDKs.
- HealthKit and Health Connect with explicit permissions.
- FHIR-compatible clinical record services.
- Documented local device interfaces.
- Official companion-app integrations.
- Notification access where platform policy, user consent and source terms permit.
- Community or reverse-engineered interfaces only for isolated feasibility research, never as assumed production dependencies.

Every connector needs a documented owner, supported models, data types, latency, availability, authentication, rate limits, permission scopes, terms, security review, failure modes, versioning and maintenance plan.

Do not scrape protected accounts, bypass authentication, reverse engineer services for production use or store provider passwords. Unofficial connectors must be labelled experimental and must not be used for safety-critical delivery.

## 6. Diabetes and glucose monitoring

The initial domain research should cover CGM systems, insulin pumps, connected glucose meters, data hubs and care-sharing platforms.

Potential data includes glucose measurements, trend direction, measurement age, sensor status, connection status, source alerts, pump status and insulin-on-board only where the authorised source exposes it.

The system may support:
- A concise driving glucose status from an authorised source.
- User-configured spoken readings.
- Source-originated urgent alert relay.
- Trend direction and source-provided change information.
- Stale-reading and sensor-disconnection announcements.
- Pump and sensor status where available.
- User-configured pre-drive checklist and supplies checklist.
- Sensor, infusion-set and equipment replacement reminders.
- User-configured glucose monitoring reminders.
- Diabetes-related stop and facility preferences.
- Optional care-partner sharing.

The system must preserve manufacturer instructions and source limitations. It must not recommend insulin, carbohydrates, medication or treatment. It must not assume a universal glucose threshold, trend rule, alert schedule or driving restriction. Any personal monitoring interval must be configured by the user in accordance with their clinician's advice and applicable law.

### MiniMed and xDrip+ research direction

xDrip+ demonstrates vehicle-triggered spoken readings and alerts, plus an Android Auto development proposal using text-to-speech and audio focus. The proposal is not evidence of a currently approved or maintained Android Auto medical application.

MiniMed Mobile and CareLink have distinct roles and limitations. CareLink Connect is designed for care-partner viewing and is not a replacement for the pump user's primary display. No supported public Medtronic API for CMR use has been established by this research.

Community projects that access CareLink through undocumented interfaces may inform isolated compatibility research. They are not a production integration commitment. Prioritise manufacturer-authorised access and official interoperability routes.

## 7. Other chronic-condition domains

The following are candidate domains, not claims that compatible devices or reliable APIs exist for every condition.

### Cardiovascular
- Heart-rate observations.
- Blood-pressure readings.
- Source-originated irregular-rhythm notifications.
- ECG event notifications from compatible devices.
- Cardiac-device connection and status information.
- User-configured medication and appointment reminders.
- Voluntary symptom records while parked.

Do not interpret ECGs, diagnose arrhythmia or determine clinical urgency.

### Respiratory and allergy
- Smart inhaler events and dose counters where officially exposed.
- User-configured inhaler and supply reminders.
- User-provided asthma action-plan access when parked.
- Voluntary symptom check-ins.
- Pollen, air quality and smoke exposure context.
- Respiratory equipment maintenance reminders.

Do not infer that a person is having an asthma attack from location, air quality or device usage.

### Neurological
- Source-originated seizure-monitoring alerts.
- Device connection and battery status.
- User-reported migraine and symptom records.
- Light and sound sensitivity preferences.
- Neurological medication reminders.
- Cognitive accessibility and predictable guidance.
- User-approved emergency information.

Do not claim universal seizure detection or prevention. Device coverage, seizure type, false alarms and missed events must be explicit.

### Chronic pain and inflammatory conditions
- User-selected comfort profiles.
- More frequent break preferences.
- Low-vibration or smoother-road preferences where supported by reliable road data.
- Optional pain check-ins while parked.
- Temperature and environmental preferences.
- Post-journey symptom journals.

Do not diagnose pain or prescribe exercise, treatment or route choices as medical therapy.

### Kidney, digestive, autoimmune and other conditions
- User-entered treatment and appointment schedules.
- Dialysis centre and relevant facility discovery.
- Toilet and accessible facility preferences.
- User-defined hydration, food and stop preferences.
- Medical equipment packing lists.
- Temporary post-surgery or pregnancy journey profiles.
- Condition-specific reminders configured by the user.

Do not assume dietary, hydration or activity advice is appropriate for every condition.

## 8. Medication and treatment organisation

Support user-configured schedules, reminders, confirmation records, supply tracking, prescription renewal reminders, storage reminders where the user supplies requirements, and appointment planning.

A missing confirmation must be recorded as unconfirmed, not as proof that a dose was missed. CMR must not recommend whether to take, skip, repeat or change a dose. No medication interaction checker or dosing advice is included in this concept.

## 9. Mental health and emotional wellbeing

Support voluntary mood check-ins, user-selected calm journey settings, anxiety-friendly navigation preferences, low-stimulation mode, predictable guidance, user-recorded reassurance audio, optional grounding or breathing resources for appropriate parked or passenger contexts, safe-stop discovery, trusted-contact shortcuts, and verified support-service information.

Do not infer anxiety, depression, panic, anger, suicidal intent or emotional state from voice, face, music, speed, steering, location or biometrics. Do not generate a clinical risk score. Do not offer therapy or crisis assessment. Mental health support must not distract a driver or delay contacting emergency services when needed.

## 10. Sleep, fatigue and alertness

Optional wearable sleep summaries and user-reported sleep concerns may inform journey preferences. They must not be used to certify fitness to drive or automatically block a journey. Break reminders remain part of Journey Wellbeing. A user reporting sleepiness should receive safe-stop guidance without waiting for a timer.

## 11. Emergencies and care partners

Potential capabilities:
- User-activated medical emergency shortcut.
- User-approved emergency information card.
- Selected care-partner sharing.
- Time-limited caregiver access.
- Device-originated alert relay.
- Emergency facility discovery.
- User-confirmed location sharing.
- Medical equipment checklist.
- Post-incident alternative journey assistance.

Do not automatically contact emergency services based solely on a device reading or algorithm. Emergency dispatch and automatic escalation require separate legal, operational, clinical and owner approval.

## 12. Health-aware journey planning

Allow users to configure relevant facility, accessibility, stop-frequency, environmental and appointment preferences. Connect to verified healthcare facilities, pharmacies, accessible toilets, rest areas and other relevant services.

Do not infer eligibility for treatment, service availability, appointment acceptance or medical suitability. A mapped facility is not proof that it is open or can provide a particular service. Preserve opening-hour source and freshness.

## 13. Platform and vehicle interfaces

| Channel | Intended capability | Constraint |
|---|---|---|
| Android phone | Source connections, permissions, configuration and audio bridge | Background execution and notification access require platform review |
| Android Auto | Concise approved audio/notification experience | Health app category and UI eligibility are not assumed |
| Android Automotive OS | Vehicle-native integration where approved | OEM and platform policy, permissions and hardware vary |
| iPhone | HealthKit, authorised notifications and audio | Background and data access are permission- and platform-limited |
| Apple CarPlay | Approved audio or notification experiences where eligible | Health dashboard entitlement is not assumed |
| Wearables | Compatible source data and user-facing alerts | Manufacturer APIs and supported data vary |
| Web and desktop | Configuration, history and source management | Not a driving interface |

Do not build an unsupported medical dashboard for a vehicle display. Validate each platform's current rules before implementation.

## 14. Privacy, security and consent

Health data is highly sensitive. Apply data minimisation, purpose limitation, explicit permission, least privilege, encryption, access logging, retention limits, deletion, export and consent withdrawal.

- Prefer on-device processing and local storage where practical.
- Keep health data separate from public CMR geographic and Wiki records.
- Never expose health data in public contributions, maps or shared journeys.
- Do not use health data for advertising, unrelated profiling or sale.
- Do not synchronise health data by default.
- Make each source and data category separately controllable.
- Provide clear controls for care-partner access and revocation.
- Protect notifications on lock screens and shared vehicle displays.
- Avoid collecting raw audio, biometric streams or full medical records unless a separately approved purpose requires them.
- Assess GDPR special-category data requirements and whether a Data Protection Impact Assessment is required.
- Review processor, transfer, retention and deletion arrangements before any external integration.

## 15. Regulatory and clinical boundaries

Assess intended purpose and applicable EU MDR/IVDR software rules before implementing each feature. A passive presentation or organisational feature may have a different regulatory status from software that interprets physiological measurements, predicts a clinical event or informs diagnosis or treatment. Do not assume that describing software as informational removes medical-device obligations.

Clinical claims require suitable evidence and qualified review. Medical-device integrations require source authorisation and compatibility validation. The owner must approve any proposal that changes CMR's intended medical purpose.

## 16. Candidate feature inventory

The following 140 candidates are approved for concept-stage documentation and future evaluation. They are grouped under shared capabilities; they are not 140 separate applications or independent systems.

### A. Medical device connectivity and health data
1. Universal health-device connection management.
2. Manufacturer-authorised integrations.
3. HealthKit integration.
4. Health Connect integration.
5. FHIR-compatible record integration.
6. Permission-based notification integrations.
7. Local device integration where officially supported.
8. Data freshness indicators.
9. Device connection status.
10. Data-source reliability and origin labels.

### B. Diabetes and glucose monitoring
11. Driving glucose status presentation.
12. Spoken glucose readings.
13. Configurable glucose announcements.
14. Source-provided glucose trend announcements.
15. Stale glucose data alerts.
16. CGM disconnection alerts.
17. Glucose alert prioritisation.
18. Insulin-on-board presentation where authorised.
19. Insulin pump status relay.
20. Sensor life reminders.
21. Infusion set reminders.
22. User-configured pre-drive glucose checklist.
23. Diabetes supplies checklist.
24. Diabetes-related safe-stop discovery.
25. Diabetes-specific journey preferences.

### C. Heart and cardiovascular conditions
26. Heart-rate display.
27. Heart-rate source identification.
28. Irregular-rhythm notification relay.
29. ECG event notification relay.
30. Blood pressure measurement display.
31. User-configured blood pressure reminders.
32. Heart medication reminders.
33. Cardiac device status relay.
34. Voluntary cardiac symptom check-in while parked.
35. Cardiac care contact shortcut.

### D. Respiratory health and allergies
36. Smart inhaler integration.
37. Inhaler usage reminders.
38. Inhaler supply tracking where supported.
39. User-provided asthma action-plan access.
40. Respiratory symptom check-in.
41. Air-quality context for user-selected profiles.
42. Pollen exposure information.
43. Smoke exposure information.
44. Respiratory-aware stop discovery.
45. Respiratory equipment maintenance reminders.

### E. Neurological conditions
46. Seizure-monitoring alert integration.
47. Neurological device connection status.
48. Migraine alert integration where supported.
49. Migraine-aware route preferences.
50. Light sensitivity mode.
51. Sound sensitivity mode.
52. Neurological medication reminders.
53. Voluntary movement symptom records.
54. Cognitive accessibility mode.
55. User-approved neurological emergency profile.

### F. Pain, migraine and chronic discomfort
56. Chronic pain journey preferences.
57. Voluntary pain check-in.
58. Discomfort-based break preferences.
59. Low-vibration route preference.
60. Avoidance of known rough-road segments.
61. Accessible rest-stop ranking.
62. Temperature-sensitive route preferences.
63. Migraine-friendly audio settings.
64. Migraine-friendly visual interface.
65. Optional post-journey symptom journal.

### G. Medication and chronic-condition management
66. Medication schedule integration.
67. Medication reminder announcements.
68. Medication confirmation record.
69. Unconfirmed medication event tracking.
70. User-configured medication storage reminders.
71. Medication supply tracking.
72. Prescription renewal reminders.
73. Medical appointment journey planning.
74. Condition-specific packing lists.
75. Treatment schedule-aware journey planning.

### H. Mental health and emotional wellbeing
76. Voluntary mood check-in.
77. User-selected calm journey profile.
78. Anxiety-friendly navigation preferences.
79. User-configured support shortcut.
80. Safe-stop guidance when overwhelmed.
81. Optional grounding audio resources.
82. Optional breathing resources for appropriate contexts.
83. Low-stress arrival planning.
84. Trusted-person contact shortcut.
85. User-recorded reassurance messages.
86. Low-stimulation journey mode.
87. Optional emotional recovery stop discovery.
88. Optional mental wellbeing journal.
89. Verified mental health support resources.

### I. Sleep, fatigue and alertness
90. Sleep data integration.
91. Optional sleep duration summary.
92. User-reported sleep concern check-in.
93. Personalised break reminder preferences.
94. Driving duration monitoring.
95. Walking break suggestions.
96. Overnight rest planning.
97. Sleep-context-aware journey planning.
98. Rest-stop accessibility ranking.
99. Fatigue support and safe-stop shortcut.

### J. Other chronic conditions and health needs
100. Blood oxygen measurement display.
101. Temperature measurement integration.
102. User-entered kidney treatment schedules.
103. Dialysis centre discovery.
104. Digestive-condition facility preferences.
105. Inflammatory-condition comfort preferences.
106. Autoimmune-condition user profiles.
107. Temporary post-surgery journey preferences.
108. Pregnancy journey profile.
109. Medical equipment transport checklist.

### K. Emergencies and health-related incidents
110. User-activated medical emergency shortcut.
111. User-approved medical profile sharing.
112. Configurable emergency contact notification.
113. Medical device alert relay.
114. Medical device failure notification.
115. Emergency facility discovery.
116. User-confirmed emergency location sharing.
117. Medical equipment location checklist.
118. User-approved emergency information card.
119. Post-incident journey support.

### L. Health-aware journey planning
120. User-controlled health-aware journey profile.
121. Condition-specific stop preferences.
122. Medical facility proximity and discovery.
123. Pharmacy opening-hours discovery.
124. Medical supply retailer discovery.
125. Treatment and appointment-aware journey planning.
126. Suitable facility gap planning.
127. Accessible medical facility filters.
128. User-selected health-related route preferences.
129. Alternative transport support.

### M. Passengers, families and care partners
130. Separate passenger health preferences.
131. Guardian-managed child emergency information.
132. Authorised care partner notifications.
133. Passenger-controlled health information.
134. Passenger-directed health audio announcements.
135. Family medical supplies checklist.
136. Care partner journey sharing.
137. Passenger comfort and health stop requests.
138. Family medical appointment coordination.
139. Time-limited caregiver access.

### N. Privacy, reliability and accessibility
140. Granular health permissions and source-level consent management.

The following cross-cutting requirements apply to every candidate: permission revocation; local-first processing where practical; encryption; no advertising use; passenger privacy; source attribution; timestamps; freshness states; explicit missing-data states; separation of manufacturer alerts from CMR reminders; accessible interaction; audio priority; no treatment changes; and no unsupported clinical interpretation.

## 17. Research evidence and limitations

Research and implementation planning must distinguish technical capability from clinical validity and regulatory permission.

- xDrip+ demonstrates vehicle-triggered voice readings and alerts. Its Android Auto pull request describes a text-to-speech approach with audio focus, but remains unmerged and is not evidence of an approved medical vehicle application.
- MiniMed Mobile and CareLink have distinct roles. CareLink Connect is a care-partner view and does not replace the primary pump display. No supported public Medtronic API for CMR use has been confirmed.
- Community CareLink clients use undocumented interfaces. They may inform isolated research but are not production integration commitments.
- HealthKit and Health Connect provide permission-controlled health data interfaces, but do not guarantee access to every manufacturer's real-time device data.
- Android Auto and CarPlay do not automatically permit a dedicated medical dashboard. Vehicle interface eligibility must be checked against current platform rules.
- Wearable measurements can be delayed, noisy or unavailable. Never treat them as equivalent to a medical-grade measurement without evidence.
- Seizure, cardiac, glucose and respiratory devices have condition-specific limitations, supported-device lists and alert semantics. Preserve manufacturer instructions.
- Music, breathing and mood features are not clinical treatment.
- The intended purpose of each function determines the applicable regulatory assessment.

## 18. Initial feasibility study and delivery sequence

1. Define the health observation, alert, source and permission contracts.
2. Build a synthetic-data prototype of the Driver Health Audio Bridge.
3. Validate audio focus, interruption, resume, navigation priority and stale-data announcements on supported Android devices.
4. Test car Bluetooth audio without assuming Android Auto eligibility.
5. Assess Android Auto and CarPlay policy and technical eligibility separately.
6. Evaluate Health Connect and HealthKit permissions and data availability.
7. Research manufacturer-authorised CGM and pump access, beginning with MiniMed, Dexcom and Abbott.
8. Evaluate xDrip+ and Nightscout interoperability, including licences, source rights and reliability.
9. Perform privacy, threat-model, accessibility and regulatory assessments.
10. Use synthetic data for vehicle interaction tests. Conduct no live road testing with real medical alerts until safety and integration reviews are complete.
11. Expand to additional condition families only after the connector and alert architecture passes acceptance.
12. Obtain separate project-owner approval before production integration or release.

## 19. Dependencies and ownership

- Shared health entities and evidence: CMR Data Foundation.
- Source contracts and ingestion: Data Standards and Data Ingestion.
- Driver audio and vehicle interaction: Navigation Experience and Entertainment and Audio Experience.
- Journey comfort and breaks: Journey Wellbeing Experience.
- Notification priority: Notifications and User Preferences.
- Profiles and consent: Accounts and Personalisation.
- Security, GDPR and retention: Security, Privacy and Account Governance.
- Accessible interaction: Accessibility and Inclusive Design.
- Healthcare locations: Territorial Context and Additional Mobility Services.
- Platform constraints: Platform Architecture and Technology Stack.

## 20. Acceptance criteria

- Every displayed measurement identifies its source, units and relevant timestamps.
- Delayed, stale, unavailable and disconnected states are unmistakable.
- Source-originated alerts remain distinguishable from CMR-generated reminders.
- CMR never changes treatment or device settings.
- No clinical diagnosis, prediction or treatment recommendation is made in the initial scope.
- Driver interactions comply with platform and distraction rules.
- Navigation, hazard and emergency audio has priority over entertainment and optional announcements.
- User consent is granular, revocable and documented.
- Health data is not public, advertised against or synchronised by default.
- Manufacturer terms, supported devices, licences and data access are verified before connector approval.
- Synthetic data is used for early vehicle-interface tests.
- Regulatory, clinical, privacy and security reviews are completed before any higher-risk implementation.

## 21. Research references

These sources establish technical capabilities, platform constraints and examples. They do not constitute manufacturer approval for CMR, clinical validation or regulatory clearance.

### xDrip+ and vehicle audio
- xDrip+ repository and project description: https://github.com/NightscoutFoundation/xDrip
- xDrip+ pull request #1533, “Speak readings/alarms when connected to Android Auto”. The pull request describes vehicle-triggered text-to-speech and audio-focus handling. It remains an unmerged proposal and must not be represented as a supported Android Auto medical app: https://github.com/NightscoutFoundation/xDrip/pull/1533

### Medtronic MiniMed and CareLink
- MiniMed 780G system user guide. It describes MiniMed Mobile as a secondary display and CareLink Connect as a care-partner view that does not replace the real-time primary display. Consult the current local guide for the exact pump, sensor, app and market: https://origin.medtronicdiabetes.com/sites/default/files/library/download-library/user-guides/MiniMed-780G-system-user-guide-with-Guardian-sensor-3.pdf
- Medtronic Diabetes support and product documentation: https://www.medtronicdiabetes.com/customer-support

No public, supported Medtronic API for this CMR use case has been established by the research recorded here. Community clients using undocumented CareLink interfaces are research leads only.

### Platform health data and vehicle audio
- Android Health Connect Medical Records: https://developer.android.com/health-and-fitness/health-connect/medical-records
- Android Health Connect FHIR data format: https://developer.android.com/health-and-fitness/health-connect/medical-records/data-format
- Apple HealthKit clinical records: https://developer.apple.com/documentation/healthkit/accessing-health-records
- Apple HealthKit clinical-record entitlement: https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.healthkit.access
- Android audio focus and automatic ducking: https://developer.android.com/media/optimize/audio-focus
- Apple CarPlay app eligibility and entitlements: https://developer.apple.com/documentation/carplay/preparing-your-ios-app-for-carplay-development

These platform APIs do not guarantee access to real-time CGM or pump data. Car interface eligibility must be checked against current supported categories and entitlements.

### European legal and privacy framework
- Regulation (EU) 2017/745 on medical devices: https://eur-lex.europa.eu/eli/reg/2017/745/oj/eng
- Regulation (EU) 2016/679, General Data Protection Regulation: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng
- Regulation (EU) 2025/327 on the European Health Data Space: https://eur-lex.europa.eu/eli/reg/2025/327/oj/eng

Legal classification depends on intended purpose and the actual functionality. Reassess the applicable consolidated legislation and guidance before implementation or release.
