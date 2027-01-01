# Health Integration Architecture and Governance Specification

**Status: Approved concept-stage requirements.** This documentation records approved concepts and candidate requirements. It does not authorise medical-device integrations, clinical functionality, personal-data collection, background processing, paid services or release.

This file owns the health integration architecture, observation provenance, platform boundaries, privacy, security, regulatory limits, research limitations, delivery gates and acceptance criteria.

## 1. Purpose

Define a manufacturer-independent health integration capability for CMR, with particular attention to information access during journeys. It should help users access authorised health information and device alerts through safe, low-distraction channels without repeatedly handling a phone.

The first motivating use case is continuous glucose monitoring for a driver using a compatible CGM and insulin pump. The same architecture may support other chronic conditions, mental health preferences, medication routines, wearables, care partners and passengers.

This is a cross-product capability, not a separate CMR product. Its canonical requirements live here and connect to Navigation, Journey Wellbeing, Entertainment and Audio, Notifications, Accessibility, Accounts and Security.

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
