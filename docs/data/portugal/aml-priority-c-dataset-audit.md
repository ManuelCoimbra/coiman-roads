# AML Priority C: Municipal Source Audit

**Scope:** Oeiras, Amadora, Vila Franca de Xira, Sesimbra, Setúbal and Moita.

This audit completes the initial municipal source-discovery pass for the six remaining AML Priority C municipalities. It records public portals, published datasets, technical evidence and source limitations. Portal visibility, a published map or a municipal GIS project does not by itself establish open reuse rights.

## 1. Assessment summary

| Municipality | Main source routes | Strongest evidence | Reuse and freshness status |
|---|---|---|---|
| Oeiras | Oeiras Interativa, municipal open-data catalogue, dados.gov.pt | Numerous CC BY 4.0 datasets, some CC0 records, GeoJSON/WFS distribution, 1:2,000 cartography | Strongest open-data discovery route in this group; individual dataset dates and resource terms still require checks |
| Amadora | Municipal Geoportal, Atlas, Cartography and Equipment Maps, dados.gov.pt | Public maps for equipment, services, cultural heritage and green spaces; selected open datasets | Several records date to 2018; base cartography originates from 2009 |
| Vila Franca de Xira | SIG Mapa Interativo, ArcGIS Online, municipal reports and Wi-Fi page | 2025 municipal GIS inventory work, 32,256 georeferenced urban trees, public-space furniture and playground inventories | Strong evidence of current internal datasets; public access, export and licence not established |
| Sesimbra | geoSesimbra, municipal GIS information page, urbanism digital platform | Public base cartography, toponymy, points of interest and territorial plans; historical account of monthly GIS updates | Public viewing confirmed; historical data and update claims need current verification; no reuse licence established |
| Setúbal | Municipal Geoportal, Urbanismo Setúbal Online, green-heritage inventory | Base cartography, orthophotography, points of interest, PDM/PMOT and a georeferenced tree/green-space inventory | Geoportal described as updated; inventory evidence dates to 2019; current resource-level rights and freshness unresolved |
| Moita | City as a Platform, municipal GIS, SNIG/RNDG cartography metadata, PDM documents | Homologated 2022 topographic vector cartography, EPSG:3763, stated positional and thematic accuracy | Strong technical cartography evidence; municipal spatial directory appears primarily operational/internal; public reuse licence not established |

## 2. Oeiras

### 2.1 Oeiras Interativa and open-data infrastructure

