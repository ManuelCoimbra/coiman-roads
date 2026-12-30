# Health and Medical Device Integration Specification

**Status: Approved concept-stage requirements.** This documentation records approved concepts and candidate requirements. It does not authorise medical-device integrations, clinical functionality, personal-data collection, background processing, paid services or release.

This is the canonical entry point for CMR health-related requirements. It separates architecture and safety rules from condition-domain requirements, candidate features and research references. Load only the files needed for the current task. Original section numbers remain unchanged for traceability.

## Canonical documents

| Area | Canonical specification |
|---|---|
| Integration architecture, data provenance, privacy, security, legal boundaries and acceptance | [Health Integration Architecture and Governance](HEALTH_INTEGRATION_ARCHITECTURE_AND_GOVERNANCE_SPECIFICATION.md) |
| Diabetes, chronic conditions, medication, mental health, sleep, emergencies and journey support | [Health Condition and Journey Support](HEALTH_CONDITION_AND_JOURNEY_SUPPORT_SPECIFICATION.md) |
| Approved concept-stage candidate features | [Health Feature Candidate Catalogue](HEALTH_FEATURE_CANDIDATE_CATALOGUE.md) |
| Research evidence and bibliography | [Health Research References](HEALTH_RESEARCH_REFERENCES.md) |

## Ownership and boundaries

This capability remains cross-product. It does not create a separate CMR product. Health information must remain optional, source-attributed, freshness-aware and subject to the non-medical purpose and strict safety boundaries in the architecture specification. No child document authorises device integration, treatment guidance, clinical decisions, background collection or release.
