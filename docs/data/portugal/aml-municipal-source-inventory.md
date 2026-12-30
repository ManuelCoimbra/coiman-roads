# AML Municipal Source Inventory and Assessment Method

**Status:** Municipal source-discovery register. Checked on 30 December 2026. This is not a verified national dataset catalogue, proof of completeness, or approval to acquire or reuse data.

## 1. Purpose and scope

This file is the canonical municipal source-discovery register for the Área Metropolitana de Lisboa (AML). It supports the existing AML-first regional target of all 18 municipalities. The cross-municipality category comparison is maintained in the [AML Municipal Category Coverage Matrix](aml-municipal-category-coverage-matrix.md). It does not replace the national source register or the domain inventories.

The register distinguishes four evidence states:

- **Dataset verified:** an exact dataset record and at least one resource were inspected.
- **Service inspected:** a public map or GIS service and its visible layers or query capabilities were inspected, but dataset-level reuse rights remain unresolved.
- **Portal identified:** an official municipal discovery portal was identified; its datasets have not yet been assessed individually.
- **Discovery pending:** no sufficiently verified municipal source endpoint was established in this research pass.

A portal, map viewer, WMS, WFS or ArcGIS endpoint does not itself grant permission to download, cache, transform, publish or redistribute its data. Record licence and terms at the exact dataset/resource level.

## 2. Regional discovery source

### AML Região Inteligente

The AML project is being developed with 14 municipalities: Alcochete, Amadora, Loures, Mafra, Moita, Montijo, Odivelas, Oeiras, Palmela, Seixal, Sesimbra, Setúbal, Sintra and Vila Franca de Xira. Its announced themes include public housing, incident management, culture, flood prevention, sea-level rise, parking, water, sanitation and waste services. Its current guarantee and evolutionary-maintenance period is stated to run for 27 months, through the end of 2028.

