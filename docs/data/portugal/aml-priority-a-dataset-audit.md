# AML Priority A: Municipal Dataset-Level Audit

**Checked:** 30 December 2026  
**Scope:** Lisbon, Cascais, Almada, Loures and Seixal.  
**Status:** Public metadata and service inspection only. No datasets were downloaded, imported, cached or tested in a CMR application.

This document records exact dataset and service evidence for the first five AML municipalities. It supersedes the Priority A research sequence in [the AML municipal source inventory](aml-municipal-source-inventory.md) for these five municipalities. It does not establish complete amenity coverage or approve acquisition.

## 1. Assessment summary

| Municipality | Exact resources inspected | Strongest evidence | Licence position | Current CMR readiness |
|---|---|---|---|---|
| Lisboa | Public toilets; water features | Two named GeoJSON datasets, resource pages, publisher and CC0 declaration | CC0 declared per dataset | Rights metadata checked; technical validation pending |
| Cascais | Drinking fountains; sports equipment; health facilities; defibrillators | Four named datasets, downloadable formats, WGS84 and individual CC Attribution declarations | Linked Open Definition entries identify CC BY 4.0 for data; dataset-specific attribution wording remains to confirm | Resource metadata checked; technical validation pending |
| Almada | Public parking; cemeteries; tourism-activity locations; broader open-data categories | Exact municipal records and WFS/WMS service endpoints; public metadata catalogue | No exact licence established for the inspected resources | Discovery/metadata checked; rights unresolved |
| Loures | Public equipment service, including health, civil protection, green space, sport and other facility layers | ArcGIS REST service, layer IDs, schema fields, EPSG:3763, JSON/GeoJSON/PBF query formats | No licence or reuse terms found in inspected service metadata | Service inspected; rights unresolved |
| Seixal | Municipal services, recreation, waste, trees and municipal Wi-Fi layers | ArcGIS REST service, exact layer IDs, query formats, fields and a 2024 tree-layer update description | No licence or reuse terms found in inspected service metadata | Service inspected; rights and freshness unresolved |

**Important:** a service supporting JSON or GeoJSON queries is evidence of technical query capability. It is not permission for bulk extraction, caching, redistribution or commercial use.

## 2. Lisboa

### 2.1 Instalações Sanitárias

- Publisher/author: Município de Lisboa.
- Canonical record: [Instalações Sanitárias](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias).
- Resource: GeoJSON, with preview and download links.
- Declared licence: Creative Commons CC0.
- Portal metadata update: 18 November 2026.
- Declared metadata update cadence: bimonthly.
- Creation date: 6 June 2016.
- Source: municipal GeoDados ArcGIS dataset.
- CRS metadata: the record labels the reference system “WGS84 (WKID: 3857)”. WKID 3857 identifies WGS 84 / Pseudo-Mercator, a projected CRS in metres. It is distinct from geographic WGS84 / EPSG:4326. Record the actual service-layer CRS and any GeoJSON export CRS separately before technical use.
- Actual last update of the underlying data: the catalogue points to GeoDados but does not state a date in the inspected metadata.

**Assessment:** strong candidate for public-toilet discovery. CC0 is explicitly declared on this dataset page. The portal metadata update date and bimonthly cadence must not be interpreted as proof that the underlying facilities were checked or updated on that date.

**Unverified attributes:** opening hours, seasonal status, fees, accessible facilities, baby-changing facilities, maintenance/closure status, public access restrictions and positional accuracy.

### 2.2 Elementos de Água

