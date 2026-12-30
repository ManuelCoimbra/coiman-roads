# AML Priority B Municipal Source Audit

## 2. Odivelas

### 2.1 Municipal Geoportal and service directory

- Municipal map entry: [Geoportal Odivelas, Planta de Localização](https://geo.cm-odivelas.pt/MuniSIG/REST/sites/O_Planta_de_Localizao/map/mapservices).
- Service detail: [CartaBaseCor2025](https://geo.cm-odivelas.pt/MuniSIG/REST/sites/O_Planta_de_Localizao/map/mapservices/15), loaded by the municipal viewer on 9 September 2026.
- Underlying ArcGIS service: [InfoBase/CartaBaseCor2025 MapServer](https://geo.cm-odivelas.pt/arcgis/rest/services/InfoBase/CartaBaseCor2025/MapServer).
- Copyright attribution shown: DGOU/DPU/SIG.
- Coordinate system: ETRS 1989 Portugal TM06, WKID 3763.
- Visible layer groups include roads, railway infrastructure, public space, hydrography, topography, agroforestry and artificialised areas.

### 2.2 Relevant visible layer groups

| Layer/group | Potential CMR category | Evidence and limitations |
|---|---|---|
| Infraestrutura Rodoviária, including Estacionamentos e Utilitários | Roads, parking and road infrastructure | Group identified; parking/utilities sublayer needs schema and source-date inspection. |
| Espaço Público, including Espaço Viário and Espaço Pedonal | Pedestrian infrastructure and public realm | Useful pedestrian-space discovery. Footway accessibility attributes and routing topology are unverified. |
| Canteiros | Green infrastructure | Does not establish an individual tree inventory, species, condition or maintenance date. |
| Equipamentos de Utilização Coletiva | Public facilities | Candidate source for amenities; exact child layers and fields need inspection. |
| Instalações de Gestão Ambiental | Environmental facilities | Candidate waste/environmental infrastructure; exact facility types and operational status unresolved. |
| Infraestrutura Ferroviária, including local station | Rail access and station geography | Does not establish station entrances, accessibility or current service. |
| Hidrografia | Water features and geographic context | Not a drinking-water or public-access inventory. |

### 2.3 Rights, freshness and limitations

- DGOU/DPU/SIG is attribution information, not a Creative Commons or other reuse licence.
- The inspected service uses EPSG:3763. Verify each child layer's spatial reference.
- The September 2026 viewer load date is not the underlying dataset's last-edit date.
- No exact licence, redistribution permission, caching terms or bulk-download permission was established for the thematic layers.
- The map-service directory does not prove that every layer is publicly queryable or intended for third-party reuse.

**Assessment:** Service inspected. Odivelas exposes useful base and thematic geography for roads, parking/utilities, pedestrian space, public-use equipment and environmental-management facilities. Inspect individual child layers before treating them as datasets.

