# AML Priority B: Municipal Source Audit

**Checked:** 30 December 2026  
**Scope:** Odivelas, Palmela, Mafra, Sintra, Barreiro, Montijo and Alcochete.  
**Status:** Public portal, service-directory and service-metadata inspection only. No datasets were downloaded, bulk queried, imported, cached or tested in a CMR application.

This audit covers all seven Priority B municipalities under the [AML municipal source inventory](aml-municipal-source-inventory.md). A visible map layer is evidence of a municipal GIS category, not proof of a reuse licence, completeness or operational validity. The research distinguishes public discovery services from internal editing environments, planning layers and operational datasets.

## 1. Assessment summary

| Municipality | Exact evidence inspected | Useful categories | Licence position | Readiness |
|---|---|---|---|---|
| Odivelas | Geocortex public map-service directory; CartaBaseCor2025 service details and layer catalogue | Roads, parking/utilities, pedestrian space, public-use equipment, environmental-management facilities, rail and hydrography | Copyright attribution shown as DGOU/DPU/SIG for the inspected base-map service; no general data-reuse licence established | Service inspected; thematic-layer rights unresolved |
| Palmela | ArcGIS REST service directories, layer catalogues and municipal 2025 smart-territory action plan | Taxi ranks, shelters, rail stations, pedestrian crossings, traffic calming, roads, emergency routes, public equipment, associations, water/sanitation and municipal Wi-Fi initiatives | No resource-level licence established for inspected services | Service inspected; rights and freshness unresolved |
| Mafra | GeoMafra, SMOT-MM and municipal open-data catalogue | Equipment, environment, mobility, cartography, culture, sport, education, heritage and territorial planning | Individual resource licences not inspected; open-data catalogue marked in development | Portal identified; datasets not assessed |
| Sintra | Public GeoSintra service directory, base cartography, biodiversity and planning layers | Roads, paths, trees, parking, rail, parks, hydrography, toponymy, habitats and recreation | Exact municipal layer licences unresolved; DGT imagery has separate terms | Service inspected; base cartography dated December 2014 |
| Barreiro | New municipal Geoportal and official geographic-information page | Education, health, social services, culture, recreation, sport, cartography, orthophotos and urban works | No exact layer licence or export terms established | Portal identified; individual layers not assessed |
| Montijo | Municipal ArcGIS REST cartography and PDM services | 1:2,000 cartography, roads, parking, green/leisure areas, rail, equipment and planning | SIG/CMM attribution; no resource-level open licence established | Service inspected; technical metadata inspected |
| Alcochete | Municipal Geocortex location-plan and territorial-planning viewers | Topographic cartography, orthophotos, cadastral information, water, waste, beaches, sports and public services | Free viewer access; reuse licence and resource export rights unresolved | Portal identified; individual layers not assessed |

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


## 4. Mafra

### 4.1 Official discovery routes