- Publisher/author: Município de Lisboa.
- Canonical record: [Elementos de Água](https://dados.cm-lisboa.pt/dataset/elementos-de-agua).
- Description: spatial locations of water points by type.
- Resource: GeoJSON, with preview and download links.
- Declared licence: Creative Commons CC0.
- Portal metadata update: 18 November 2026.
- Declared metadata update cadence: bimonthly.
- Creation date: 14 September 2016.
- Source: municipal GeoDados ArcGIS dataset.
- Underlying data last-update date: not stated in the inspected catalogue record.

**Assessment:** strong candidate for water-feature discovery. The dataset description says “water points by type”; it does not establish that every point is a functioning drinking-water fountain.

**Unverified attributes:** potable-water status, fountain versus ornamental feature, public access, seasonal operation, flow, maintenance state, closure status, last field verification and positional accuracy.

### 2.3 Lisboa decision

Keep both datasets separate. Do not combine them into one generic “water” category. The toilets record's WKID 3857 label is imprecise but not inherently contradictory. Its GeoJSON resource metadata reports data last updated unknown, metadata last updated 6 June 2016, datastore inactive and source-file completeness unconfirmed; exact source-layer metadata and export behaviour remain to be verified. Both datasets require field/schema inspection and current operational validation before public-facing availability claims.

## 3. Cascais

The municipal portal identifies Câmara Municipal de Cascais as publisher and GeoCascais as the source. The inspected records declare Creative Commons Attribution and WGS84 (EPSG:4326). Their linked Open Definition entries identify CC BY 4.0 for data. They expose GeoPackage, KML, Shapefile, DXF, CSV, JSON and GeoJSON resources, with the exact formats varying by dataset.

### 3.1 Bebedouro

- Canonical record: [Bebedouro](https://dadosabertos.cascais.pt/pt_PT/dataset/geocascais-bebedouro).
- Description: geographic data for municipal drinking fountains.
- Declared licence: Creative Commons Attribution.
- CRS: WGS84 (EPSG:4326).
- Listed resources: GeoPackage, KML, Shapefile, DXF, CSV, JSON and GeoJSON.
- Source: GeoCascais.
- Dataset version: not populated. GeoJSON resource last updated 30 December 2026; this is not a feature survey date.

**Assessment:** strongest first candidate for a reusable municipal drinking-fountain layer in this audit. The linked licence identifies CC BY 4.0 for data. Dataset-specific attribution wording and feature survey dates remain unverified.

**Unverified attributes:** potable-water confirmation, operational state, maintenance date, seasonal availability, accessibility and positional accuracy.

### 3.2 Equipamentos Desportivos

- Canonical record: [Equipamentos Desportivos](https://dadosabertos.cascais.pt/pt_PT/dataset/geocascais-equipamentodesportivo).
- Declared licence: Creative Commons Attribution.
- CRS: WGS84 (EPSG:4326).
- Listed resources: GeoPackage, KML, Shapefile, DXF, CSV, JSON and GeoJSON.
- Source: GeoCascais.
- Dataset version: not populated. GeoJSON resource last updated 23 December 2026; this is not a feature survey date.

**Assessment:** useful for sports-facility discovery. Do not infer free public access, opening hours, equipment condition or availability from the mapped facility alone.

### 3.3 Equipamentos Saúde

- Canonical record: [Equipamentos Saúde](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentosaude).
- Declared licence: Creative Commons Attribution.
- CRS: WGS84 (EPSG:4326).
- Inspected resources include GeoPackage, Shapefile and DXF; the portal's group listing also identifies CSV, JSON, KML and GeoJSON formats.
- Source: GeoCascais.
- Dataset version: not populated. GeoJSON resource last updated 30 December 2026; this is not a feature survey date.

**Assessment:** useful facility-location discovery. It does not prove that a facility is currently operating, that it provides a particular service, or that its mapped point is the public entrance.

### 3.4 Desfibrilhador

- Canonical record: [Desfibrilhador](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-desfibrilhador).
- Declared licence: Creative Commons Attribution.
- CRS: WGS84 (EPSG:4326).
- Listed resources: GeoPackage, Shapefile, DXF, KML, GeoJSON, JSON and CSV.
- Source: GeoCascais.
- Dataset version: not populated. GeoJSON resource last updated 30 December 2026; this is not a feature survey date.

**Assessment:** useful for discovery of mapped defibrillator locations. This is safety-relevant information. CMR must not imply that a device is present, accessible, maintained, functional or available at a particular time without current validation by a responsible source. It must not be presented as a substitute for emergency-service guidance.

### 3.5 Cascais decision

These four records provide the clearest resource-level licence evidence in the five-municipality sample. Record each dataset licence independently. Do not infer that every Cascais portal resource uses the same licence. Before any acquisition, confirm dataset-specific attribution, feature dates, schema, positional quality and permitted caching/redistribution.

## 4. Almada

### 4.1 Open-data catalogue and metadata infrastructure

- Official entry point: [Dados Abertos](https://www.cm-almada.pt/territorio/dados-abertos).
- The municipality exposes a dataset list and a GeoNetwork metadata catalogue.
- Listed themes include environment and energy, culture and classified heritage, sport, buildings and social development, equipment and services, green spaces and trees, urban hygiene, base information/cartography, infrastructure/connectivity, interventions, municipal heritage, planning, land use, traffic/mobility, tourism/leisure and vulnerabilities/risks.
- The metadata catalogue is JavaScript-driven. The inspected text view did not expose individual metadata records in a form sufficient to verify resource-level licences.

### 4.2 Public parking

- Official record: [Informação Territorial](https://www.cm-almada.pt/informacao-territorial), entry “Parques de estacionamento públicos”.
- Publisher/source: CMA.
- Record date: 2021.
- Web services listed:
  - WFS: http://dadosabertos.cm-almada.pt/WFSDADOSABERTOSEQUIPAMENTOS/service.svc/get
  - WMS: http://dadosabertos.cm-almada.pt/WMSDADOSABERTOSEQUIPAMENTOS/service.svc/get
- The page also links to the municipal geoportal and public-equipment platform.

**Assessment:** exact municipal dataset and service family identified, but the inspected page does not provide a resource-level licence, detailed schema, actual last-edit date or confirmation of current completeness. The 2021 record date is not evidence that the underlying layer was last updated in 2021 or remains current.

### 4.3 Cemeteries

- Official record: [Informação Territorial](https://www.cm-almada.pt/informacao-territorial), entry “Cemitérios”.
- Publisher/source: CMA.
- Record date: 2021.
- WFS and WMS endpoints use the same public-equipment service family listed above.

**Assessment:** exact category and service route identified. Licence, update date, schema, coverage and public-access semantics remain unresolved.

### 4.4 Other candidate categories

The municipal catalogue identifies hygiene, green spaces/arboriculture, equipment/services, infrastructure/connectivity and mobility themes. These are discovery categories, not verified individual amenity datasets in this audit. The information-territory page also lists tourism-activity locations sourced from Turismo de Portugal, dated 2021, with separate WFS/WMS service routes. Its upstream source and local publication rights need to be recorded before reuse.

### 4.5 Almada decision

Almada has a useful municipal catalogue and service infrastructure, but this pass did not establish exact reuse rights for the candidate resources. Keep them at metadata/discovery status. The next research step is to retrieve individual GeoNetwork records or resource-level metadata for hygiene, green spaces, public equipment, parking and mobility, then confirm the licence and service terms. Do not treat the catalogue's general description of open data or open formats as a licence grant.

## 5. Loures

### 5.1 Public equipment ArcGIS REST service

- Service: [Publica/Equipamentos_WMS MapServer](https://geoweb1.cm-loures.pt/arcgis/rest/services/Publica/Equipamentos_WMS/MapServer).
- Layer directory: [All Layers and Tables](https://geoweb1.cm-loures.pt/arcgis/rest/services/Publica/Equipamentos_WMS/MapServer/layers).
- Service map name: Equipamentos_WFS.
- Spatial reference: EPSG:3763.
- Supported query formats: JSON, GeoJSON and PBF.
- Maximum record count: 2,000 per response.
- Service extent is municipality-scale.
- The inspected service metadata did not state a licence or reuse terms.

### 5.2 Identified layers

| Layer ID | Layer | Potential CMR category |
|---:|---|---|
| 1413 | Instalações | Public facilities |
| 1414 | Saúde | Health |
| 1415 | ProteçãoCivil_SegurançaPública | Civil protection and public safety |
| 1425 | ServiçosAdministrativos | Administrative services |
| 1426 | AçãoSocial | Social support |
| 1427 | AbastecimentoConsumo | Supply and consumption |
| 1428 | Culto | Places of worship |
| 1429 | Cemiterial | Cemeteries |
| 1430 | EspaçosVerdesRecreio | Green spaces and recreation |
| 1431 | CulturaLazerTurismo | Culture, leisure and tourism |
| 1432 | Desporto | Sport |
| 1433 | EducaçãoFormação | Education and training |

The inspected layer metadata exposes fields including Nome_Instalacao, Nome_Valencia, Estatuto_Juridico, Morada, Codigo_Postal, Freguesia, GeoID, EMail, Pagina_Web, Telefone, Data_Atualizacao and Fonte. These fields support facility identity and provenance review, but their presence does not establish that every record populates them.

### 5.3 Quality and access limitations

- The service supports query operations, but the 2,000-record response limit means a full extraction strategy cannot be assumed from a single query.
- Layer-level update dates and populated values of Data_Atualizacao were not inspected.
- The service's copyright field was blank in the inspected service metadata.
- No explicit licence, attribution statement, caching permission or redistribution permission was found.
- EPSG:3763 must be preserved and handled correctly during any separately approved technical test.
- A facility polygon is not necessarily a public entrance or navigable access point.

### 5.4 Loures decision

This is a strong technical discovery source with rich category coverage and useful schema fields. It is not yet a reusable source. Keep it at service-inspected status until the municipality's exact reuse terms and layer-level freshness are established.

## 6. Seixal

### 6.1 Municipal management service

- Service: [SERV_GEST_MUNI_INTER MapServer](https://sig.cm-seixal.pt/arcgis/rest/services/SERV_GEST_MUNI_INTER/MapServer).
- Layer directory: [All Layers and Tables](https://sig.cm-seixal.pt/arcgis/rest/services/SERV_GEST_MUNI_INTER/MapServer/layers).
- The official municipality describes Infomapa as a public geographic-information portal for equipment, schools, services, parks, play areas, works and events: [Infomapa announcement](https://www.cm-seixal.pt/noticia/infomapa-seixal).
- Spatial reference: EPSG:3763.
- Supported query formats: JSON, GeoJSON and PBF.
- Maximum record count: 2,000.
- The inspected service metadata did not state a licence or reuse terms.

### 6.2 Identified layers

| Layer ID | Layer | Potential CMR category |
|---:|---|---|
| 628, 761, 803, 804 | Central/local administration, public security, fire services | Public services and emergency facilities |
| 805, 806 | Public health equipment, pharmacies | Health |
| 759, 827 | Public and private education | Education |
| 758–819 | Libraries, cinema, museums, community and social services | Culture and social support |
| 786, 787, 839 | Play areas, urban parks/gardens, urban allotments | Recreation and green spaces |
| 835 | Beaches | Public recreation |
| 822–826 | Markets, cemeteries, fuel stations, hotels, CTT | Public-facing facilities and services |
| 658 | Rede WI-FI | Municipal Wi-Fi candidate locations |
| 967, 1 | Trees and tree pits | Arboriculture |
| 682–689, 751, 772 | Waste containers, recycling points, oil containers, litter bins, clothing containers, ecoparks/ecocentres and municipal hygiene centre | Waste and recycling |

### 6.3 Specific observations

**Municipal Wi-Fi:** layer 658, Rede WI-FI, is a point feature layer. Its fields include Local_cand, Local_exec, Morada, AP, Qt, Observacoe, X_WGS84 and Y_WGS84. This is direct evidence of a municipal Wi-Fi location layer. It does not establish that every candidate or executed location is currently broadcasting, publicly accessible or operational. The distinction between candidate and executed location must be preserved.

**Trees:** layer 967, Árvore, is a point feature layer whose description states “Ultima atualização: 2024”. This is a source-provided update statement, not an independently verified field survey date. The associated Caldeira layer is also described as updated in 2024.

**Waste:** the service identifies separate layers for conventional, semi-underground and underground containers, ecopoints, oil containers, litter bins, used-clothing containers, ecoparks and ecocentres. These are distinct facility types and must not be collapsed into a single generic recycling-point category.

**Recreation:** play areas, urban parks/gardens, allotments, natural heritage and beaches are distinct layers. Public access, opening restrictions, seasonal access and maintenance status remain unverified.

### 6.4 Quality and access limitations

- The service supports JSON, GeoJSON and PBF queries, with a 2,000-record response limit.
- EPSG:3763 is the declared spatial reference.
- The Wi-Fi layer includes candidate/executed fields, but the field semantics and record values require verification.
- The tree layer describes itself as updated in 2024. Equivalent freshness evidence was not established for the other layers.
- The service-level copyright field is blank in the inspected metadata.
- No resource-level licence or reuse terms were established.
- The service exposes municipal operational information, including municipal network infrastructure. CMR must assess sensitivity and public-disclosure suitability per layer. Do not ingest or publish internal network topology merely because it appears in a public-facing service.

### 6.5 Seixal decision

Seixal provides one of the richest municipal service inventories in this sample, including a direct municipal Wi-Fi layer and detailed waste categories. Keep it at service-inspected status. Rights, freshness and operational semantics remain unresolved. Treat the Wi-Fi and municipal network layers as sensitivity-reviewed candidates, not automatically publishable content.

## 7. Cross-municipality findings

### 7.1 Strongest reusable candidates

1. **Lisboa public toilets:** CC0 declared, GeoJSON available. Resolve the CRS contradiction and actual source-data freshness.
2. **Lisboa water features:** CC0 declared, GeoJSON available. Establish which features are potable drinking-water points.
3. **Cascais drinking fountains:** CC Attribution declared, multiple formats including GeoJSON and GeoPackage, WGS84.
4. **Cascais sports facilities:** CC Attribution declared, multiple formats and WGS84.
5. **Cascais health facilities and defibrillators:** CC Attribution declared, multiple formats and WGS84. Apply stronger operational validation to safety-related records.

These are metadata-qualified candidates, not yet validated CMR datasets.

### 7.2 High-value sources with unresolved rights

- **Almada:** exact municipal WFS/WMS service families and dated public-equipment records, but no verified resource-level licence.
- **Loures:** rich equipment service, queryable layer schema and update-date field, but no verified licence or current data dates.
- **Seixal:** detailed public-service, amenity, waste, tree and Wi-Fi layers, but no verified licence or consistent freshness evidence.

### 7.3 Coverage limitations

This audit did not establish:
- complete coverage of public toilets or drinking fountains across all five municipalities;
- a consistent public-access or opening-hours schema;
- current operational status for any mapped facility;
- a common identifier for cross-municipality duplicate matching;
- a verified denominator for municipal amenity completeness;
- an open licence for the inspected Almada, Loures or Seixal services;
- permission for bulk extraction, caching, redistribution or derivative publication for any service where terms were not explicit.

Do not turn the absence of a discovered dataset into an assertion that the facility type is absent from the municipality.

## 8. CMR product suitability

| Dataset class | Wiki | Maps | Navigation | What If? |
|---|---|---|---|---|
| Public toilets | Candidate after identity, access and operational verification | Candidate after rights and quality checks | Only with reliable access, hours, accessibility and current status | Candidate for scenario modelling after coverage assessment |
| Drinking fountains/water points | Candidate with potable-water distinction | Candidate with source and status labels | Only verified potable, accessible and operational points | Candidate for service-coverage analysis |
| Sports/recreation facilities | Candidate after public-access and facility-type checks | Candidate after rights and schema checks | Usually destination/context data, not route restrictions | Candidate for accessibility and service-distribution scenarios |
| Health facilities | Candidate after authoritative identity and service checks | Candidate after rights and public-entry validation | Public entrance and access only; no emergency-service inference | Candidate for geographic access analysis |
| Defibrillators | Only with current verification and careful safety wording | Only with explicit freshness and source labels | Never imply device availability or emergency response reliability without live authoritative validation | Candidate only for non-operational spatial analysis |
| Municipal Wi-Fi | Candidate only after public access and operational status checks | Candidate after rights and sensitivity review | Not a routing input | Candidate for digital-connectivity coverage analysis |
| Trees, waste and public-realm assets | Candidate after category and operational semantics are established | Candidate after rights and freshness checks | Only where relevant to verified route accessibility or restrictions | Candidate for municipal service and infrastructure scenarios |

A dataset may be suitable for one CMR product and unsuitable for another. Acceptance must be recorded per product and use case.

## 9. Next research actions

1. **Lisboa:** record the source ArcGIS layer CRS and GeoJSON export CRS separately; identify underlying data edit dates and fields. Determine which water-point types are potable.
2. **Cascais:** inspect each resource's licence target, attribution requirements, resource timestamps and schema. Confirm whether licence version and reuse conditions are stated in linked metadata or municipal terms.
3. **Almada:** retrieve exact GeoNetwork records for hygiene, green spaces/arboriculture, public equipment, parking and mobility. Record dataset identifiers, resource URLs, CRS, update dates and exact licences.
4. **Loures:** inspect the health, civil-protection, green-space, sport and administrative layers individually. Determine populated Data_Atualizacao values from metadata only where accessible without bulk extraction; confirm licence and query restrictions with published terms.
5. **Seixal:** inspect layer metadata for Wi-Fi, waste, recreation, public facilities and trees. Establish field definitions, last-edit dates and exact reuse terms. Review municipal network layers for sensitivity before any proposed publication.
6. Build a five-municipality category matrix with evidence states and explicit “not assessed” cells.
7. Only after a source's rights and intended use are established should a separate task request approval for a bounded technical test or acquisition.

## 10. Approval boundary

This audit authorises documentation and inspection of public metadata and service descriptions within their published access conditions. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformation, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

Before any separately approved data operation, follow the [AML laptop-first development and storage plan](../../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md). Preserve source-specific licence, attribution, provenance, update date, CRS, technical limits and product-specific readiness.
