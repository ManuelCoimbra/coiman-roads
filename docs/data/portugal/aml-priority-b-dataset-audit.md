# AML Priority B: Odivelas and Palmela Municipal Source Audit

**Checked:** 30 December 2026  
**Scope:** Odivelas and Palmela.  
**Status:** Public portal, service-directory and service-metadata inspection only. No datasets were downloaded, bulk queried, imported, cached or tested in a CMR application.

This is the first Priority B audit under the [AML municipal source inventory](aml-municipal-source-inventory.md). A visible map layer is evidence of a municipal GIS category, not proof of a reuse licence, completeness or operational validity.

## 1. Assessment summary

| Municipality | Exact evidence inspected | Useful categories | Licence position | Readiness |
|---|---|---|---|---|
| Odivelas | Geocortex public map-service directory; CartaBaseCor2025 service details and layer catalogue | Roads, parking/utilities, pedestrian space, public-use equipment, environmental-management facilities, rail and hydrography | Copyright attribution shown as DGOU/DPU/SIG for the inspected base-map service; no general data-reuse licence established | Service inspected; thematic-layer rights unresolved |
| Palmela | ArcGIS REST service directories, layer catalogues and municipal 2025 smart-territory action plan | Taxi ranks, shelters, rail stations, pedestrian crossings, traffic calming, roads, emergency routes, public equipment, associations, water/sanitation and municipal Wi-Fi initiatives | No resource-level licence established for inspected services | Service inspected; rights and freshness unresolved |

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

## 3. Palmela

### 3.1 Municipal Geoportal and source services