- [Oeiras Interativa](https://oeirasinterativa.oeiras.pt/#/portal/home).
- [GeoPortal](https://oeirasinterativa.oeiras.pt/#/ig/home).
- [Municipal open-data catalogue](https://oeirasinterativa.oeiras.pt/dadosabertos/).
- [Municipal works dataset on dados.gov.pt](https://dados.gov.pt/pt/datasets/obras-municipais).

Oeiras Interativa combines a public GeoPortal, open-data downloads, metadata catalogue, dashboards, public participation, live information and other municipal modules. An ECOXXI case description reports 241 open datasets, 954 published files and 76 interoperable WFS services for 2025. It also reports 1,813 georeferenced infrastructures. These are platform-level figures, not a verified count of datasets suitable for CMR.

### 2.2 Identified datasets and terms

The national open-data catalogue exposes several Oeiras resources with explicit licences:

| Dataset | Subject | Published licence | Data date or limitation |
|---|---|---|---|
| [Quiosques](https://dados.gov.pt/pt/datasets/quiosques-1) | Kiosk locations and characteristics | CC BY 4.0 | European data catalogue lists a GeoJSON distribution dated 30 November 2022 and a WFS distribution; verify current municipal resource |
| [Equipamentos de Jogo e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio) | Fitness, play and recreation equipment | CC BY 4.0 | Catalogue record updated 29 July 2026; source-data date and frequency fields missing |
| [Espaços de Jogo e Recreio](https://dados.gov.pt/pt/datasets/espacos-jogo-recreio) | Areas for play, recreation and fitness | CC BY 4.0 | Catalogue record updated 29 July 2026; source-data date and frequency fields missing |
| [Espaços Verdes de Gestão Municipal](https://dados.gov.pt/pt/datasets/espacos-verdes-gestao-municipal/) | Municipal-managed green-space polygons | CC BY 4.0 | Record updated 28 July 2026; underlying feature dates need verification |
| [Espaços Verdes: Parques e Jardins](https://dados.gov.pt/pt/datasets/espacos-verdes-parques-e-jardins) | Parks and gardens | CC BY 4.0 | Derived partly from PDM 2015 green-space typology and 1:2,000 topographic cartography from 2016, homologated in 2018 |
| [Animais: Dispensadores de sacos](https://dados.gov.pt/pt/datasets/animais-dispensadores-de-sacos) | Dog-waste bag dispensers and condition attributes | CC BY 4.0 | Record updated 28 July 2026; source-data cadence not stated |
| [Equipamentos de Utilização Coletiva: Abastecimento e Consumo](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-abastecimento-e-consumo) | Markets, fairs, shopping centres and other relevant facilities | CC BY 4.0 | Record updated 29 July 2026; resource and temporal metadata incomplete |
| [Equipamentos de Recolha - Indiferenciado](https://dados.gov.pt/pt/datasets/indiferenciado/) | Public unsorted-waste collection equipment | CC0 | Record updated 27 November 2017; likely stale until source data is checked |
| [Hidrografia do concelho de Oeiras](https://dados.gov.pt/pt/datasets/hidrografia-do-concelho-de-oeiras) | Hydrography | CC BY 4.0 | Derived from 1:2,000 homologated cartography from 2016 |
| [Obras Municipais](https://dados.gov.pt/pt/datasets/obras-municipais) | Georeferenced municipal works and public-road constraints | CC BY 4.0 | Catalogue updated 29 July 2026; metadata lacks resource, temporal-coverage and frequency fields |
| [Áreas inundáveis do Rio Jamor](https://dados.gov.pt/pt/datasets/ehh-areas-inundaveis-rio-jamor-periodos-retorno/) | Hydraulic flood extents for 20, 50, 100 and 500-year return periods | CC BY 4.0 | Study-derived hazard information, not a live flood warning feed |
| [Lugares Estatísticos: Toponímia e N.ºs de Polícia](https://dados.gov.pt/pt/datasets/lugares-estatisticos-toponimia-e-n-s-de-policia) | Street names and building numbers | CC BY 4.0 | Based on 2016 planimetry; assess address-data precision and permitted use |
| [Cartografia Topográfica 2016](https://dados.gov.pt/pt/datasets/cartografia-topografica-2016-altimetria-e-planimetria) | Homologated 1:2,000 topographic cartography, DWG and SHP | Creative Commons Attribution Share-Alike as shown in catalogue | Cartography edition 2016; confirm exact licence version and attribution conditions before reuse |

The national catalogue's record update date is not necessarily the date when the source features were surveyed or last edited. Missing resource links, temporal coverage and update frequency must remain explicit metadata gaps.

### 2.2.1 Resource-level metadata checks

A focused check of the national catalogue confirms CC BY 4.0 for the following records, but also exposes gaps that prevent treating all of them as fully verified downloadable resources:

| Dataset | Confirmed metadata | Unresolved technical evidence |
|---|---|---|
| [Equipamentos de Utilização Coletiva: Espaços Verdes e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-espacos-verdes-e-recreio) | CC BY 4.0; catalogue record updated 29 July 2026; includes public recreation areas, parks and gardens | National record leaves resource distributions, temporal coverage and update frequency blank; inspect the municipal catalogue's current download/WFS entry before acquisition |
| [Espaços Verdes: Parques e Jardins](https://dados.gov.pt/pt/datasets/espacos-verdes-parques-e-jardins) | CC BY 4.0; record updated 19 October 2026; source description identifies PDM 2015 green-space typology, supplemented with orthophotos and 1:2,000 topographic cartography from 2016, homologated in 2018 | Resource distribution, feature-level survey date and update frequency are not supplied in the national record |
| [Espaços de Jogo e Recreio](https://dados.gov.pt/pt/datasets/espacos-jogo-recreio) | CC BY 4.0; record updated 29 July 2026; areas classified for play, recreation and fitness | Resource distributions, temporal coverage and update frequency are blank |
| [Quiosques](https://data.europa.eu/data/datasets/67a5e925a3ee7360b61cd5da) | Public access; GeoJSON distribution dated 30 November 2022 and a WFS distribution are listed | Accrual periodicity is unknown; inspect current feature currency and exact municipal licence statement before relying on the distribution |

The national catalogue's "updated" date is the metadata record date, not necessarily the feature-data date. A catalogue-level CC BY 4.0 label supports reuse subject to its attribution terms, but does not fill missing schema, CRS, temporal coverage or update-frequency fields. Preserve these as unresolved until the actual distribution and metadata record are inspected.

The Oeiras Interativa 2025 platform report describes 241 datasets, 954 published files and 76 interoperable WFS services. These are platform-wide figures, not proof that every listed dataset is spatial, downloadable or suitable for CMR.

### 2.2.2 Additional transport, public-space and environmental datasets

A broader catalogue review identifies further Oeiras datasets relevant to CMR. The national catalogue currently displays CC BY 4.0 for the records below. Several records have low metadata completeness and explicitly omit resource distributions, temporal coverage or update frequency. The file formats below are confirmed by the publisher catalogue index, which is a third-party mirror of the national catalogue. They are discovery evidence, not a substitute for checking each current municipal resource.

| Dataset | Published subject and licence | Listed resource format | Main limitation and CMR use |
|---|---|---|---|
| [Mobilidade: Estações da CP](https://dados.gov.pt/pt/datasets/mobilidade-estacoes-da-cp) | Locations of CP railway stations on the Cascais and Sintra lines; CC BY 4.0 | WFS, GeoJSON | Station locations only; does not provide live services, timetables, accessibility or operational status |
| [Mobilidade: Parquímetros](https://dados.gov.pt/pt/datasets/mobilidade-parquimetros) | Parking meters and tariffs; CC BY 4.0 | WFS, GeoJSON | Tariff validity, payment methods, restrictions and update cadence need verification before journey-cost use |
| [Mobilidade: Praça de Táxis](https://dados.gov.pt/pt/datasets/mobilidade-praca-de-taxis) | Taxi ranks, shelter/bay presence and maximum capacity; CC BY 4.0 | WFS, GeoJSON | Does not establish current taxi availability or operating hours |
| [Mobilidade: Vias Ferroviárias](https://dados.gov.pt/datasets/vias-ferroviarias) | Railway alignment geometry; publisher index lists WFS and GeoJSON | WFS, GeoJSON | Check exact licence, geometry date and whether it duplicates or differs from the national railway network source |
| [Espaço público: Docas de estacionamento de bicicletas](https://dados.gov.pt/pt/datasets/espaco-publico-docas-de-estacionamento-de-bicicletas) | Bicycle parking locations and number of spaces; CC BY 4.0 | GeoJSON | No feature date or update frequency in national metadata |
| [Espaço público: Estações de reparação de bicicletas](https://dados.gov.pt/pt/datasets/espaco-publico-estacoes-de-reparacao-de-bicicletas) | Bicycle repair-station locations; CC BY 4.0 | GeoJSON | European catalogue lists a GeoJSON distribution dated 21 May 2025; no update frequency or current operational status |
| [Rede Viária: Ciclovias](https://dados.gov.pt/pt/datasets/rede-viaria-ciclovias) | Cycling routes and spaces, including existing and planned sections; CC BY 4.0 | WFS, GeoJSON | Existing and planned infrastructure must be represented separately. Do not route cyclists over planned sections |
| [Biodiversidade: Património Arbóreo](https://dados.gov.pt/pt/datasets/biodiversidade-patrimonio-arboreo) | Municipal tree heritage; CC BY 4.0 | WFS | Catalogue record updated 25 November 2026, but survey date, feature freshness and service schema are not supplied in the national metadata |
| [Equipamentos de Utilização Coletiva: Saúde](https://dados.gov.pt/pt/datasets/equipamentos-utilizacao-coletiva-saude) | Hospitals, primary-care facilities, pharmacies and other health facilities; CC BY 4.0 | WFS, GeoJSON, PDF | A facility directory is not a live service-status, appointment or emergency-capacity feed |
| [Equipamentos de Utilização Coletiva: Proteção Civil e Segurança Pública](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-protecao-civil-e-seguranca-publica) | Public-safety and civil-protection facilities; listed by the publisher index with WFS, GeoJSON and PDF distributions. Apply the national portal's CC BY 4.0 default only after checking that the individual record has no different licence | WFS, GeoJSON, PDF | Verify facility categories, public display restrictions, operational status and whether sensitive infrastructure is excluded |
| [Equipamentos de Utilização Coletiva: Abastecimento e Consumo](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-abastecimento-e-consumo) | Markets, fairs, shopping centres and other relevant facilities; CC BY 4.0 | WFS, GeoJSON, PDF | Catalogue describes categories, not necessarily opening hours, current tenants or service availability |

The publisher index reports 181 datasets and 674 files for Câmara Municipal de Oeiras, with 83 WFS and 73 GeoJSON files in its 28 November 2026 snapshot. It reports 177 CC BY, three CC BY-SA and one CC0 dataset-level licence labels. These are counts from a third-party catalogue mirror of dados.gov.pt, not counts of CMR-ready datasets. The index lists only 100 of the 181 dataset records in its visible sample. Use it to discover candidates, then verify every selected record on the national and municipal source pages.

The national portal's terms state that data uploaded by public bodies are published under CC BY 4.0 unless a different licence is specified. The individual dataset record remains the first check, especially where a record shows CC BY-SA or another exception. Preserve the licence statement and attribution instructions from the specific record.

### 2.2.3 Roadworks and operational freshness

The [Obras Municipais dataset](https://dados.gov.pt/pt/datasets/obras-municipais) is a particularly valuable Navigation candidate. Its description says that georeferenced works and road constraints are made available immediately in the GeoPortal's public-space module and that restrictions are also reported to Waze so drivers can be alerted to traffic closures in real time. The record carries CC BY 4.0 and lists GeoJSON and WFS distributions in the publisher catalogue index.

This establishes a documented municipal operational workflow, not a guaranteed public real-time API for third-party applications. Before any Navigation integration, verify:
- The current WFS/GeoJSON endpoint and whether it is public without credentials.
- Feature attributes for affected road segments, restriction type, direction, start/end dates, status and source timestamp.
- Whether completed works are retained and how historical versus active restrictions are distinguished.
- Update latency, service availability, rate limits, pagination and outage behaviour.
- Whether the municipal licence covers the actual service payload and any embedded third-party material.
- Whether the Waze reporting workflow and municipal GeoPortal expose identical restriction states.

Until those checks pass, treat this dataset as a high-priority source candidate, not an operational routing feed. Navigation must never infer that a road is open merely because no restriction feature is returned.

### 2.2.4 Technical metadata and service-access audit

#### Municipal geographic infrastructure

The official [Oeiras Interativa platform description](https://ecoxxi.abaae.pt/boa-pratica/plataforma-oeiras-interativa/) describes three distinct public-facing components:
- GeoPortal for map consultation.
- Open Data for dataset downloads.
- Metadata for dataset descriptions.

The same 2025 platform report describes API and web-service interoperability, 241 open datasets, 954 published files, 76 interoperable WFS services and 1,813 georeferenced infrastructures. These are platform-level figures, not a resource-level guarantee that any specific dataset has a public WFS endpoint or downloadable data.

A third-party publisher index, using a 28 November 2026 catalogue snapshot, reports 181 Oeiras datasets and 674 files, including 83 WFS and 73 GeoJSON distributions. It lists only 100 dataset records in its visible sample. Its figures differ from the 2025 platform report because the sources have different dates and counting scopes. Do not combine them into one platform metric or treat the difference as a decline or increase.

The municipal metadata catalogue is linked from the official Oeiras Interativa platform. A third-party registry identifies a GeoNetwork service on the older `oeiras30mais.municipia.pt` domain, with search, CSW 2.0.2, OAI-PMH and OpenSearch endpoints. The registry labels that service active, but does not establish that it is the current production catalogue endpoint. The current Oeiras Interativa GeoNetwork API base, public service capabilities and catalogue record identifiers have not been independently confirmed in this audit. Treat the older endpoints as discovery leads only.

A 2018 technical presentation describes an earlier Oeiras geographic information architecture using GeoServer, GeoNetwork, PostgreSQL/PostGIS, WMS and WFS. It also distinguishes internet-facing services from intranet-only modules. This is historical architecture evidence, not proof of the current production stack or present public accessibility. Do not assume that a layer visible to municipal staff is publicly accessible.

#### Direct portal and endpoint verification attempt

The current Oeiras Interativa domain is `oeirasinterativa.oeiras.pt`. Publicly indexed files confirm that the portal hosts resources under dataset and resource identifiers, with downloadable files under its `/dadosabertos/dataset/{dataset-id}/resource/{resource-id}/download/{filename}` path. The indexed examples found during this audit were PDF documents, not the roadworks or cycling vector resources. This establishes a current portal file-hosting pattern, but does not establish a feature-service endpoint or a downloadable vector resource for the target datasets.

The public ECOXXI platform description confirms the current three-part structure (GeoPortal, Dados Abertos and Metadados), API/web-service interoperability and 76 WFS services reported for 2025. However, the public description does not identify the individual service URLs or feature types. The national open-data records for Obras Municipais and Rede Viária: Ciclovias currently show no populated resource distributions, temporal coverage or update frequency in their metadata-quality summaries. A third-party publisher index lists WFS and GeoJSON formats, but does not expose a verified current endpoint in the indexed record.

The current metadata catalogue UI is now confirmed at [Oeiras Interativa Metadados](https://oeirasinterativa.oeiras.pt/geonetwork/srv/por/catalog.search#/home), linked from the Oeiras open-data ecosystem. This confirms the current catalogue entry point. The catalogue's underlying API routes and the roadworks/cycling WFS GetCapabilities URLs, layer names and vector download URLs have not yet been verified. The older GeoNetwork/CSW endpoint on the Oeiras30Mais domain remains a historical discovery lead and must not be substituted for the current catalogue.

A current third-party planning guide links an Oeiras GeoNetwork record through the standard record API path `/geonetwork/srv/api/records/{record-uuid}` and its JSON formatter `/formatters/json`. The cited record UUID (`fb5f53ae-7f12-4f49-b608-30402e6d8d79`) describes RPATOR, not roadworks or cycling, so it proves only that this API path is used for at least one Oeiras metadata record. It does not identify either target record or prove that its service links are public. Direct retrieval of the current catalogue UI and this JSON URL was not available through the research browser in this audit. Record this as an API-pattern lead, not a verified target endpoint. Source: [Oeiras urban-planning guide and linked metadata record](https://advpaulosilvasilva.com/guia-urbanistico/oeiras/).

A fresh public-index search on 30 December 2026 found no indexed Oeiras GeoNetwork record for the exact titles `Obras Municipais` or `Rede Viária: Ciclovias`, and no indexed current WFS GetCapabilities URL for either layer. Direct requests to the current catalogue's `/srv/api/site`, `/srv/por/catalog.search` and `/srv/por/q` routes were not retrievable through the research browser. The official ECOXXI description independently confirms the three public modules (GeoPortal, Dados Abertos and Metadados), API/web-service interoperability and 76 WFS services reported for 2025, but does not publish per-layer endpoints. The national records still describe roadworks and cycling as CC BY 4.0 while showing missing resource distributions, temporal coverage and update frequency. Sources: [Oeiras Interativa platform description](https://ecoxxi.abaae.pt/boa-pratica/plataforma-oeiras-interativa/), [Obras Municipais](https://dados.gov.pt/pt/datasets/obras-municipais), [Rede Viária: Ciclovias](https://dados.gov.pt/pt/datasets/rede-viaria-ciclovias).

**Result of this stage:** no exact machine-readable endpoint has been verified for roadworks or cycling infrastructure. The next valid step is a manual inspection of the public Oeiras Interativa metadata and service links in a normal browser, recording the exact metadata record identifier, service URL, GetCapabilities response, layer name, CRS, output formats and access terms. This remains metadata inspection only. Do not query or download feature records, automate harvesting, cache or import data until separately authorised.

#### Current catalogue record recheck (30 December 2026)

A fresh public search of the national catalogue reconfirmed the two exact Oeiras records:

- [Obras Municipais](https://dados.gov.pt/pt/datasets/obras-municipais): catalogue record states that georeferenced works in progress, completed and upcoming are made available in the GeoPortal's public-space section, and that road restrictions are reported to Waze. The record displays CC BY 4.0 and a catalogue update date of 29 July 2026. Its metadata-quality panel remains at 56% and identifies missing resource distributions, temporal coverage and update frequency.
- [Rede Viária: Ciclovias](https://dados.gov.pt/pt/datasets/rede-viaria-ciclovias): catalogue record describes existing cycling routes and spaces as well as those in project phase. It displays CC BY 4.0 and the same catalogue update date, 29 July 2026. Its metadata-quality panel remains at 44% and identifies missing dataset description, resource distributions, temporal coverage and update frequency.

The catalogue update date is not a feature-survey date. The displayed CC BY 4.0 label is evidence of the catalogue's declared licence, but the absence of an actual resource distribution prevents checking the licence notice, attribution and any third-party components attached to the downloadable service payload.

The works description supports the existence of a public GeoPortal presentation and an operational municipal-to-Waze reporting process. It does not expose a CMR-accessible feed, prove real-time public API availability, or define the status and validity semantics needed for routing. The cycling description explicitly mixes existing and planned infrastructure. Until a feature-level status field is verified, planned sections must not be treated as open cycling routes.

#### What the available format evidence proves

The publisher catalogue index lists WFS and/or GeoJSON distributions for the selected roadworks, cycling, railway, parking, taxi, health, civil-protection, tree and public-space datasets. This confirms declared distribution formats in the catalogue mirror. It does not expose a verified current service URL, feature type name, schema, CRS, service version, pagination behaviour or query limit for each resource.

A fresh inspection of the publisher index on 30 December 2026 confirmed the exact entries: [Obras Municipais](https://datafromgov.com/countries/pt/publishers/camara-municipal-de-oeiras) is listed as `geojson, wfs` at lines 350–352, and [Rede Viária: Ciclovias](https://datafromgov.com/countries/pt/publishers/camara-municipal-de-oeiras) is listed as `geojson, wfs` at lines 422–424. The index identifies itself as a mirror of dados.gov.pt and its visible snapshot is dated 28 November 2026. This strengthens the evidence that both vector distribution types are declared in the harvested national catalogue. It still does not expose the underlying resource URLs, so it does not verify a live GeoJSON download or WFS endpoint. The national records' metadata-quality panels continue to flag resource distributions as missing. Keep the distinction between a declared format in the catalogue mirror and a directly inspected, accessible resource.

For CMR, distinguish:
- **WMS/WMTS:** map-image visualisation services. Useful for visual context, not a substitute for feature-level data.
- **WFS:** feature access and, where enabled, vector-data download. Verify supported versions, operations, output formats, paging and filters.
- **GeoJSON distribution:** a file or service distribution whose URL, date, schema and completeness must be inspected individually.
- **GeoPortal viewer:** evidence that a layer can be viewed by a user, not proof of an open download or public API.

The SNIG guidance explains the distinction between visualisation services and download services, and recommends checking the dataset metadata for access and usage conditions. Apply that distinction before classifying a municipal resource as machine-readable or reusable.

#### Dataset-by-dataset technical status

| Dataset | Declared distribution evidence | What is verified now | What remains unverified |
|---|---|---|---|
| Obras Municipais | GeoJSON and WFS listed by publisher catalogue index | National record describes georeferenced ongoing, past and upcoming works; says information is made available in the GeoPortal and restrictions are reported to Waze; CC BY 4.0 record label | Current service URL, feature type, schema, CRS, active/closed status model, validity timestamps, update latency, query limits and licence scope of the actual service payload |
| Rede Viária: Ciclovias | GeoJSON and WFS listed | National record describes existing and planned cycling routes/spaces; CC BY 4.0 record label | Geometry date, route topology, directionality, surface, access restrictions, construction status field, CRS, endpoint and update cadence |
| Mobilidade: Estações da CP | WFS and GeoJSON listed | Catalogue record describes CP station locations on the Cascais and Sintra lines; CC BY 4.0 record label | Current coordinates, station identifiers, entrances, accessibility, service links, CRS, endpoint and update cadence |
| Mobilidade: Parquímetros | WFS and GeoJSON listed | National record describes parking meters and tariffs; CC BY 4.0 record label | Tariff tables, tariff validity dates, payment methods, operating periods, zone identifiers, enforcement conditions, endpoint and update cadence |
| Mobilidade: Praça de Táxis | GeoJSON and WFS listed | Dataset title and catalogue description identify taxi ranks; CC BY 4.0 record label | Rank coordinates, capacity, shelter attributes, operating status, feature dates, endpoint and update cadence |
| Public safety and civil-protection facilities | GeoJSON and WFS listed | Catalogue mirror lists distributions; individual licence must be checked on the current record | Exact facility categories, sensitive-feature exclusions, public-display restrictions, schema, endpoint, operational status and resource-level licence |

The national portal records for roadworks, cycling infrastructure and parking meters show metadata completeness scores of 56%, 44% and 44% respectively. Their metadata pages explicitly identify missing resource links, temporal coverage and update frequency. The catalogue's 29 July 2026 record-update date must not be interpreted as the date of the underlying features.

#### Navigation-specific roadworks gate

The roadworks dataset remains the highest-value candidate, but it is not ready for live routing. Before any integration proposal can pass technical review, the resource must provide or document:
1. A stable, publicly accessible endpoint and service terms.
2. A defined feature schema and geometry type.
3. A documented CRS and coordinate-axis behaviour.
4. Stable feature identifiers and a clear road-segment or affected-area relationship.
5. Restriction type, affected direction, start time, expected end time and current status where available.
6. Source timestamp, publication timestamp and update cadence or latency evidence.
7. Distinction between planned, active, suspended, completed and cancelled works.
8. Pagination, maximum record count, filtering, rate limits and availability expectations.
9. Behaviour for expired, withdrawn, missing or contradictory records.
10. A licence and attribution statement that applies to the actual downloadable/service data, including any embedded third-party material.

The Waze reporting workflow is corroborating evidence that the municipality operationally distributes some restrictions to a third party. It does not prove that the same feed is available to CMR, that Waze receives every GeoPortal record, or that Waze's own data can be reused by CMR.

**Current classification:** resource formats are catalogue-declared; exact endpoints and machine-readable service behaviour are not yet verified. No resource is approved for ingestion or live routing on this evidence alone.

### 2.3 Suitability

- **Wiki:** strong candidate for named facilities, green spaces, parks, public works and local context after record-level validation.
- **Maps:** strong candidate for licensed point and polygon layers, subject to geometry, CRS, topology and date checks.
- **Navigation:** works and road constraints may be useful only after checking effective dates, affected road segments, direction, access restrictions and update latency. A general works dataset is not automatically a live routing feed.
- **What If?:** green-space, flood-study and infrastructure layers may support scenarios after source-method and uncertainty review.

**Assessment:** Highest-priority open-data source in this Priority C group. Catalogue-level licensing is unusually explicit, but the incomplete resource and temporal metadata means each dataset still needs its own technical and freshness review.

## 3. Amadora

### 3.1 Municipal Geoportal and Atlas

- [GeoPortal Amadora](https://geoportal.cm-amadora.pt/).
- [Atlas](https://cm-amadora.pt/pt/territorio/informacao-geografica/atlas.html).
- [Cartografia](https://cm-amadora.pt/pt/territorio/informacao-geografica/cartografia.html).
- [Cartas de Equipamentos](https://cm-amadora.pt/pt/territorio/informacao-geografica/cartas-de-equipamentos.html).

The Geoportal advertises aerial imagery covering 1995–2023, a municipal route finder, nearby schools, health centres, pharmacies and police stations, waste-collection equipment schedules, walking routes and municipal trees. The public interface is useful for source discovery, but its visible themes do not independently establish downloadable data rights.

The Atlas publishes:
- Maps of equipment and services, classified by type, status and target population.
- A cultural-heritage map covering classified or proposed-to-be-classified properties.
- A green-space map associated with the municipal urban-tree strategy.

The municipal site lists equipment maps for education, health and other territorial policy areas. These are planning instruments. Their mapped facilities and influence areas must not automatically be interpreted as a verified current operational register.

### 3.2 Cartographic baseline and published datasets

The municipal cartography page describes:
- Digital topographic cartography at 1:2,000.
- Aerial survey from May 2009.
- DGT homologation in 2012/2013.
- DWG altimetry and planimetry files, including buildings, road network, aqueduct, railway, stairs, walls, fences, toponymy and hydrography.
- A 2009 aerial image and orthophotos.

The following records are also discoverable:
- [Amadora Data](https://dados.gov.pt/en/datasets/amadora-data/), CC BY 4.0, catalogue update 2 May 2018.
- [Amadora - Equipamentos Culturais](https://dados.gov.pt/pt/datasets/amadora-equipamentos-culturais), CC BY 4.0, catalogue update 2 May 2018.
- [Arte Urbana](https://dados.gov.pt/pt/datasets/arte-urbana-1/), labelled public domain in the catalogue, update 10 February 2022.
- [Carta do Regime de Uso do Solo - Amadora](https://dados.gov.pt/pt/datasets/carta-do-regime-de-uso-do-solo-amadora), DGT-published CC BY 4.0, catalogue update 6 March 2026.

The Geoportal also advertises historic aerial comparisons from 1995 to 2023. This is a useful visual change-detection source, but imagery access and display do not establish download, caching or redistribution rights.

### 3.3 Suitability and limitations

- **Wiki:** cultural facilities, public services, urban art and heritage are useful leads. Confirm current existence, public access and source attribution.
- **Maps:** equipment and green-space maps are candidate visual layers. The underlying data formats, resource-level licences and exact dates need confirmation.
- **Navigation:** the 2009 base cartography is too old to serve as an unverified current routing network. Walking routes require current geometry, access and accessibility validation.
- **What If?:** land-use and green-space layers can support planning context, but PDM designations must remain distinct from built or operating facilities.

**Assessment:** Good thematic coverage and a public Geoportal. The old cartographic baseline and 2018 open-data records need careful freshness controls. The 2023 aerial imagery is a separate source and does not refresh the older vector dataset automatically.

## 4. Vila Franca de Xira

### 4.1 Public municipal tree inventory

- [Municipal tree inventory page](https://www.cm-vfxira.pt/viver/ambiente/planos-e-gestao-municipal/plano-municipal-de-arborizacao-urbana-de-vila-franca-de-xira/inventario-municipal-de-arborizacao).
- [Public inventory viewer](https://portalgeo.cm-vfxira.pt/portal/apps/experiencebuilder/experience/?id=17572b8b3a434b0ea5cb857be1be9f64&page=Parque-Arb%C3%B3reo).

The municipality's inventory page, updated **13 February 2026**, explicitly states that the georeferenced urban tree and palm inventory is available to the public through an online platform. It says the database includes:
- Tree or palm identification ID.
- Species.
- Location.
- Date of field survey.
- Updates as changes occur in green infrastructure through the municipality's annual tree-asset management and planning.

This changes the earlier evidence classification. The inventory is not merely an internal ArcGIS Online dataset: public viewing is confirmed. The linked viewer is an Experience Builder application. Its underlying feature service, export formats, schema, CRS, query limits and resource-level reuse licence have not yet been confirmed. Public display and a municipal statement that the inventory is public do not, by themselves, establish an explicit open licence or unrestricted redistribution permission.

### 4.2 Reconcile inventory counts and reporting years

The municipal 2024 management report states that the completed inventory contained **32,258 georeferenced urban elements**:
- 29,960 trees.
- 1,389 palms.
- 491 dry trees or palms.
- 378 empty tree pits.
- 240 stumps in tree pits.

The 2025 management report describes an updated inventory with **32,256 georeferenced elements**. It records that the inventory was updated in 2025 and that each element has an ID, with detailed species, dimensions, phytosanitary and structural condition, and surrounding-area attributes.

These figures refer to different reporting snapshots. Do not silently combine them or present either as the current live viewer count. Preserve the 2024 composition and the 2025 updated total as separate dated observations until the viewer's live data and counting rules are inspected.

The 2025 report also confirms:
- A municipality-wide survey of urban furniture and play/recreation spaces across all parishes.
- A georeferenced integrated management database, mostly integrated into the municipality's ArcGIS Online environment.
- 165 integrated play/recreation spaces, approximately 33,968 m²: 88 playgrounds, 45 outdoor multi-sport spaces and 32 outdoor gyms.
- 31 green spaces/zones with individual irrigation monitoring, totalling 206,050 m².

Public availability of the tree inventory does not establish public access to these other operational datasets. The furniture, playground and irrigation records remain separate source candidates with access and licensing unresolved.

### 4.3 Public Wi-Fi

The municipal Wi-Fi page describes free wireless access in public spaces and buildings and links to a Google Maps view of access points. Access requires user registration and authentication. This is evidence of a public service and a point-discovery route, not a confirmed downloadable open dataset. Current operational status and exact access-point coordinates require verification.

### 4.4 Suitability and limitations

- **Wiki:** tree species, location and survey date can support place and green-heritage entries, with care not to expose unnecessary operational or sensitive attributes.
- **Maps:** the public tree viewer is a confirmed public discovery and viewing source. Machine-readable access, export, CRS and reuse rights remain unverified.
- **Navigation:** tree records may support pedestrian context or shade analysis only after geometry and attributes are assessed. They are not a road network. Wi-Fi availability must not be used as a guarantee of connectivity.
- **What If?:** tree species, dimensions and condition may support urban-canopy and maintenance scenarios once permitted attributes, temporal consistency and uncertainty are established.
- **Other municipal inventories:** playgrounds, furniture and irrigation monitoring are documented in the 2025 report, but public distribution and reuse permission are not yet established.

**Assessment:** The municipal tree inventory has confirmed public access and a stated annual update process. This is a stronger position than previously recorded. Its explicit reuse licence and machine-readable service remain unresolved. The 2024 and 2025 totals must remain separate dated snapshots.

## 5. Sesimbra

### 5.1 geoSesimbra

- [Municipal geographic-information page](https://www.sesimbra.pt/viver/urbanismo/informacao-geografica).
- [geoSesimbra](http://geosesimbra.cm-sesimbra.pt).
- [Municipal urbanism platform](https://servicosonline.cm-sesimbra.pt/).

The municipality describes geoSesimbra as a public geographic portal that provides:
- Base cartography.
- Toponymy and points-of-interest search.
- Current territorial-management plans and their regulations.
- Online location-plan generation.
- Public consultation of plans under approval.

This establishes public viewing and planning-information access. It does not establish a general download or redistribution licence.

### 5.2 Historical GIS coverage and update claims

A municipal notice dated 13 November 2015 described GIS access for firefighters, parish councils and service counters. At that time, the municipal GIS included:
- Orthophotography from 2007 and 2012.
- Points of interest such as schools, equipment and pharmacies.
- Street names, building numbers and plots.
- Places and localities.
- AUGI areas.
- Fire-hydrant markers.
- INE 2011 geographic census base.
- Main road network.
- CAOP 2015 administrative boundaries.

That notice stated that the municipal GIS was updated monthly and data insertion occurred continuously. This is historical evidence only. It must not be reused as a claim about the current update cadence.

The current urbanism user manual requires submitted GIS plans in DWG or zipped SHP using PT-TM06/ETRS89, with defined geometry layers for property boundaries, building footprints and roads/sidewalks. This confirms a municipal geospatial workflow and reference system, not an open municipal dataset.

### 5.3 Suitability and limitations

- **Wiki:** named places, public points of interest and territorial-plan context are useful candidates after current verification.
- **Maps:** base cartography and POIs may be useful if the municipality exposes resource-level downloads and terms.
- **Navigation:** historical road geometry, fire-hydrant points and old orthophotos cannot be treated as current routing or emergency guidance.
- **What If?:** planning and environmental layers may support scenarios after legal status, date and uncertainty are captured.

**Assessment:** A functioning public GIS discovery route with relevant territorial information. Historical evidence is detailed, but current layer inventory, data dates, technical endpoints and reuse rights remain unverified.

## 6. Setúbal

### 6.1 Municipal Geoportal

- [Urbanismo Setúbal Online documentation](https://www.mun-setubal.pt/wp-content/uploads/2022/07/USO-LIVRO-SIGLAS-2022.pdf).
- [Municipal website](https://www.mun-setubal.pt/).
- GeoPortal address documented by the municipality: [sig.mun-setubal.pt/websigsetubal](http://sig.mun-setubal.pt/websigsetubal).

The municipal 2022 documentation states that the GeoPortal has been available since 12 March 2018 and provides:
- Base cartography described as updated.
- Orthophotography.
- Municipal points of interest.
- PDM map sheets.
- Other territorial-management plans and regulations.
- Online location plans.

The documentation explains that the municipal GIS stores and manages georeferenced graphic and alphanumeric information and supports thematic mapping. The 2022 description does not establish current service uptime, current data dates or open reuse rights.

### 6.2 Georeferenced green heritage

A 2019 project account describes a municipal inventory and georeferencing project for trees and green spaces:
- Cartography at 1:10,000 for the municipality and 1:2,000 for urban areas.
- Field completion and validation.
- Botanical classification of more than 200 tree species.
- An inventory of municipal trees and green spaces available through the municipal GeoPortal at that time.

This is strong evidence that a detailed geospatial green-heritage inventory was created. It is not proof that the current portal still exposes the full dataset, that the inventory has been maintained, or that redistribution is permitted.

### 6.3 Planning interpretation

PDM legends distinguish existing and proposed public equipment, existing and proposed green/recreation spaces, existing and proposed roads, and other infrastructure constraints. These categories must remain separate in CMR. Proposed facilities and planned roads are not existing assets.

### 6.4 Suitability and limitations

- **Wiki:** public points of interest, cultural assets and green-heritage records are candidates after source and date checks.
- **Maps:** the municipal GeoPortal and green-heritage inventory are useful candidate sources, subject to resource-level rights and technical access.
- **Navigation:** only verified current roads, access restrictions and public entrances can enter routing datasets. PDM proposals must not be routed as existing roads.
- **What If?:** green heritage, land-use and environmental context may support scenarios after source and uncertainty review.

**Assessment:** Strong municipal GIS and historic green-heritage inventory evidence. Current data freshness and reuse permissions remain unverified.

## 7. Moita

### 7.1 City as a Platform and municipal GIS

- [Municipal website](https://www.cm-moita.pt/).
- [City as a Platform overview](https://www.linkedin.com/posts/city-as-a-platform_munic%C3%ADpio-da-moita-fala-sobre-o-city-as-a-activity-7312749318896082944-8eL0).
- [SNIG/RNDG metadata record for municipal topographic cartography](https://snig.dgterritorio.gov.pt/rndg/srv/por/catalog.search#/metadata/580c12fb-b159-47d3-af45-0a2a4ddc70f0).

The municipality's City as a Platform project is described as a central directory of spatial data used by municipal teams and services, including field-oriented applications. Municipal reporting records the earlier migration of spatial data from a SQL/Geomedia database to Google Cloud and QGIS connectivity. This establishes an operational GIS infrastructure, not public access or a reuse licence.

### 7.2 Homologated 2022 topographic cartography

Municipal planning-concertation documents identify a topographic vector-cartography product:
- Municipality of Moita, 2022 edition.
- Detail level NdD1.
- Owner: Câmara Municipal da Moita.
- Producer: InfoPortugal.
- DGT homologation process 5164, dated 27 June 2023.
- Planimetric reference system: PT-TM06/ETRS89, EPSG:3763.
- Altimetric datum: Marégrafo de Cascais.
- Planimetric RMSE: 0.30 m.
- Altimetric RMSE: 0.40 m.
- Thematic object accuracy: at least 95%.

These are useful documented quality metrics. They do not prove that the underlying files are publicly downloadable or that the municipality permits redistribution.

A 2020 municipal report also records a new cartographic and orthocartographic survey, with a flight conducted in October 2020, to update the cartographic base used for territorial-management plans. The 2022 cartography edition and 2023 homologation record are the more specific evidence for the later vector product.

### 7.3 Historical municipal data themes

Municipal reporting from 2016–2018 identifies geospatial work on:
- Road axes, street names and building numbers.
- Vertical road signage, based on a June 2017 survey.
- School equipment and educational-facility data, including KML and Google Maps files.
- Public-transport route proposals.
- Social-equipment and population/geographic information.
- QGIS and PostgreSQL-based spatial-data management.

These are historical source leads, not proof of current data or public reuse rights.

### 7.4 Suitability and limitations

- **Wiki:** municipal facilities and place-name records are useful candidates if current and public.
- **Maps:** the homologated topographic cartography is a strong technical candidate, subject to obtaining the source data and licence.
- **Navigation:** road axes and signs require current feature-level verification, access restrictions and topology checks. The 2017 sign survey is historical.
- **What If?:** land-use, equipment and environmental layers may support scenarios after access and source-governance review.

**Assessment:** Strongest documented cartographic accuracy evidence in this group. City as a Platform appears to be an operational municipal spatial-data environment; public data access and reuse terms have not been established.

## 8. Cross-municipality findings

### 8.1 Strongest leads by CMR category

| CMR category | Best Priority C leads | Main limitation |
|---|---|---|
| Public amenities and equipment | Oeiras, Amadora, Vila Franca de Xira | Different levels of public access and licence certainty |
| Parks and green spaces | Oeiras, Amadora, Vila Franca de Xira, Setúbal | Inventory date, feature status and maintenance responsibility |
| Trees and urban nature | Vila Franca de Xira, Setúbal, Amadora | Current public access and redistribution rights |
| Roads and cartography | Oeiras, Amadora, Moita, Setúbal | Cartographic age and product-specific licensing |
| Public transport and mobility | Oeiras, Moita, Vila Franca de Xira | Historical route data and lack of confirmed current machine-readable feeds |
| Public Wi-Fi | Vila Franca de Xira | Access-point map is not a verified open dataset or service-availability guarantee |
| Flood and environmental context | Oeiras, Sesimbra, Setúbal | Study date, model assumptions and hazard-data interpretation |
| Toponymy and addresses | Oeiras, Sesimbra, Moita | Address precision, personal-data boundaries and source freshness |

### 8.2 Shared unresolved questions

- Exact resource-level licence, version and attribution wording.
- Actual feature last-edit date, survey date and update cadence.
- Public versus internal ArcGIS Online or municipal GIS sharing status.
- Download formats, API/WFS/REST endpoints and technical limits.
- Geometry type, CRS, positional quality and attribute completeness.
- Whether facilities are public, private, planned, closed or temporarily unavailable.
- Historic imagery and cartography rights, including caching and redistribution.
- Whether any address or building-number fields create privacy or security concerns.
- Cross-municipality identifiers and duplicate resolution.

### 8.3 Research status rules

Use the following status labels consistently:

- **Dataset verified:** an individual resource and its metadata have been inspected.
- **Service inspected:** a public service or layer catalogue has been inspected, but dataset-level rights or completeness remain unresolved.
- **Portal identified:** a public discovery portal exists, but individual resources have not been assessed.
- **Historical evidence:** a dated report or archived source describes a dataset or system; current availability is unconfirmed.
- **Not assessed:** no reliable evidence has been gathered for the specific category.

A catalogue record's recent update date must never be treated as proof that its underlying features are recent. A public map viewer must never be treated as a reuse licence. A municipal internal GIS must never be treated as public data solely because the platform is technically accessible.

## 9. Next research actions

1. Inspect Oeiras resource distributions individually, beginning with parks, green spaces, playgrounds, dog-waste dispensers, kiosks, waste equipment, roadworks and hydrography. Capture actual source dates, formats, CRS, resource URLs and attribution.
2. Check Amadora Atlas downloads and GeoPortal themes for source dates, licences and whether the maps can be obtained as machine-readable spatial data. Prioritise equipment/services, green spaces, trees, walking routes and waste collection.
3. Identify which Vila Franca de Xira ArcGIS Online layers are publicly shared. Request no access or contact at this stage. Record the 2025 inventories as existing internal data until public access and reuse rights are demonstrated.
4. Inspect the current geoSesimbra service catalogue and identify whether POIs, toponymy, roads, orthophotography and current plans have individual downloadable resources.
5. Inspect Setúbal's current GeoPortal layers and determine whether the green-heritage inventory remains available, when it was last updated and what licence governs it.
6. Resolve the public access and licensing status of Moita's 2022 homologated cartography and City as a Platform datasets. Preserve the documented accuracy metrics without implying that CMR can reuse the files.
7. Update the AML category coverage matrix only when individual source evidence supports a change from portal identified or service inspected to dataset verified.

## 10. Approval boundary

This audit covers public portals, published catalogue records, public service descriptions, municipal reports and technical metadata only. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformations, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

Before any separately approved data operation, follow the [AML laptop-first development and storage plan](../../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md). Preserve source-specific licence, attribution, provenance, update date, CRS, service limits, sensitivity and product-specific readiness.
