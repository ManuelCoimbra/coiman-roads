# Health Condition and Journey Support Specification

**Status: Approved concept-stage requirements.** This documentation records approved concepts and candidate requirements. It does not authorise medical-device integrations, clinical functionality, personal-data collection, background processing, paid services or release.

This file owns condition-domain requirements and journey-support concepts. The architecture and safety contract remains in [Health Integration Architecture and Governance](HEALTH_INTEGRATION_ARCHITECTURE_AND_GOVERNANCE_SPECIFICATION.md).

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
