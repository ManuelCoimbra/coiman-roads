# CMR Maps Specification

**Status: Approved product and architecture direction. This index and its child specifications do not independently authorise implementation.** Map implementation remains subject to the map-specific gate below and the [Supervised Development Workflow](SUPERVISED_DEVELOPMENT_WORKFLOW.md).

This is the canonical entry point for CMR Maps requirements. Load only the child specification relevant to the task. Follow cross-links when work spans more than one area.

## Canonical specifications

- [Core Geography and Transport](MAP_CORE_GEOGRAPHY_AND_TRANSPORT_SPECIFICATION.md). Map architecture, MapLibre integration, road and lane geometry, junctions, 3D infrastructure, street-level transport features, pedestrian infrastructure, parking, topology, quality and Wiki map embedding.
- [Specialist and Territorial Layers](MAP_SPECIALIST_AND_TERRITORIAL_LAYERS_SPECIFICATION.md). Petrol stations and forecourts, aviation facilities and landside access, territorial context, whole-network mode layers, drainage, vegetation, cycling quality, timed access and environmental exposure.
- [Cartography, Themes and Accessibility](MAP_CARTOGRAPHY_THEMES_AND_ACCESSIBILITY_SPECIFICATION.md). Light and dark themes, AMOLED presentation, overlays, theme selection, cartographic consistency, contrast and validation.
- [Basemaps and Historical Imagery](MAP_BASEMAPS_AND_HISTORICAL_IMAGERY_SPECIFICATION.md). Standard and satellite basemaps, imagery-source governance, dated historical aerial/satellite imagery, timeline controls, date comparison and integration with Those Old Times.

## Implementation boundary

CMR Maps is an independent mapping product using MapLibre and the CMR Data Foundation. It does not depend on the Flags Revamp renderer or its completion. Production implementation requires explicit project-owner approval of the scope, data sources, licences, architecture and validation plan. Runnable prototypes and application implementation remain subject to the conditional gates in the [Supervised Development Workflow](SUPERVISED_DEVELOPMENT_WORKFLOW.md).

## Loading rules

1. Start with the child specification that owns the task.
2. Load another child only when the task crosses its requirements.
3. Keep canonical detail in the child specification. Do not copy it into this index.
4. Update this index and inbound links when map specifications are added, moved or split.
