# Accessibility and Inclusive Design Specification

**Status: Approved concept-stage requirements.** Accessibility claims require testing and evidence. This document does not certify CMR as compliant.

## 1. Purpose

Make every CMR product usable by people with different sensory, motor, cognitive and communication needs. Accessibility applies to the complete application, not only route calculation.

## 2. Conformance target

Use WCAG 2.2 Level AA as the principal target for applicable web content and interfaces, alongside relevant platform accessibility guidance and applicable European legal requirements. Maintain a dated conformance assessment and document exceptions. WCAG does not by itself certify native applications or physical infrastructure.

Reference: https://www.w3.org/TR/WCAG22/

## 3. Interface requirements

Support screen readers, semantic labels, logical focus order, keyboard navigation, switch access, scalable text, reflow, sufficient contrast, visible focus, reduced motion, captions and text alternatives. Never use colour alone to convey route status, warnings, verification or map categories.

Touch targets and controls must be usable with limited dexterity. Avoid time limits where possible and provide ways to extend or disable them when appropriate.

## 4. Cognitive accessibility

Use consistent terminology, predictable navigation, plain language, clear error recovery and limited simultaneous choices. Explain unfamiliar transport terms. Provide simplified views without removing essential safety or uncertainty information.

## 5. Maps and spatial information

Every essential map action needs an accessible alternative. Provide searchable lists, text descriptions, structured route instructions, accessible feature summaries and non-map ways to compare locations. Do not rely on colour-coded lines or spatial position alone.

## 6. Navigation and travel preferences

Allow users to specify mobility and sensory requirements such as step-free paths, lift dependence, maximum walking distance, reduced stairs, quieter routes where evidence exists, lower-gradient paths and assistance needs. Do not infer a user's disability. Preferences are user-controlled and may be temporary.

Accessibility routing must distinguish verified access, reported conditions, modelled suitability and unknown status. A route is not guaranteed accessible merely because no barrier is recorded.

## 7. Public transport and buildings

Represent lifts, ramps, stairs, tactile guidance, accessible toilets, boarding assistance, platform gaps and accessible entrances only where reliable evidence exists. Show source and verification date. A facility's existence does not prove that it is operational at journey time.

## 8. Testing and participation

Include automated checks, assistive-technology tests and usability testing with people with relevant access needs. Test mobile, desktop, map, voice, search, account, notification and offline flows. Record findings, severity, remediation and retest evidence.

## 9. Acceptance

Critical journeys must be completable without relying on a single sensory channel. Blocking accessibility defects must prevent release of the affected flow. Publish known limitations and avoid unsupported compliance claims.

## 10. Dependencies

Depends on UX, Maps, Routing, Places and Public Transport, Offline, Notifications and QA. Physical infrastructure data quality remains separate from digital interface accessibility.

## Health-related accessibility

Health and Journey Wellbeing experiences must support screen readers, scalable text, voice interaction, predictable announcements, reduced motion, low-stimulation presentation and accessible controls. Driver-facing information must remain concise and avoid requiring visual interaction while moving.

Support user-selected sensory, cognitive, mobility and communication preferences without inferring disability or medical status. Provide passenger-specific and parked-only experiences where detailed information is necessary. See `docs/JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md` and `docs/HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`.