- Municipal GIS: [GeoMafra](https://www.cm-mafra.pt/pages/812).
- Public geographic portal: [GeoMafra Internet](https://geomafra-internet-cmmafra.hub.arcgis.com/).
- Municipal territorial-monitoring portal: [SMOT-MM](https://smot-cmmafra.opendata.arcgis.com/), announced by the municipality on 23 April 2025.
- Municipal open-data catalogue: [Dados Abertos Mafra](https://dadosabertos.cm-mafra.pt/).

The municipal open-data portal currently describes itself as “Em Desenvolvimento”. Its catalogue navigation lists Ação Social, Ambiente, Cartografia, Cultura, Desporto, Economia, Educação, Equipamentos, Património Municipal, Urbanismo, Toponímia, Turismo and Mobilidade. These are catalogue categories, not proof that each category contains a published dataset.

The municipality describes GeoMafra as a public map consultation platform built on its municipal GIS. The SMOT-MM announcement states that the portal provides geographic and informational data across municipal activity areas and links to GeoMafra and current PDM updates.

### 4.2 Candidate CMR coverage

| Source route | Potential CMR categories | Evidence and limitations |
|---|---|---|
| Dados Abertos catalogue | Public equipment, environment, mobility, culture, sport, education, heritage, toponymy and tourism | Portal and category structure identified. Individual dataset records, resource URLs, licences and dates were not inspected. |
| GeoMafra | Municipal cartography, public facilities, planning and territorial context | Public map viewer identified. A viewer does not establish a downloadable or reusable dataset. |
| SMOT-MM | Territorial indicators, planning and land-use context | Official portal announced. Current individual indicator resources and export rights require inspection. |

### 4.3 Rights, freshness and readiness

- The catalogue's stated ambition to provide reusable open data is not a licence for every resource.
- The portal's “Em Desenvolvimento” status means catalogue maturity and coverage must be treated as incomplete.
- No exact amenity dataset record, resource format, CRS, update date or resource-level licence was verified in this pass.
- The municipality's PDM is a planning source. Planned land use and equipment reservations must not be presented as existing public facilities.

**Assessment:** Portal identified. Mafra has several official discovery routes and a broad intended catalogue taxonomy. The next step is resource-level inspection once individual records are published or discoverable.

## 5. Sintra

### 5.1 Public GeoSintra service

- Public map-service directory: [GeoSintra, Dados Abertos](https://sig.cm-sintra.pt/MuniSIG/REST/sites/Dados_abertos__GeoSintra/map).
- Municipal SIG viewer: [Visualizador SIG](https://cm-sintra.pt/sintra/espaco-publico/plano-diretor-municipal/visualizador-sig).
- Public Geocortex site directory: [Sintra SIG sites](https://sig.cm-sintra.pt/MuniSIG/REST/sites).

The public GeoSintra service directory exposes:
- A territorial study service for rural land, land suitability, recreation, natural spaces and productive potential.
- Geological-resource study layers, including quarry classifications and geological extraction areas.
- Habitat and biodiversity layers, including flora, fauna, habitat condition and field observation points.
- DGT OrtoSat 2023 imagery through WMS.
- A base cartographic service dated December 2014, with roads and pavements, kerbs and paths, bridges, railways, isolated trees, cemeteries, monuments, natural parks, sports-related green areas, public impermeable areas, parking, hydrography, electricity infrastructure, antennas, street names and locality names.
- Municipal and parish boundary layers.

The public base-map directory declares ETRS 1989 Portugal TM06, WKID 3763. The 2014 cartographic date is a material age limitation and must not be confused with the more recent 2023 orthophoto imagery.

### 5.2 Other municipal GIS themes

The wider municipal site directory lists dedicated sites for:
- Sports.
- Public-lighting maintenance.
- Economic activities.
- Municipal green spaces and trees.
- Municipal property.
- Heritage and culture.
- Support to PSP/GNR.
- Public-space interventions.
- Traffic and transport.
- Education facilities.
- Health and social action.
- Tourism resources.
- Biodiversity and environmental irregularities.
- Municipal emergency operations.

These entries show the breadth of the municipal GIS, but many are explicitly editing or management sites. Their appearance in a site directory does not make their data public or reusable. This audit does not treat internal editing sites, police-support layers, emergency-management records, private-owner records or operational maintenance systems as open-data sources.

### 5.3 Candidate CMR coverage

| Source/layer | Potential CMR categories | Evidence and limitations |
|---|---|---|
| Public base cartography, December 2014 | Roads, paths, kerbs, bridges, rail, trees, cemeteries, monuments, parks, parking, hydrography and toponymy | Layer names and CRS inspected. Data is old; actual last-edit dates and exact licence remain unresolved. |
| OrtoSat 2023 WMS | Imagery and visual cross-check | DGT WMS endpoint identified. Imagery access is not equivalent to permission to download, cache or redistribute. |
| Public rural-land study | Land-use and recreation context | Public directory exposes planning/study layers, not a current public amenity inventory. |
| Habitat and biodiversity studies | Environmental context and nature assets | Candidate for Wiki/Maps context after source, rights, date and sensitivity checks. Not a public facility inventory. |
| Municipal green-space and tree site | Trees and parks | Site title identified in the directory, but its service is not established as public open data in this pass. |

### 5.4 Rights, freshness and readiness

- The public directory exposes ArcGIS REST service links, but exact reuse licences were not established for the inspected municipal layers.
- The base cartography explicitly identifies a December 2014 service. It is not safe to assume current road geometry or amenity status from it.
- DGT OrtoSat 2023 is a separate upstream imagery source; its own licence and service conditions govern use.
- Some site names in the wider directory indicate internal editing, police support, emergency operations or property management. Do not query or ingest those systems under this public-source audit.
- No public, current, individual tree or public-facility dataset with confirmed licence and freshness was established.

**Assessment:** Service inspected. Sintra has a broad public GIS discovery surface and substantial municipal thematic GIS capacity. The public open-data site currently provides planning, environmental and older base-cartographic evidence; a current, reusable amenity catalogue remains unverified.

## 6. Barreiro

### 6.1 Official Geoportal

- Municipal Geoportal: [barreiroonline.cm-barreiro.pt](https://barreiroonline.cm-barreiro.pt/).
- Official municipal information page: [Informação Geográfica](https://www.cm-barreiro.pt/viver/ambiente-planeamento-gestao-territorial-e-equipamentos/planeamento-mobilidade-informacao-geografica-gestao-e-regeneracao-urbana/urbanismo/informacao-geografica/).
- Official announcement of the new Geoportal: [Autarquia do Barreiro apresenta novo Geoportal Municipal](https://www.cm-barreiro.pt/autarquia-do-barreiro-apresenta-novo-geoportal-municipal/).

The municipality announced the new Geoportal in November 2026 and updated the announcement in December 2026. It describes geographic and geostatistical information covering cartography, urban planning, equipment, heritage and territorial projects.

The municipal geographic-information page, updated 8 October 2026, describes:
- Interactive map.
- Location-plan generation.
- Cartography and orthophotos.
- Completed and ongoing works.
- Urban rehabilitation areas.
- Areas of illegal urban development.
- Topographic support data.
- Statistical data.
- PDM maps.
- Dedicated equipment maps for primary, lower-secondary and upper-secondary education, health, social services for children and older people, culture, recreation and sport.

The older Geoportal interface also exposes tools for map themes, layer identification, printing, route calculation, measurement, coordinate lookup and cartography/orthophoto viewing. The layer list is dynamically loaded and was not readable in this inspection.

### 6.2 Candidate CMR coverage

| Source route | Potential CMR categories | Evidence and limitations |
|---|---|---|
| New municipal Geoportal | Cartography, urban planning, equipment, heritage and territorial projects | Official launch confirmed. Exact public layer catalogue, service endpoints, resource metadata and exports were not established. |
| PDM equipment maps | Education, health, social services, culture, recreation and sport | Specific thematic map categories identified. These are planning/map products; verify whether symbols represent existing facilities, planned facilities or both. |
| Geoportal works and rehabilitation themes | Works, urban rehabilitation and territorial change | Useful for dated context. Current status and historical retention require per-layer inspection. |
| Older Geoportal interface | Cartography, orthophotos and interactive map tools | Interface identified, but dynamic theme list could not be enumerated in this pass. |

### 6.3 Rights, freshness and readiness

- Public consultation through the Geoportal does not establish open-data reuse rights.
- The official launch announcement describes the portal's scope but does not publish an exact layer licence or bulk export policy.
- The PDM is a planning instrument. Equipment symbols must be distinguished from existing, planned, proposed or reserved sites.
- No exact amenity resource, machine-readable schema, CRS, data update date or redistribution licence was verified.

**Assessment:** Portal identified. Barreiro's new Geoportal is a strong discovery route, and the municipal page identifies useful equipment categories. Individual layers and reuse rights remain unassessed.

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

## 8. Alcochete

### 8.1 Official municipal GIS

- [Plantas de Localização (SIG)](https://www.cm-alcochete.pt/detalhe/plantas-de-localizacao-sig).
- [Instrumentos de Gestão Territorial (SIG)](https://cm-alcochete.pt/detalhe/instrumentos-gestao-territorial-sig).
- Public viewer: [Geocortex Plantas de Localização](https://munigeo.cm-alcochete.pt/MuniSIG/Html5Viewer/index.html?viewer=INTER_PLocalizacao.PlantasLocalizacao).

The municipality describes the location-plan application as providing free access to simple location plans, plans for administrative processes and extracts from the current PDM, including planning, constraints and RAN. It supports searches by street name, door number and building-process reference. The application also provides topographic cartography, orthophotos and cadastral information.

The municipal Instrumentos de Gestão Territorial application exposes the PDM, detailed plans, allotment plans and other territorial-management instruments, alongside topographic cartography, orthophotos and cadastral information.

### 8.2 Related official amenity and service discovery

The municipal site separately lists public-facing information for:
- Water supply, water quality, watercourses and sanitation.
- Waste management, municipal sanitation and public beaches.
- Mobility, including Carris Metropolitana.
- Sports facilities and programmes.
- Education and cultural facilities, including the municipal library and museum.
- Social action and health.
- Civil protection.

These pages are useful source leads. They do not establish that the information is published as geospatial data or under an open licence.

### 8.3 Rights, freshness and readiness

- Free access to a location-plan application is not a dataset reuse licence.
- The viewer describes topographic cartography, orthophotos and cadastral information, but exact layer IDs, formats, CRS, service endpoints, update dates and export terms were not established.
- Cadastral and building-process information may contain restricted or personal information. Do not treat the viewer's search functionality as permission to collect or publish such records.
- Municipal facility and service pages require separate checks for exact locations, public access, operating status and reuse rights.

**Assessment:** Portal identified. Alcochete offers a public Geocortex viewer and several official thematic service pages, but this pass did not establish a reusable amenity dataset or resource-level licence.

## 9. Cross-municipality findings

### 9.1 Strongest source leads

- **Odivelas:** pedestrian/public-space, parking/utilities, collective equipment and environmental-management layer groups.
- **Palmela:** taxi ranks, shelters, rail stations, traffic calming, road restrictions, emergency access and collective equipment.
- **Mafra:** an emerging open-data catalogue with explicit equipment, environment, mobility, cartography and service categories.
- **Sintra:** extensive public GIS discovery, biodiversity/habitat studies, public base cartography and DGT 2023 orthophoto access. Base cartography dates to December 2014.
- **Barreiro:** new Geoportal and named PDM equipment categories for education, health, social services, culture, recreation and sport.
- **Montijo:** detailed 1:2,000 cartography and PDM feature layers, including parking, roads, green areas, leisure and public equipped green spaces.
- **Alcochete:** public GIS viewer for topographic cartography, orthophotos and cadastral information, plus separate official pages for water, waste, beaches, sports and public services.

### 9.2 Shared unresolved questions

- Exact resource-level licences and attribution conditions.
- Actual data last-edit dates and update cadence.
- Feature-level public access, operating status and ownership.
- Geometry type, positional quality and attribute completeness.
- Whether query/export is permitted for reuse and any rate/volume restrictions.
- Distinction between existing assets, planned assets, reserved land and historic records.
- Cross-municipality identifiers and duplicate handling.
- Whether displayed layers are current, historical, internal-management or planning-only information.

## 10. CMR product suitability

| Dataset class | Wiki | Maps | Navigation | What If? |
|---|---|---|---|---|
| Public facilities and collective equipment | Candidate after identity, access and service verification | Candidate after rights and schema checks | Only verified public entrances and access conditions | Candidate for service-access analysis |
| Pedestrian/public space | Candidate for place context | Candidate after geometry and rights validation | Requires continuous topology, accessibility attributes and current restrictions | Candidate for pedestrian-access scenarios |
| Taxi ranks, shelters and rail stations | Candidate after operator and service checks | Candidate after rights and current status | Requires verified boarding/access points and service context | Candidate for multimodal-access analysis |
| Road restrictions and traffic calming | Only with authoritative, dated evidence | Candidate after legal/source review | Requires legal meaning, direction, vehicle class, effective dates and topology validation | Candidate for network scenarios after validation |
| Emergency access routes | Context only, with source and date | Requires reviewed operational meaning | No public routing instructions without authority and safety validation | Candidate for resilience analysis with sensitivity review |
| Water and sanitation infrastructure | Not a public drinking-water inventory | Only after sensitivity and rights review | Not a routing input by default | Candidate for infrastructure scenarios after authorisation |
| Trees and green infrastructure | Candidate when individual assets and attributes are verified | Candidate after rights and freshness review | Only verified physical constraints or accessibility effects | Candidate for environmental/service analysis |

Planning layers, historic base cartography, environmental studies and cadastral viewers require their own source-specific interpretation. A planned facility, land-use reservation, internal management record or old map feature must not be presented as an operating public amenity.

## 11. Next research actions

1. Resolve exact resource licences, data dates, schemas and export conditions for the strongest Priority B services.
2. Inspect Mafra's individual open-data records as its catalogue matures; distinguish published resources from category placeholders.
3. Inspect Sintra's public amenity and transport layers individually. Keep internal editing and operational sites excluded unless a separate public access route and permission are established.
4. Enumerate Barreiro's new Geoportal layers and identify exact public service endpoints, resource metadata and terms.
5. Inspect Montijo's feature-layer fields, last-edit metadata and whether mapped equipment/green areas are existing assets or planning reservations.
6. Identify Alcochete's underlying public map services and assess whether any thematic public-service information is published as geospatial data.
7. Update the 18-municipality category coverage matrix only with evidence-backed states. Keep uninspected amenity categories marked “not assessed”.

## 12. Approval boundary

This audit covers public portal, map-service directory, layer-catalogue and published-document inspection only. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformations, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

Before any separately approved data operation, follow the [AML laptop-first development and storage plan](../../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md). Preserve source-specific licence, attribution, provenance, update date, CRS, service limits, sensitivity and product-specific readiness.
