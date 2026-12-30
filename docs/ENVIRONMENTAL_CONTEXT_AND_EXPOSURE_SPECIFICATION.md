# Environmental Context and Exposure Specification

**Status: Concept-stage requirements.** This specification defines the cross-sector territorial context model and research boundaries. It does not authorise data acquisition, external contact, implementation or release.

This file owns environmental and physical-geography context, public hazard and climate information, air-quality and noise exposure, pedestrian thermal comfort and shade. It distinguishes observations, official warnings, historical records and modelled estimates.

## 7. Environment and physical geography

Connect places and mobility to authoritative information about terrain, elevation, slope, rivers, streams, lakes, reservoirs, wetlands, drainage basins, coastlines, land cover, forests, agricultural land, urban areas, ecological corridors, protected areas, habitats, air quality, noise, heat, shade, surface water and public recreation areas.

Record measurement location, spatial and temporal resolution, method, reference period, publisher, licence and uncertainty. Distinguish direct measurement, official classification, remote-sensing interpretation and modelled estimates. Do not present environmental layers as real-time conditions unless the source provides current observations.

## 8. Hazards, climate and civil protection

Connect public hazard and climate information to affected places, infrastructure and services:
- River, surface-water, coastal and groundwater flooding.
- Wildfire, smoke, drought and extreme heat.
- Landslides, rockfalls, erosion, subsidence and coastal change.
- Severe wind, rainfall, snow, ice, lightning and storms.
- Earthquake, tsunami and volcanic hazards where relevant.
- Industrial or technological incidents where competent authorities publish suitable public information.

Keep historical events, current official warnings, observed conditions, susceptibility maps, climate projections and hypothetical scenarios separate. Store source, model, resolution, scenario, reference period, issue time, effective time, expiry, uncertainty and update cadence.

CMR may show official public warnings, affected transport links and general preparedness information. It must not issue evacuation orders, replace civil-protection instructions, predict exact events or expose sensitive emergency plans.

## Environmental exposure and pedestrian microclimate extensions

Extend the existing environmental context model with three linked but separately measured or modelled domains:

### Air quality exposure
- Represent monitoring stations, station type, measured pollutants, measurement period, validation state, publication time and retrieval time.
- Distinguish roadside, urban-background, suburban, rural, industrial and other station classifications when supplied by the publisher.
- Support pollutant-specific observations, historical series, official forecasts and modelled spatial estimates as different evidence types.
- Allow route and destination comparisons only when spatial and temporal resolution support them. Identify station distance, coverage gaps and model uncertainty.
- Never present a station measurement as the measured concentration on every nearby street. Label interpolated and modelled values explicitly.

### Environmental noise exposure
- Represent strategic and municipal noise-map editions, transport source, indicator, reference period, calculation method, geographic resolution and responsible authority.
- Support Lden and Lnight where supplied, retaining the original units and definitions.
- Allow users to compare modelled exposure around destinations and along routes, including quieter alternatives where the network and data justify the comparison.
- Preserve map edition history. A strategic noise map is not a live sound-level measurement and must not be presented as one.

### Pedestrian thermal comfort and shade
- Combine weather observations and forecasts with building geometry, tree canopy, land cover and solar position only where the inputs have suitable coverage and resolution.
- Distinguish air temperature, land-surface temperature, shade estimates and derived thermal-comfort indicators.
- Support time-of-day and seasonal route comparisons, shaded public spaces and verified public drinking-water locations.
- Do not infer street-level shade from coarse satellite pixels or treat a regional heat-island layer as a pedestrian-level measurement.
- Publish model inputs, resolution, assumptions, validation status and uncertainty.

These capabilities extend Environmental Journey Intelligence and the Climate and Network Resilience Atlas. They do not create independent environmental databases. Preserve source rights, publication and retrieval dates, geographic coverage and model version for every derived layer.
