# CMR Maps Cartography, Themes and Accessibility Specification

This document owns map colour themes, AMOLED presentation, visual hierarchy, theme preferences, cartographic consistency and map-specific accessibility validation. Use the [Map Specification index](MAP_SPECIFICATION.md) to select related map requirements.

## Map colour themes, AMOLED presentation and visual hierarchy

CMR Maps must provide a coherent light and dark map colour system. The same map data, geometry, feature hierarchy and interaction semantics must remain available in both themes. Theme changes affect presentation, not geographic meaning or data availability.

### Default theme palettes

**Dark map theme**
- Use pitch black as the base terrain and map canvas colour: `#000000`.
- Use carefully selected dark neutral surfaces for secondary panels and map controls.
- Lift road colours sufficiently above black to preserve road hierarchy, junction geometry and visual separation. Do not render important roads as indistinguishable near-black lines.
- Keep labels, road shields, traffic states, closures, hazards, public transport features and the active route readable.
- Avoid large, permanently bright control surfaces over the map.

**Light map theme**
- Use a toasted-white, warm off-white base rather than a pure white map canvas.
- Use `#F2E8D5` as an initial design candidate, subject to contrast, colour-vision and outdoor readability testing. It is not a final locked token until validated.
- Use neutral, clearly differentiated road colours and darker text and symbols.
- Keep the same semantic hierarchy and route/alert meaning as the dark theme.

The visual reference is the custom map treatment associated with Waze Chuppito, particularly its black night background, light greyish-orange daytime background and less visually dominant translucent grey reporting control. CMR must create its own original palette and assets. This reference informs the design direction and does not authorise copying proprietary assets or modifying Waze.

### AMOLED-aware controls and overlays

- Prefer transparent or translucent neutral backgrounds for floating map controls when the underlying map remains legible.
- Avoid large solid, high-luminance controls that remain fixed in one screen position for long periods.
- Use restrained outlines, shadows or scrims only where required for reliable contrast.
- Keep the current-location indicator, report controls, compass, recenter control, zoom controls and other overlays visually distinct without unnecessary filled shapes.
- Provide adequate touch targets and accessible focus/pressed/disabled states. Reducing visual fill must not make controls difficult to find or operate.
- Do not use a permanently bright status element as the only indication of an important state.

Pure-black pixels can reduce display power use on OLED/AMOLED panels. This design does not guarantee prevention of image retention or burn-in. Static elements, brightness, display settings and usage duration remain relevant. CMR must not make a burn-in prevention guarantee.

### Theme selection and synchronisation

Support:
- Follow system appearance.
- Automatic light/dark switching based on system preference or a user-configured schedule.
- Manual light or dark selection.
- An optional map-specific appearance preference, independent of the surrounding application theme.

When the map-specific preference is set to follow the application, map and application themes should change together. If the user chooses a separate map theme, preserve that choice across sessions and supported devices according to account-sync settings. Theme preference must work locally without requiring an account.

### Cartographic consistency and accessibility

- Maintain consistent feature meaning, layer ordering, road classification and interaction behaviour across themes.
- Do not encode road class, traffic severity, closure, hazard or accessibility solely through colour. Combine colour with shape, line pattern, icon, label or text where appropriate.
- Test contrast for labels, road shields, route lines, selected features, traffic overlays, disabled controls and map attribution in both themes.
- Test in bright daylight, low-light conditions, high screen brightness and representative OLED/AMOLED and LCD displays.
- Ensure route, vehicle position and next-manoeuvre context remain prominent without obscuring nearby roads or junction geometry.
- Allow future map-style variants without changing canonical geographic data or requiring separate feature databases.

### Validation and approval

Treat the palette values as initial design tokens. Validate them with representative map scenes, including dense urban streets, motorways, complex interchanges, rural roads, terrain, water, traffic, closures, public transport and accessibility layers. Record contrast results and usability findings for both themes. Final visual tokens and implementation remain subject to the relevant project-owner design and implementation approvals.

References:
- Waze Chuppito custom map skin description: https://apkmagic.com.ar/waze-navigation-live-traffic-v5-21-0-0-mod/
- Waze Chuppito map skin and translucent report control description: https://www.yourlifeupdated.net/android/prova-subito-questa-versione-mod-di-waze-per-android/
