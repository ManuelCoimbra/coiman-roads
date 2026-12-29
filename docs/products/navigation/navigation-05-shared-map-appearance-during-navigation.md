# Navigation Experience and Distribution Specification: Part 5

# CMR Navigation Experience, Traffic Signal Intelligence and App Distribution

**Status: Concept-stage product specification. This document does not authorise implementation, production data collection, APK publication or store submission.**


## Shared map appearance during navigation

CMR Navigation must use the shared CMR Maps cartographic theme system defined in `docs/MAP_SPECIFICATION.md`. Navigation must not introduce a separate, conflicting map palette.

- Use the pitch-black `#000000` map canvas in the default dark map theme, with road colours adjusted for clear hierarchy and contrast.
- Use the toasted-white warm off-white map canvas in the default light map theme. The initial `#F2E8D5` value remains subject to validation.
- Support system, scheduled and manual theme selection, plus an optional map-specific theme independent of the application appearance.
- Keep the active route, current position, next manoeuvre, lane guidance, road labels, speed-limit information and critical alerts legible in both themes.
- Use restrained translucent or transparent map controls where contrast and touch-target requirements remain satisfied. Avoid large fixed bright overlays that remain in one position throughout navigation.
- Keep traffic, hazard, closure and route semantics consistent across themes. Never rely on colour alone for a safety-relevant state.
- Preserve the map theme during route recalculation, screen transitions, orientation changes and supported vehicle-display transitions.
- Validate the active-navigation layout on OLED/AMOLED and LCD displays, in daylight and low-light conditions.

The AMOLED-aware palette is a display-design choice, not a guarantee against burn-in or image retention. Navigation must retain the shared map specification's accessibility and validation requirements.

