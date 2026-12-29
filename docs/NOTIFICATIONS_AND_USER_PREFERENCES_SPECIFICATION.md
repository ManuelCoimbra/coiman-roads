# Notifications and User Preferences Specification

**Status: Approved concept-stage requirements.** Push services and background notification delivery are not authorised by this document.

## 1. Purpose

Provide one consistent notification and preference system for CMR alerts, saved journeys, service changes, account events and user-submitted reports.

## 2. Notification channels

Potential channels include in-app inbox, push notifications, email and navigation voice/audio alerts. Channel availability depends on platform permissions, user settings and approved infrastructure. Do not send the same event repeatedly through every channel by default.

## 3. Event categories and priority

Define categories for safety-relevant disruptions, journey changes, public transport service alerts, saved-place updates, data corrections, account security and product announcements. Every event needs a severity, source, creation time, expiry or recheck rule, affected entities and deduplication identity.

Emergency and safety-related messages require stricter evidence and delivery review. CMR is not an emergency dispatch service.

## 4. User controls

Allow category, channel, journey, location, operator and time-window preferences. Support quiet hours, temporary pause, frequency limits and clear all controls. Essential account-security messages may have separate rules, explained to the user.

## 5. Relevance and deduplication

Notify only when an event meets a defined relevance rule. Group updates to the same incident and suppress repeated unchanged alerts. Do not send an alert after it expires or after a journey has been cancelled unless the user needs a correction.

## 6. Navigation context

Voice alerts must be concise, unambiguous and prioritised by driving relevance. Personality, humour and local content must never alter critical facts or interrupt safety-critical instructions. Vehicle interfaces must follow platform rules.

## 7. Delivery state and history

Distinguish created, queued, sent, delivered where confirmed, opened and expired. Do not claim delivery when the provider supplies no delivery evidence. Retain a user-visible history with configurable retention.

## 8. Permissions and privacy

Request notification permission only after explaining the benefit. The app must remain useful when permission is denied. Do not use notification content to expose sensitive journey details on a locked screen by default.

## 9. Dependencies

Depends on Live Disruption, Routing, Accounts, Security, UX and Operations. Provider selection, background processing, retention and costs require separate approval.

## Health and medical-device notifications

Health-device events may be supported as a distinct notification category with source-defined priority, original event identity, measurement time, reception time, freshness, connection state and delivery state. Keep manufacturer alerts separate from CMR-generated reminders.

The user must control which events can be spoken, displayed or shared. Sensitive health content must not appear on a lock screen or shared vehicle display by default. Do not suppress or downgrade a source-defined urgent medical alert. Do not claim that an alert was delivered or heard without evidence from the platform.

The Driver Health Audio Bridge is subject to `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`. Navigation, hazard and emergency instructions retain higher audio priority.
