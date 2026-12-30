# Application UX and Design System Specification

**Status: Approved concept-stage requirements.** Visual implementation and final designs require separate owner review.

## 1. Purpose

Define a coherent experience across CMR's four product areas, the Those Old Times historical experience and supported form factors. Reuse shared components while allowing each product to expose the controls and information appropriate to its purpose.

## 2. Product navigation

Provide clear movement between Wiki, Maps, Navigation, What If? and Those Old Times. Preserve context when moving from an article to a mapped entity, from a place to a route, or from a historical record to its dated map state. Clearly label transitions into historical or hypothetical contexts.

Do not place every feature in the primary navigation. Use task-based hierarchy, progressive disclosure and contextual actions. Core navigation must remain predictable and reachable.

## 3. Shared design tokens and components

Define versioned design tokens for colour, typography, spacing, shape, elevation, iconography, motion, focus, density and map overlays. Components should include navigation, search, cards, lists, tables, filters, map controls, timelines, route legs, alerts, provenance labels, confidence indicators, forms, dialogs and empty/error states.

Use semantic roles and consistent interaction patterns. Colour must not be the only way to communicate status. Components need documented states, keyboard behaviour, accessibility names and responsive rules.

## 4. Platform adaptations

Specify separate layouts and interaction constraints for phone, tablet, desktop/web and supported vehicle displays. Vehicle interfaces must follow platform-specific distraction and template restrictions. A desktop layout must not simply be stretched to a phone.

Define supported screen sizes, orientation changes, split-screen behaviour, keyboard and pointer support, touch targets, safe areas and system insets. Keep feature parity realistic and publish platform-specific limitations.

## 5. Map and content composition

Define map/list split views, contextual side panels, article-to-map links, feature inspection, layer controls, route preview, timeline interaction, indoor maps and full-screen map modes. Preserve a clear hierarchy between map content, controls, navigation instructions and source information.

Map overlays must remain legible at different zoom levels and in light/dark themes. Avoid excessive simultaneous layers.

## 6. State design

Every major screen must define loading, empty, success, partial-data, stale-data, offline, permission-denied, provider-unavailable and recoverable-error states. Explain what the user can do next. Never use a blank screen to represent missing data.

## 7. Onboarding and permissions

Explain the purpose of location, notifications, background activity, camera, microphone and account permissions before requesting them. Request each permission at the point of need. The application must remain useful when optional permissions are declined.

## 8. Personalisation

Support theme, language, units, map preferences, accessibility preferences, navigation voice, alert preferences and saved modes. Keep preferences discoverable and consistent across platforms. Do not require account creation for local preferences unless synchronisation is requested.

## 9. Design review

Maintain user journeys, low-fidelity flows, interactive prototypes, design decisions and owner approvals. Test with novice and experienced users, different abilities, small screens and poor connectivity. Record usability findings and unresolved issues.

## 10. Acceptance

A design is ready for implementation only when primary flows, error states, accessibility annotations, responsive behaviour, platform constraints and acceptance criteria are documented and reviewed.

## 11. Dependencies

Depends on Product Requirements, Navigation Experience, Accessibility, Search, Notifications, Internationalisation and Platform Architecture. No final visual identity or interface is approved solely by this specification.


## Map appearance and display-aware colour tokens

The shared design system must define semantic map-colour tokens in coordination with `docs/MAP_SPECIFICATION.md`. CMR Maps owns the canonical cartographic palettes; CMR Navigation and embedded map views consume them rather than creating independent map colours.

The initial map appearance direction is:
- Dark map: pitch-black canvas (`#000000`) with road and feature colours lifted enough to preserve hierarchy and legibility.
- Light map: toasted-white warm off-white canvas, initially evaluated at `#F2E8D5`.
- Floating map controls: transparent or translucent neutral treatments where contrast, visibility, focus states and touch targets remain clear.
- Shared semantic colours and symbols for route, traffic, hazards, closures, accessibility and selected features across both themes.

Application appearance and map appearance must support system, automatic/scheduled and manual choices. A map-specific override may be independent of the application theme. Follow-system remains the default relationship unless the user chooses otherwise.

Do not rely on colour alone to communicate meaning. Validate text and symbol contrast, road hierarchy, route visibility and control discoverability across both themes, representative map densities, OLED/AMOLED and LCD displays, daylight and low-light conditions. Pure-black areas may reduce power use on OLED/AMOLED screens, but no design can guarantee prevention of burn-in or image retention.

See `docs/MAP_SPECIFICATION.md` for the canonical palette direction, control treatment, validation requirements and design references.
