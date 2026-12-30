# Accounts, Synchronisation and Personalisation Specification

**Status: Approved concept-stage requirements.** This does not authorise production accounts, identity providers or collection of personal data.

## 1. Purpose

Define optional CMR identity, profile, preferences and cross-device synchronisation. External transport credentials and operator accounts remain governed by [Mobility Accounts, Credentials and Permits](domains/mobility/mobility-04-37-mobility-accounts-credentials-permits-and-vehicle-ac.md#37-mobility-accounts-credentials-permits-and-vehicle-access).

## 2. Guest-first use

Allow core public browsing, Wiki reading, map exploration and available route planning without account creation where technically and legally possible. Explain which features require an account and why. Do not block basic use to increase registration.

## 3. Account and profile model

Separate authentication identity from user profile, preferences, saved content, vehicle profiles, accessibility preferences and external credentials. A user may maintain local-only settings or opt into an account for synchronisation. Never infer age, identity, disability, enrolment or vehicle ownership.

## 4. Device and session management

Show active sessions and recognised devices. Allow users to revoke sessions, sign out remotely and review account security events. Provide secure recovery and multi-factor authentication options appropriate to risk.

## 5. Synchronisation

Define which records synchronise, conflict rules, encryption, deletion propagation, offline edits and account migration. Use versioned records and explicit conflict resolution for changes that cannot safely merge. Never silently replace a newer preference or saved journey.

## 6. Shared devices and profiles

Support privacy-conscious shared-device use. Make account switching clear and prevent one user's saved destinations, travel history, credentials or notifications from appearing in another user's session. Provide guest mode and local profile deletion.

## 7. User control

Allow users to inspect, edit, export, pause synchronisation and delete their account and associated data, subject to lawful retention requirements. Explain what is stored locally, remotely and by connected providers.

## 8. Personalisation boundaries

Personalise route and interface preferences only from explicit settings or permitted data. Keep automatic behaviour optional, explain its basis and provide reset controls. Do not use sensitive mobility data for advertising or unrelated profiling.

## 9. Dependencies

Depends on Security and Privacy, Notifications, Offline, UX, Data Foundation and external credential governance. Identity provider, account architecture, retention and hosting decisions require separate approval.

## Health profiles and permissions

Health preferences and device connections must be separate from general account identity, saved journeys and vehicle profiles. Support local-only use where practical. Each connected source and data category requires a separate permission scope, clear purpose, review and revocation path.

Health data synchronisation must be off by default and separately opt-in. Care-partner access must be explicit, scoped, time-limited where appropriate and revocable. Shared-device and passenger contexts must not expose one person's health data to another. See `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`.