- Municipal geoportal: [Geoportal Câmara Municipal de Palmela](https://geoportal.cm-palmela.pt/).
- Official municipal site: [Câmara Municipal de Palmela](https://www.cm-palmela.pt/).
- Public map-service directory: [INTER_Mapas](https://geoportal.cm-palmela.pt/MuniSIG/REST/sites/INTER_Mapas/map/mapservices).
- Road and mobility service: [rede_viaria_dashboard MapServer](https://geoportal.cm-palmela.pt/arcgis/rest/services/rede_viaria_dashboard/MapServer).
- Public equipment and local-economy service: [Freguesias MapServer](https://geoportal.cm-palmela.pt/arcgis/rest/services/Freguesias/MapServer).
- Planning service: [GestaoUrbanistica MapServer](https://geoportal.cm-palmela.pt/arcgis/rest/services/GestaoUrbanistica/MapServer).
- Inspected services declare ETRS 1989 Portugal TM06, WKID 3763. The road dashboard supports JSON, GeoJSON and PBF query formats and has a 2,000-record response limit.

### 3.2 Road and public mobility layers

The road dashboard exposes these relevant layers:

| Layer ID | Layer | Potential CMR category |
|---:|---|---|
| 17 | Praça de Taxis | Taxi ranks |
| 18 | Abrigos | Shelters; exact type needs schema confirmation |
| 21 | REFER - Estações | Railway stations |
| 27 | Candeeiros de passadeira | Pedestrian crossing lighting |
| 28 | Sinalização Vertical Concelho | Road signage |
| 29 | Rotundas | Roundabouts |
| 30 | Lombas Redutoras de Velocidade e Sinalização Luminosa Automática | Traffic calming and signalised crossings |
| 31 | Vias Estratégicas de Proteção e Socorro | Emergency access routes |
| 32–33 | Paved and unpaved municipal roads | Road network |
| 34 | Manutenção de caminhos | Road/path maintenance |
| 36 | Vias com trânsito Proibido a Pesados | Heavy-vehicle restrictions |
| 39–40 | Caminhos Florestais - Combate a Incêndios | Forest fire access routes |
| 42 | Estradas Municipais e Caminhos Municipais | Municipal roads and paths |
| 43 | Arruamentos privados de uso público | Private roads with public use |
| 44 | Zona de Coexistência | Shared-space traffic zone |

Other visible layers include railway acoustic barriers, railway protection areas, railway infrastructure, accident locations and temporary passenger-access platforms.

**Assessment:** Useful road and mobility discovery. Layer names do not establish complete routing rules. A restriction requires feature attributes, effective dates, legal source and geometry validation. Private roads with public use must remain distinct from publicly owned municipal roads.

### 3.3 Public facilities and associations

The [Freguesias service directory](https://geoportal.cm-palmela.pt/munisig/rest/sites/INTER_Freguesias/map) identifies an Economia e Equipamentos group with:
- Atividades Económicas, layer 4.
- Equipamentos Coletivos e Associações, layer 5.

The same map includes municipal road/path maintenance and paved/unpaved municipal roads. The inspected directory does not expose a resource-level licence, facility schema, update date or completeness evidence.

**Assessment:** Useful public-facility discovery. The combined category may contain different ownership, access and opening semantics. An association is not automatically a public service, and a collective facility is not automatically freely accessible.

### 3.4 Water, sanitation and utility layers

The Palmela service legend exposes:
- Domestic and stormwater inspection chambers and collectors.
- Road gullies and drains.
- Water-network installations and pressure.
- Water-network ruptures with year categories from 2015 through 2026.
- Road network, buildings, hydrography and administrative boundaries.

The legend distinguishes water installations with active/inactive installation and contract states, including records without information. These are utility-management categories, not drinking fountains or public water points.

**Assessment:** Useful infrastructure context, with possible operational sensitivity. Do not ingest or publish detailed utility-network geometry or incident information without a separate sensitivity and rights assessment. A legend proves the existence of map categories, not current completeness or reuse rights.

### 3.5 Municipal trees, Wi-Fi and smart-territory plan

Palmela's June 2025 [Plano de Ação Local de Territórios Inteligentes](https://www.cm-palmela.pt/cmpalmela/uploads/writer_file/document/26806/plano_de_acao_local.pdf) describes the municipal data ecosystem. It states that Palmela had published georeferenced data on its municipal website for several years, while identifying the need to broaden formats, strengthen data governance and ensure continuous updating.

The plan identifies collective facilities across health, education, culture, sport, justice, social security, public safety and civil protection. It also lists municipal and regional initiatives including selective bio-waste collection, public Wi-Fi in the historic centre and Serra do Louro, WiFi4EU in tourist areas, the municipal GIS and a municipal water-loss management system. This is evidence of programmes and intended service areas, not a current geospatial point dataset or proof that a Wi-Fi access point is operating.

A September 2025 publication titled [Projeto do Regulamento Municipal do Arvoredo Urbano](https://www.cm-palmela.pt/cmpalmela/uploads/document/file/21202/projeto_do_regulamento_municipal_do_arvoredo_urbano_do_concelho_de_palmela.pdf) describes a proposed georeferenced urban-tree register, including location, identification, characteristics, health condition and interventions. The document is explicitly a draft regulation project. It does not prove that the register is already published, complete or available under an open licence.

### 3.6 Rights, freshness and limitations

- The inspected ArcGIS directories expose map layers and query capabilities, but no resource-level open licence was established.
- The road dashboard uses EPSG:3763 and supports JSON, GeoJSON and PBF, with a 2,000-record response limit. These are technical capabilities, not reuse permission.
- The 2015–2026 year categories in the water-network legend do not prove that every year has current records.
- The 2025 smart-territory plan is a strategic document, not a dataset licence or current operational inventory.
- The draft tree regulation is not evidence that the planned tree register is operational.
- No exact data update date, completeness denominator or operational validation was established for the public amenity layers in this pass.

**Assessment:** Service inspected. Palmela exposes a broad municipal GIS ecosystem, with useful road, public transport, facility, public-space, utility and emergency-access categories. Its 2025 plan independently identifies data governance and continuous updating as development needs.

## 4. Cross-municipality findings

### Most useful discoveries

- **Odivelas:** public-space and pedestrian-space groups, parking/utilities, collective-use equipment and environmental-management installations, using EPSG:3763.
- **Palmela:** detailed road and mobility layers, including taxi ranks, shelters, rail stations, pedestrian-crossing lighting, traffic calming, emergency routes, maintenance and heavy-vehicle restrictions.
- **Palmela:** collective equipment and association layer, plus a municipal smart-territory plan documenting public-service categories and data-governance gaps.
- **Palmela:** proposed urban-tree register and public Wi-Fi initiatives worth tracking, but neither was verified as a current, open, downloadable geospatial dataset.

### Unresolved for both municipalities

- Exact resource-level licences and attribution conditions.
- Actual last-edit dates and update cadence for each layer.
- Feature-level public access, operating status and ownership.
- Geometry type, positional quality and attribute completeness.
- Whether query/export is permitted for reuse and what rate/volume restrictions apply.
- Cross-municipality identifiers and duplicate handling.
- Whether displayed layers are current, historical, internal-management or planning-only information.

## 5. CMR product suitability

| Dataset class | Wiki | Maps | Navigation | What If? |
|---|---|---|---|---|
| Public facilities and collective equipment | Candidate after identity, access and service verification | Candidate after rights and schema checks | Only verified public entrances and access conditions | Candidate for service-access analysis |
| Pedestrian/public space | Candidate for place context | Candidate after geometry and rights validation | Requires continuous topology, accessibility attributes and current restrictions | Candidate for pedestrian-access scenarios |
| Taxi ranks, shelters and rail stations | Candidate after operator and service checks | Candidate after rights and current status | Requires verified boarding/access points and service context | Candidate for multimodal-access analysis |
| Road restrictions and traffic calming | Only with authoritative, dated evidence | Candidate after legal/source review | Requires legal meaning, direction, vehicle class, effective dates and topology validation | Candidate for network scenarios after validation |
| Emergency access routes | Context only, with source and date | Requires reviewed operational meaning | No public routing instructions without authority and safety validation | Candidate for resilience analysis with sensitivity review |
| Water and sanitation infrastructure | Not a public drinking-water inventory | Only after sensitivity and rights review | Not a routing input by default | Candidate for infrastructure scenarios after authorisation |
| Trees and green infrastructure | Candidate when individual assets and attributes are verified | Candidate after rights and freshness review | Only verified physical constraints or accessibility effects | Candidate for environmental/service analysis |

## 6. Next research actions

1. **Odivelas:** inspect child layers under public equipment, environmental facilities, parking/utilities and pedestrian space. Record exact IDs, fields, geometry, last-edit metadata, CRS and resource rights.
2. **Palmela:** inspect layer metadata for taxi ranks, shelters, rail stations, collective equipment, pedestrian lighting, traffic calming, emergency routes and public-use private roads.
3. Confirm whether Palmela's public tree register described in the draft regulation has become an operational public resource.
4. Verify the current status and exact locations of Palmela's municipal Wi-Fi initiatives from an official public resource.
5. Inspect Mafra, Sintra, Barreiro, Montijo and Alcochete.
6. Update the 18-municipality coverage matrix only with evidence-backed states. Keep uninspected amenity categories marked “not assessed”.

## 7. Approval boundary

This audit covers public portal, map-service directory, layer-catalogue and published-document inspection only. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformations, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

Before any separately approved data operation, follow the [AML laptop-first development and storage plan](../../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md). Preserve source-specific licence, attribution, provenance, update date, CRS, service limits, sensitivity and product-specific readiness.
