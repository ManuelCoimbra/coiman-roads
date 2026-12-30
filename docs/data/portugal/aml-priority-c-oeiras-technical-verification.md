# AML Priority C: Oeiras technical metadata and service verification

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

