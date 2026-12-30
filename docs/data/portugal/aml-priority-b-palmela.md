# AML Priority B Municipal Source Audit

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