Source: [AML Região Inteligente](https://www.aml.pt/iniciativas/area-metropolitana-de-lisboa-regiao-inteligente/).

**CMR assessment:** treat this as a regional discovery and potential future interoperability source. Do not assume that the platform exposes public bulk datasets, an API, an open licence, stable identifiers or redistribution rights. Verify each public resource and its responsible data owner. The four AML municipalities outside this partnership are Almada, Barreiro, Cascais and Lisboa.

## 3. Municipal discovery register



**Full section:** [aml-municipal-discovery-register.md](aml-municipal-discovery-register.md)

## 4. Detailed audit status

The first five Priority A municipalities have a dedicated dataset-level audit in [AML Priority A: Municipal Dataset-Level Audit](aml-priority-a-dataset-audit.md). That document owns the detailed records and supersedes the earlier research order for these municipalities.

Current findings:
- **Lisboa:** public toilets and water features have individual CC0 dataset records and GeoJSON resources. The toilets record contains a CRS metadata inconsistency, and the underlying data freshness is not established.
- **Cascais:** drinking fountains, sports equipment, health facilities and defibrillators have individual Creative Commons Attribution records, WGS84 metadata and multiple resource formats. Resource update dates and exact licence versions need confirmation.
- **Almada:** public parking and cemetery records identify WFS/WMS service routes and 2021 record dates. Resource-level reuse licences remain unresolved.
- **Loures:** the public equipment ArcGIS service exposes 12 facility layers, query formats and EPSG:3763. No licence was found in the inspected service metadata.
- **Seixal:** the municipal ArcGIS service exposes public facilities, parks, waste, trees and a municipal Wi-Fi layer. Its waste group includes containers, ecopoints, used-oil and clothing containers, ecoparks, ecocentres and litter bins. Service-level reuse rights and several feature dates remain unresolved.

Do not treat technical access as permission to acquire or reuse data. Do not treat portal metadata dates as proof of source-data freshness. Read the dedicated municipal audits before selecting datasets for resource-level validation.

The remaining AML municipalities retain the discovery order below:
- **Priority B:** Odivelas, Palmela, Mafra, Sintra, Barreiro, Montijo and Alcochete. Their detailed audit is in [AML Priority B: Municipal Source Audit](aml-priority-b-dataset-audit.md).
- **Priority C:** Oeiras, Amadora, Vila Franca de Xira, Sesimbra, Setúbal and Moita. Their detailed audit is in [AML Priority C: Municipal Source Audit](aml-priority-c-dataset-audit.md).

The Priority C audit identifies Oeiras as the strongest open-data discovery route in this group. Its catalogue includes CC BY 4.0 datasets for green spaces, recreation, CP station locations, parking meters, taxi ranks, bicycle parking and repair stations, cycling infrastructure, tree heritage and health facilities. The publisher catalogue index declares WFS and GeoJSON distributions for many of these records, but exact current endpoints, feature schemas, CRS, dates and service behaviour remain unverified. Oeiras Interativa's 2025 report describes 241 datasets, 954 files and 76 interoperable WFS services; a separate 2026 catalogue snapshot reports 181 datasets, 674 files, 83 WFS and 73 GeoJSON distributions. These figures have different dates and scopes and must not be conflated. The municipal works dataset is a high-priority Navigation candidate because its description documents GeoPortal publication and reporting of restrictions to Waze. It is not yet a verified third-party real-time API. The resource-level technical audit records the endpoint, freshness, schema and routing-readiness gaps. Vila Franca de Xira's municipal tree inventory is publicly viewable through an official online platform. Its page, updated 13 February 2026, describes tree IDs, species, location, field-survey date and annual updates. The explicit reuse licence and machine-readable service remain unverified. The 2024 report records 32,258 georeferenced elements; the 2025 report records 32,256 after an update. Keep these as separate dated snapshots. Amadora has thematic equipment, heritage and green-space maps, but its principal 1:2,000 cartographic base derives from a 2009 survey. Sesimbra and Setúbal have public GeoPortal discovery routes, with historical POI and green-heritage inventory evidence. Moita has documented 2022 homologated NdD1 topographic cartography with EPSG:3763 and reported positional accuracy, but public reuse rights remain unverified.

These are source-discovery findings, not approval to acquire or reuse data. Read the dedicated audit for source dates, licences, technical access, product suitability and unresolved questions.

## 4.1 Priority B detailed audit status

The seven Priority B municipalities have a dedicated [municipal dataset-level audit](aml-priority-b-dataset-audit.md).

- **Odivelas:** public GIS groups for roads, parking/utilities, pedestrian space, collective equipment and environmental-management facilities. EPSG:3763. DGOU/DPU/SIG attribution is not a reuse licence.
- **Palmela:** GIS layers for taxi ranks, shelters, rail stations, traffic calming, roads, emergency access and collective equipment. EPSG:3763; road dashboard supports JSON, GeoJSON and PBF with a 2,000-record response limit. Resource-level licence unresolved.
- **Mafra:** GeoMafra, SMOT-MM and an open-data catalogue covering equipment, environment, mobility, cartography and other municipal themes. The catalogue identifies itself as in development; individual datasets were not verified.
- **Sintra:** public GeoSintra exposes planning, biodiversity, habitat and base-cartography layers, including roads, paths, trees, parking, rail, hydrography and toponymy. The inspected base cartography is dated December 2014; exact reuse rights remain unresolved.
- **Barreiro:** new municipal Geoportal and named PDM equipment map categories for education, health, social services, culture, recreation and sport. Exact resource endpoints, licences and data dates remain unverified.
- **Montijo:** municipal ArcGIS services expose 1:2,000 cartography and PDM layers for roads, parking, green/leisure areas and equipment. EPSG:3763, GeoJSON support and a 1,000-record response limit were identified. SIG/CMM attribution is not a reuse licence.
- **Alcochete:** public Geocortex viewer provides location plans, topographic cartography, orthophotos and cadastral information. Separate municipal pages identify water, waste, beaches, sports and public services, but reusable amenity datasets were not established.

The detailed audit distinguishes service inspection from portal discovery and records historic, planning-only, internal and operational data limitations. No datasets were downloaded or bulk queried.

## 4.2 Priority C detailed audit status

The six Priority C municipalities have a dedicated [municipal dataset-level audit](aml-priority-c-dataset-audit.md).

- **Oeiras:** extensive open-data catalogue, including CC BY 4.0 and CC0 records, GeoJSON/WFS resources, green spaces, play equipment, kiosks, waste equipment, hydrography and municipal works. Source-data dates and resource metadata remain uneven.
- **Amadora:** public GeoPortal and Atlas for equipment, services, cultural heritage, green spaces and cartography. Main 1:2,000 base derives from a 2009 survey and was homologated in 2012/2013. Several open-data records date to 2018.
- **Vila Franca de Xira:** 2025 municipal report confirms a georeferenced tree inventory of 32,256 urban trees, plus municipal furniture and recreation/playground inventories integrated into ArcGIS Online. Public sharing and reuse rights remain unverified.
- **Sesimbra:** public geoSesimbra provides base cartography, toponymy, POIs and territorial plans. Detailed GIS layers and monthly update cadence found in 2015 records are treated as historical, not current guarantees.
- **Setúbal:** municipal GeoPortal covers cartography, orthophotography, POIs and PDM/PMOT. A 2019 source describes a georeferenced green-heritage inventory; current availability and rights need verification.
- **Moita:** City as a Platform and municipal GIS infrastructure identified. 2022 topographic vector cartography has documented DGT homologation, EPSG:3763, planimetric RMSE 0.30 m, altimetric RMSE 0.40 m and thematic accuracy of at least 95%. Public reuse rights remain unverified.


## 5. Amenity coverage categories

For each municipality, assess these categories independently. The comparative 18-municipality status matrix is maintained in the [AML Municipal Category Coverage Matrix](aml-municipal-category-coverage-matrix.md). Use its evidence codes consistently. Completed category audits include [public toilets](aml-public-toilets-category-audit.md), [drinking-water points](aml-drinking-water-points-category-audit.md), [waste and recycling](aml-waste-and-recycling-category-audit.md) and [public Wi-Fi](aml-public-wifi-category-audit.md), [benches and shelters](aml-benches-shelters-category-audit.md), [pedestrian accessibility](aml-pedestrian-accessibility-category-audit.md), [parking and mobility infrastructure](aml-parking-and-mobility-infrastructure-category-audit.md) and [emergency and safety facilities](aml-emergency-and-safety-category-audit.md). A missing entry means research has not established category-specific evidence; it does not mean the facility does not exist.

| Category | Required distinctions and attributes |
|---|---|
| Public toilets | Public/private, opening hours, seasonal status, fees, accessible facilities, baby-changing facilities, maintenance/closure status. |
| Drinking fountains and water points | Drinking-water status, source type, public access, seasonal operation, flow/maintenance status. |
| Waste and recycling | Container/recycling point, accepted materials, ecocentre, collection site, access restrictions, service operator. |
| Public Wi-Fi | Exact access-point location, operator, public access conditions, operating hours, service status and verification date. |
| Benches and shelters | Separate public bench, integrated seating, table/bench set, leaning rail, bus-stop shelter, shelter component, bus-stop post and covered rest area. Record ownership, maintenance, seat/backrest/armrest details, step-free access, clear width, wheelchair waiting space, shade, condition, source dates and public access. |
| Playgrounds and recreation | Playground, outdoor fitness, sports facility, public park, opening/access rules, age or use restrictions. |
| Public buildings and services | Municipal office, library, cultural venue, social service, health facility and other public-facing service. |
| Trees and green infrastructure | Individual tree versus green area, species where verified, maintenance state, canopy/planting date if available. |
| Pedestrian infrastructure | Footways, crossings, steps, ramps, tactile paving, pedestrian zones and accessibility attributes. |
| Public parking and mobility amenities | Public parking, accessible spaces, bicycle parking, charging points and shared-mobility stations. |
| Emergency and safety facilities | Public-facing fire station, police facility, defibrillator and emergency equipment. Keep static facility locations separate from live operational availability. |

## 6. Reusable dataset assessment record

Create one assessment record per exact dataset or service layer, not one record per portal. Reuse this template for all Portuguese municipalities.

| Field | Required record |
|---|---|
| Assessment ID | Stable CMR identifier. |
| Municipality and coverage | Municipality, parish or cross-boundary extent; note gaps and overlaps. |
| Category | Amenity or infrastructure category from section 5. |
| Publisher and data owner | Responsible public authority or operator, not merely the portal vendor. |
| Dataset/resource title | Exact official title and resource identifier. |
| Canonical source URL | Dataset record and direct resource/service endpoint. |
| Access method | Download, API, WFS, WMS, ArcGIS REST, catalogue only, manual viewer or other. |
| Formats and schema | GeoJSON, GeoPackage, CSV, Shapefile, JSON, PBF or other; fields and geometry type. |
| Coordinate reference system | Declared CRS and any transformation required. |
| Licence and rights | Exact licence/version, attribution, share-alike, commercial-use, caching and redistribution conditions. Record “unknown” where unresolved. |
| Source and data dates | Publication, last metadata update, actual data update, retrieval date and effective date if applicable. |
| Update cadence | Published cadence and observed cadence, kept separate. |
| Spatial quality | Positional accuracy, scale, geometry validity, topology and coordinate precision where known. |
| Attribute quality | Required fields, null rates, definitions, identifiers and classification consistency. |
| Completeness | Expected entities versus observed entities, denominator source and known exclusions. |
| Operational validity | Open/closed, active/inactive, seasonal, planned, under construction or unknown; record evidence date. |
| Provenance | Original producer, upstream sources, transformations and dependencies. |
| CMR product suitability | Wiki, Maps, Navigation, What If?; assess separately and explain limitations. |
| Privacy and sensitivity | Personal data, sensitive facilities, security or disclosure concerns. |
| Readiness state | Discovery, metadata checked, rights checked, technical test eligible, owner-approved acquisition, validated, rejected or stale. |
| Next action and owner | Exact verification task, responsible party and dependency. |
| Evidence | Official metadata, licence text, service description, technical inspection and verification date. |

## 7. Assessment and readiness rules

1. Assess each resource independently. A portal-wide licence statement is insufficient unless it explicitly covers the exact resource.
2. Distinguish metadata update date from the date the underlying data was last updated.
3. Do not infer operational status from a mapped point. Opening hours, seasonal availability, potable water, accessibility and service status require suitable evidence.
4. Do not compare completeness without a defined denominator and matching geographic/time scope.
5. Keep municipal, regional and national sources linked by provenance. Do not silently merge duplicate or conflicting records.
6. Treat a map viewer as discovery evidence until its underlying data, access method and rights are established.
7. Do not infer absence from an empty catalogue, missing layer or failed endpoint.
8. Preserve source-specific CRS and geometry quality. Do not assume all municipal services use WGS84.
9. Navigation suitability requires separate topology, access, restriction, freshness and safety validation. A public-amenity dataset alone is not navigation-ready.
10. Record the exact date and evidence supporting every readiness transition.

### Readiness states

- **Discovery:** portal, catalogue or potential source found.
- **Metadata checked:** exact dataset/resource and publisher identified.
- **Rights checked:** exact licence and relevant reuse conditions verified.
- **Technical test eligible:** access, format, schema, CRS and resource limits reviewed. This state does not authorise acquisition.
- **Owner-approved acquisition:** separate explicit approval exists for the exact resource and bounded acquisition task.
- **Validated:** quality, provenance, coverage, freshness and intended product use have passed documented checks.
- **Rejected or stale:** rights, quality, access, freshness or suitability make the resource unusable for the intended purpose.

## 8. Next research sequence

The initial source-discovery passes for Priority A, B and C are complete and cover all 18 AML municipalities. Their detailed findings remain in the three audit documents. Do not repeat the portal-discovery phase as if Priority B or Priority C were still unaudited.

1. Use the [18-municipality category coverage matrix](aml-municipal-category-coverage-matrix.md) to select a category with substantial geographic gaps.
2. Compare that same category across all 18 municipalities using the existing Priority A, B and C audits as the starting evidence.
3. For each municipality, check the same official source types and record search scope, date, exact resource, licence, feature date, spatial coverage, format, CRS, schema, access limits and operational status.
4. Balanced 18-municipality category audits are complete for all 11 categories in the [category matrix](aml-municipal-category-coverage-matrix.md): public toilets, drinking-water points, waste/recycling, public Wi-Fi, benches/shelters, pedestrian accessibility, parking/mobility infrastructure, emergency/safety facilities, trees/green infrastructure, play/recreation and public services. Do not repeat these baseline discovery passes.
5. Use the completed [trees and green infrastructure audit](aml-trees-green-infrastructure-category-audit.md), [play and recreation audit](aml-play-recreation-category-audit.md) and [public services audit](aml-public-services-category-audit.md) for targeted source-level follow-up. All 18 municipalities have a recorded assessment for each category.
6. Keep emergency facilities separate from live deployments, staffing, vehicle availability, response times, incident records and operational readiness. Do not infer emergency capacity from a mapped location or publish sensitive operational details. Cross-reference hospitals and ordinary healthcare facilities to the existing health/public-services domain rather than duplicating their records.
7. No broad category candidate remains in the current 11-category matrix. Select the next task from documented source-quality, rights, freshness, coverage or product-readiness gaps. Do not turn category completion into automatic dataset acquisition or implementation.
8. Rotate municipal checks within each category. Do not conduct another municipality-only deep dive simply because its portal is easier to inspect.
9. Promote a source to resource-level technical audit only when an exact record or service is found. Resolve source-specific CRS, freshness, licence, schema and operational-status questions there.
10. Keep unresolved Priority A technical issues and Priority C portal questions as targeted follow-ups. Revisit Oeiras roadworks and cycling endpoints only when a cross-municipality comparison or a specific Navigation requirement makes them relevant. PR #42 records the current endpoint verification limits; its manual browser inspection remains outstanding and is not a prerequisite for the wider AML category audit.
11. Compare municipal evidence with national and regional sources, including the AML Região Inteligente platform, without assuming its 14-municipality partnership provides complete public datasets.
12. Record negative searches, conflicts, missing data and denominator limitations. Never interpret a missing source as proof that a facility does not exist.
13. Define any dataset acquisition, provider contact or integration as a separate task with its own approval and technical gates.

## 9. Approval boundary

This inventory authorises documentation and public-source research within the applicable access terms. It does not authorise dataset downloads, bulk extraction, automated harvesting, imports, storage, transformation, provider contact, credentials, API integration, redistribution, publication, paid services or production use. Those activities retain their separate approval, licensing, privacy, security and technical gates.

Do not place municipal datasets, generated map files, caches, routing graphs or build outputs in Git. Follow the [AML laptop-first development and storage plan](../../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) before any separately approved data operation.
