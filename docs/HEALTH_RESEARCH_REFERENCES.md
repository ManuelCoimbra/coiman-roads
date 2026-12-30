# Health Integration Research References

**Status: Approved concept-stage requirements.** This documentation records approved concepts and candidate requirements. It does not authorise medical-device integrations, clinical functionality, personal-data collection, background processing, paid services or release.

This file owns the research bibliography used by the CMR health-integration specifications. Recheck source availability, current terms and legal versions before relying on a reference for implementation or release.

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
