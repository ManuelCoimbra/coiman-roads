# Security, Privacy and Account Governance Specification

**Status: Approved concept-stage requirements.** No accounts, personal-data processing, tracking or external integrations are authorised for production by this document.

## 1. Purpose

Define security and privacy controls shared across CMR clients, services, data pipelines, accounts and external integrations. Apply privacy and security by design and by default.

## 2. Threat modelling

Maintain threat models for mobile, web, desktop, vehicle interfaces, APIs, data pipelines, map contributions, account connections and operational tools. Consider account takeover, credential theft, location exposure, malicious reports, data poisoning, supply-chain compromise, abuse of privileged access, scraping and denial of service.

Review threats when architecture, data categories, integrations or permissions change.

## 3. Identity and access

Use least privilege, role-based permissions and separation of duties. Distinguish public users, contributors, reviewers, editors, maintainers, service accounts and administrators. Require stronger authentication for privileged actions. Support secure account recovery, session revocation and device/session visibility.

Do not embed provider secrets in client applications. Store credentials in managed secret systems and rotate them under documented procedures.

## 4. Data classification

Classify public, internal, confidential, personal, sensitive personal and security-sensitive information. Apply controls for collection, access, transfer, storage, export, retention and deletion. Generalise sensitive utility, emergency, security and small-population data before public release.

## 5. Location and mobility privacy

Location, saved journeys, travel patterns, vehicle profiles and travel journals require clear purposes and separate controls. Prefer on-device processing and short retention. Do not enable continuous tracking by default. Separate consent for distinct purposes and make withdrawal as easy as granting consent.

Do not expose an individual's travel history through public contributions, analytics or shared devices. Apply privacy review to features involving minors, schools, homes or recurring routines.

## 6. Security controls

Define secure transport, encryption at rest where appropriate, secure local storage, input validation, output encoding, access checks, rate limits, audit trails, dependency scanning, signed releases, secure update channels, backup protection and vulnerability response.

Use OWASP ASVS 5.0 as a reference for applicable web and service controls. Select verification levels based on risk and document exclusions: https://asvs.owasp.org/

## 7. Data rights and GDPR

Maintain processing purposes, lawful basis, data categories, recipients, retention, transfers, user rights and processor relationships. Assess whether a Data Protection Impact Assessment is required. Support access, correction, portability, restriction, objection and erasure where applicable.

Reference GDPR, including Articles 5, 25, 32 and 35: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/

## 8. Audit and incident response

Log security-relevant events without collecting unnecessary personal content. Protect logs from tampering and restrict access. Define incident classification, containment, investigation, notification assessment, recovery and post-incident review. Keep legal notification decisions with the responsible controller and competent advisers.

## 9. External providers

Review provider security, data location, subprocessors, retention, access scopes, breach terms, export and deletion mechanisms before integration. Revoke unused credentials and document service dependencies.

## 10. Release gates

No production release involving accounts or personal data without a documented threat model, privacy review, security test results, retention schedule, access-control review and owner approval.

## 11. Dependencies

Applies across all CMR specifications. It complements, rather than replaces, source licensing, domain safety and data-governance rules.

## Health and medical information

Health observations, medical-device events, chronic-condition preferences and medication schedules are sensitive data. Apply granular source permissions, purpose limitation, local-first processing where practical, encryption, access controls, retention limits, export and deletion controls, and consent withdrawal.

Do not synchronise health data by default. Keep health information separate from public Wiki, map and contribution records. Do not use it for advertising, unrelated profiling or sale. Protect lock-screen and shared-vehicle notifications. Review GDPR special-category data obligations and whether a Data Protection Impact Assessment is required before processing.

Manufacturer credentials must never be embedded in client applications or stored as plain text. Prefer authorised APIs and platform health frameworks. Do not use undocumented interfaces as production dependencies. See `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`.
