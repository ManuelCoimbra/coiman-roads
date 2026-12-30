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
### 2.2 Identified datasets and terms
### 2.2.1 Resource-level metadata checks
### 2.2.2 Additional transport, public-space and environmental datasets
### 2.2.3 Roadworks and operational freshness
### 2.2.4 Technical metadata and service-access audit
#### Municipal geographic infrastructure
#### Direct portal and endpoint verification attempt
#### Current catalogue record recheck (30 December 2026)
#### What the available format evidence proves
#### Dataset-by-dataset technical status
#### Navigation-specific roadworks gate
### 2.3 Suitability

**Source and dataset findings:** [Oeiras datasets and sources](aml-priority-c-oeiras-datasets-and-sources.md)

**Technical verification:** [Oeiras metadata and service verification](aml-priority-c-oeiras-technical-verification.md)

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
