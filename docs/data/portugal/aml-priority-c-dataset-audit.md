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
### 3.2 Cartographic baseline and published datasets
### 3.3 Suitability and limitations

**Full municipal findings:** [aml-priority-c-amadora.md](aml-priority-c-amadora.md)

## 4. Vila Franca de Xira

### 4.1 Public municipal tree inventory
### 4.2 Reconcile inventory counts and reporting years
### 4.3 Public Wi-Fi
### 4.4 Suitability and limitations

**Full municipal findings:** [aml-priority-c-vila-franca-de-xira.md](aml-priority-c-vila-franca-de-xira.md)

## 5. Sesimbra

### 5.1 geoSesimbra
### 5.2 Historical GIS coverage and update claims
### 5.3 Suitability and limitations

**Full municipal findings:** [aml-priority-c-sesimbra.md](aml-priority-c-sesimbra.md)

## 6. Setúbal

### 6.1 Municipal Geoportal
### 6.2 Georeferenced green heritage
### 6.3 Planning interpretation
### 6.4 Suitability and limitations

**Full municipal findings:** [aml-priority-c-setubal.md](aml-priority-c-setubal.md)

## 7. Moita

### 7.1 City as a Platform and municipal GIS
### 7.2 Homologated 2022 topographic cartography
### 7.3 Historical municipal data themes
### 7.4 Suitability and limitations

**Full municipal findings:** [aml-priority-c-moita.md](aml-priority-c-moita.md)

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
