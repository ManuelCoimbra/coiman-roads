# AML Priority B Municipal Source Audit

## 7. Montijo

### 7.1 Municipal ArcGIS REST services

- Municipal ArcGIS REST directory: [Montijo services](https://mtgeo.mun-montijo.pt/arcgis/rest/services/).
- Detailed cartography service: [CARTOGRAFIA/CARTOGRAFIA MapServer](https://mtgeo.mun-montijo.pt/arcgis/rest/services/CARTOGRAFIA/CARTOGRAFIA/MapServer).
- Planning service: [ORDENAMENTO/PDM_SIG MapServer](https://mtgeo.mun-montijo.pt/arcgis/rest/services/ORDENAMENTO/PDM_SIG/MapServer).
- Additional PDM vector service: [ORDENAMENTO/PDM MapServer](https://mtgeo.mun-montijo.pt/arcgis/rest/services/ORDENAMENTO/PDM/MapServer).

### 7.2 Detailed cartographic layers

The municipal 1:2,000 cartography service exposes feature groups including:
- Antennas and high-voltage infrastructure.
- Walls, fences, kerbs and hedges.
- Wells, ditches and watercourses.
- Buildings.
- Parking.
- Roads.
- Green areas.
- Leisure and recreation areas.

This is detailed cartographic evidence. The existence of a mapped road or green area does not establish public access, maintenance, accessibility, or whether the geometry is current.

### 7.3 Planning and equipment layers

The PDM_SIG service identifies:
- Existing and planned railway networks.
- Existing and planned national roads.
- Existing and planned municipal roads and paths.
- Water bodies.
- Urban planning and restriction maps.
- RAN and REN maps.
- Urbanised and urbanisable equipment areas.
- Public equipped urban green-space areas.

The inspected layer catalogue includes:
- Área Urbanizável Equipamento, layer 300.
- Espaço Verde Urbano - Público Equipado, layer 312.
- Área Urbanizada de Equipamento, including areas under the Canha and Pegões urban-area groups.

The services declare ETRS 1989 Portugal TM06, WKID 3763. The inspected PDM_SIG service identifies copyright text as SIG/CMM, supports JSON, GeoJSON and PBF, and has a 1,000-record maximum response count.

### 7.4 Rights, freshness and readiness

- SIG/CMM is attribution text, not an open licence.
- The layer catalogue exposes technical query formats and response limits, not permission to reuse or redistribute.
- Planning layers distinguish existing, planned and urbanisable networks/areas. Do not convert planned roads or reserved equipment land into existing assets.
- The exact last-edit date and source-data date were not established.
- The 1:2,000 cartography is promising for local spatial context, but scale alone does not establish positional accuracy, topology or current status.
- No open licence or caching/redistribution terms were verified for the inspected services.

**Assessment:** Service inspected. Montijo has the most technically explicit service evidence in this batch: detailed 1:2,000 cartography, planning layers, EPSG:3763, GeoJSON support and a 1,000-record response limit. Reuse rights and actual feature freshness remain unresolved.

