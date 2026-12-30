# AML Cross-Category Source Readiness and Validation Backlog

**Assessment date:** 30 December 2026  
**Scope:** Existing public-source research across 11 amenity/service categories and all 18 AML municipalities.  
**Status:** Desk-based prioritisation. No local dataset file was saved, imported, transformed or cached in a CMR application. A limited set of catalogue Transferir links inadvertently triggered full GeoJSON collection requests; this is documented in section 8.

## 1. Purpose

The 11 category audits establish where evidence exists. They do not establish that the underlying resources are reusable, current, complete or technically suitable.

This document selects the next resource-level checks across categories. It is a validation backlog, not an acquisition plan or implementation approval. The detailed category audits and municipal Priority A/B/C audits remain the owners of source-specific evidence.

The assessment follows the existing [AML source inventory readiness rules](aml-municipal-source-inventory.md#7-assessment-and-readiness-rules) and [CMR Data Standards](../../DATA_STANDARDS.md). It preserves the rule that coverage, positional accuracy, topology, freshness, source reliability, verification and licence status are separate dimensions. A single composite score would conceal material gaps, so no numerical readiness score is assigned.

## 2. Assessment dimensions

Assess every exact dataset or service independently. Do not inherit a portal-wide licence, CRS, update cadence or completeness claim.

| Dimension | Required evidence | Status vocabulary |
|---|---|---|
| Rights | Exact resource licence and version, attribution, share-alike, commercial reuse, modification, caching and redistribution conditions | Confirmed / Partial / Unknown / Incompatible |
| Resource access | Exact resource URL or layer ID, current response, supported formats, authentication and documented limits | Confirmed / Partial / Unknown / Unavailable |
| Temporal quality | Actual feature survey/edit date, metadata date, update frequency, validity period and evidence of maintenance | Confirmed / Partial / Unknown / Stale |
| Spatial quality | Geometry type, declared and actual CRS, coordinate validity, positional accuracy and spatial coverage | Confirmed / Partial / Unknown / Defective |
| Schema and semantics | Field definitions, stable identifiers, category meanings, ownership/provider, access and operational-status distinctions | Confirmed / Partial / Unknown / Defective |
| Coverage and completeness | Geographic extent, known omissions, denominator, source scope and independent completeness evidence | Confirmed / Partial / Unknown / Incomplete |
| Intended use | Suitability for Wiki, Maps, Navigation or What If? assessed separately | Suitable / Conditional / Unsuitable / Not assessed |

**Confirmed** means the cited evidence directly supports the exact resource and intended use. A catalogue label alone is not enough. **Partial** means some evidence exists but a named blocker remains. **Unknown** means the audit did not establish the fact. **Stale** and **Defective** are explicit negative findings, not missing information.

A candidate cannot advance to technical-test eligibility while rights, exact resource access, schema or CRS has a blocking unknown. Technical-test eligibility is not permission to download or acquire data. Separate approval remains required for any data operation.

## 3. Priority queue

Priorities below order research effort. They do not certify readiness.

### Priority 1: Resolve exact-resource metadata for declared open datasets

| Candidate | Categories | Existing evidence | Blocking questions | Next desk-based check |
|---|---|---|---|---|
| Cascais drinking fountains | Drinking-water points | Exact GeoCascais dataset; Creative Commons Attribution declared; WGS84 / EPSG:4326; GeoJSON, GeoPackage and other formats listed. The category audit identifies it as the strongest exact municipal drinking-fountain candidate. | The linked Open Definition CC-BY entry identifies CC BY 4.0 for data; exact attribution wording and any dataset-specific conditions; feature date and update cadence; potable/non-potable classification; public access and operational-state fields; completeness. | Open the exact dataset and licence metadata pages. Record the direct resource identifiers, schema and published temporal metadata. Do not download the resource. |
| Lisboa public toilets | Public toilets | General sanitary layer metadata identifies point geometry and ownership, condition and record-date fields. Separate automatic-toilet ArcGIS layer is point geometry, EPSG:3857, GeoJSON, max 2,000 records, data edit 21 Sep 2026. | General layer CRS/edit date and exact catalogue linkage unknown. Automatic resource metadata remains stale; feature dates, completeness, access and operation unknown. | Keep the two datasets separate. Confirm linkage, rights, feature-date semantics and completeness. No feature requests. |
| Lisboa water features | Drinking-water points | Exact municipal dataset record; CC0 declared; GeoJSON listed. The ArcGIS layer is point geometry in 102100 (3857), with typology and accessibility fields; service edit 28 December 2026. | Resource metadata is old/incomplete, with unknown data-update date, 2016 metadata date and inactive datastore. The layer mixes fountains, taps, wells, lakes and other water structures; no potable-status field is published. | Reconcile the stale resource metadata with the service schema. Establish potable feature types from authoritative evidence; do not infer potability. |
| Lisboa tree inventory | Trees and green infrastructure | Exact [Arvoredo](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo) record; CC0 declared; GeoJSON listed. ArcGIS layer 0 is a point layer in 102100 (3857), with SIG/GlobalID, species, address, maintenance and typology fields; service edit 28 December 2026. | Separate resource metadata is old/incomplete, with unknown data-update date and inactive datastore. Individual tree survey dates, positional accuracy and completeness remain unknown. | Verify feature-survey dates, field meanings, attribution and completeness from metadata or official documentation. |
| Lisboa selective-collection points | Waste and recycling | Exact [Ecoponto](https://dados.cm-lisboa.pt/dataset/ecoponto) record; CC0 declared; GeoJSON listed. ArcGIS layer 2 is point geometry in 102100 (3857), distinguishes surface and underground ecopoints, and reports a 28 December 2026 service edit. | Separate GeoJSON resource metadata has unknown update dates and no views. Feature survey dates, accepted streams and completeness remain unknown. | Reconcile resource metadata with service metadata; verify category semantics and completeness without requesting features. |
| Lisboa playgrounds | Play and recreation | Two metadata-only publications identify point layers. MapServer layer 13 uses EPSG:3857, GeoJSON, max 1,000 and fields including DTM_UPD; Geocortex layer 32 links to the same Geodados dataset. | Exact relationship between both services and catalogue resource unresolved. No service edit timestamp or feature-date values verified; resource metadata remains stale. | Resolve service identity and feature-date semantics. No feature requests. |
| Lisboa fire stations | Emergency and safety | POISocorro layer 1 is point geometry, EPSG:3857, GeoJSON, max 1,000, with station name/address/type fields and a 30 Oct 2026 data edit. Dataset declares CC0. | Feature survey date, completeness and current public-facing status remain unknown. Service edit date is not operational verification. | Preserve station locations separately from staffing, vehicle deployment and response capability. No feature requests. |

These Lisboa records must remain separate dataset assessments. WKID 3857 identifies the WGS84 / Web Mercator projected CRS. Do not treat it as EPSG:4326, and do not infer that every dataset in the same catalogue uses the same service CRS.

### Priority 2: Resolve licence and resource distribution for Cascais and Oeiras

| Candidate | Categories | Existing evidence | Blocking questions | Next desk-based check |
|---|---|---|---|---|
| Cascais defibrillators | Emergency and safety | Exact [Desfibrilhador](https://dados.gov.pt/en/datasets/geocascais-desfibrilhador) record; CC BY 4.0 and EPSG:4326. GeoJSON resource updated 30 December 2026 (20.8 KiB), datastore inactive. | Feature survey date, update cadence, exact attribution, installed versus planned/licensing-pending status, public access and completeness remain unknown. | Verify field semantics and attribution. Preserve installed, awaiting-licensing and planned devices as separate states. |
| Cascais sports facilities | Play and recreation | Exact [Equipamentos Desportivos](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentodesportivo) record; CC BY 4.0 and EPSG:4326. GeoJSON resource updated 23 December 2026 (184 KiB), datastore inactive. | Feature survey date, exact attribution, facility subtypes and completeness remain unknown. Sports facilities are not a playground inventory. | Verify schema, facility subtypes and public-access conditions. |
| Cascais health facilities | Public services | Exact [Equipamentos Saúde](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentosaude) record; CC BY 4.0 and EPSG:4326. GeoJSON resource updated 30 December 2026 (17.2 KiB), datastore inactive. | Feature survey date, provider ownership, facility subtype, operational status and completeness remain unknown. | Verify schema and provider ownership. Do not assume every health facility is public. |
| Cascais parking | Parking and mobility | Exact [Estacionamento](https://dados.gov.pt/pt/datasets/geocascais-estacionamento) record; CC BY 4.0 declared; EPSG:4326 recorded. | Resource distributions, temporal coverage, update frequency and whether the dataset covers car parks, on-street bays, accessible bays or only selected features. | Resolve exact resource URL and schema from the publisher record. Define the asset classes before any technical assessment. |
| Oeiras green spaces and recreation | Trees and green infrastructure; play and recreation | Exact [Espaços Verdes e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-espacos-verdes-e-recreio) record; CC BY 4.0, updated 29 July 2026; metadata quality 56%. | Resource distributions, temporal coverage and update frequency are missing. Distinguish park polygons from individual play assets. | Determine whether a current direct resource exists and whether it has feature-level identifiers and dates. |
| Oeiras parks and gardens | Trees and green infrastructure | Exact [Espaços Verdes: Parques e Jardins](https://dados.gov.pt/pt/datasets/espacos-verdes-parques-e-jardins) record; CC BY 4.0, updated 19 October 2026; metadata quality 56%. | Resource distributions, temporal coverage and update frequency are missing. Description cites PDM 2015 and cartography from 2016, homologated in 2018. | Treat as park/garden polygons, not an individual tree inventory. |
| Oeiras tree heritage | Trees and green infrastructure | Exact [Biodiversidade: Património Arbóreo](https://dados.gov.pt/pt/datasets/biodiversidade-patrimonio-arboreo) record; CC BY 4.0, updated 25 November 2026; metadata quality 44%. | Resource distributions, temporal coverage and update frequency are missing. Catalogue date is not a tree survey date. | Establish whether a current direct resource exists, then inspect schema and feature dates. |
| Oeiras play equipment | Play and recreation | Exact [Equipamentos de Jogo e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio) record; CC BY 4.0, updated 29 July 2026; metadata quality 44%. | Description, resource distributions, temporal coverage and update frequency are missing. | Resolve the actual resource and metadata before considering a technical test. |
| Oeiras health facilities | Public services | Exact [Equipamentos de Utilização Coletiva: Saúde](https://dados.gov.pt/pt/datasets/equipamentos-utilizacao-colectiva-saude) record; CC BY 4.0, updated 29 July 2026; metadata quality 56%. | Resource distributions, temporal coverage and update frequency are missing; public/private provider distinctions remain unresolved. | Identify the resource distribution and schema. Establish provider ownership and source-data dates. |
| Oeiras parking and mobility | Parking and mobility | Exact records for bicycle docks, parking meters and taxi ranks; several records declare CC BY 4.0. | Resource URLs, feature dates, current operational state and differences between static infrastructure and live availability. | Assess each dataset independently. Do not treat parking meters, taxi ranks and bicycle docks as interchangeable assets. |

Cascais DAE, sports and health GeoJSON resources have dated resource metadata and CC BY 4.0 declarations, but their datastores are inactive and feature survey dates remain unknown. Oeiras has several CC BY 4.0 catalogue records, but resource distributions and temporal metadata are missing.

### Priority 3: Resolve rights and layer-level semantics for GIS services

| Candidate | Categories | Existing evidence | Blocking questions | Next desk-based check |
|---|---|---|---|---|
| Seixal municipal GIS | Waste, trees, play/recreation, public services, public Wi-Fi | Exact ArcGIS service and layer IDs; JSON, GeoJSON and PBF query formats; EPSG:3763. Some layers have source-described 2024 update information; several responses have a 2,000-record limit. | No resource-level reuse licence; layer-specific feature dates; completeness; public/private access semantics; service limits and editability. | Use published service metadata only to map layer IDs to categories, fields, dates, limits and rights statements. Do not issue bulk feature queries. |
| Loures public-equipment GIS | Public services, play/recreation, trees/green, emergency/safety and other facilities | ArcGIS REST service, 12 facility layers, layer IDs, schema fields, EPSG:3763 and JSON/GeoJSON/PBF query formats. | No licence or reuse terms found; exact layer-level freshness, access semantics and completeness remain unknown. | Identify exact layer IDs and documented metadata fields. Record rights as unknown until an explicit resource-level statement is found. |
| Almada WFS/WMS services | Waste, parking/mobility, public equipment and other facilities | Exact service families and municipal dataset records; some source records dated 2021. | Resource-level licence, exact layer schemas, current feature dates and completeness. | Locate individual GeoNetwork/resource records and published licence statements. Do not treat general open-data portal wording as a licence grant. |
| Odivelas public GIS | Public services, parking/mobility and collective equipment | Public map-service directory, collective-equipment categories and EPSG:3763 service evidence. | Exact thematic layer IDs, rights, feature dates, schema and export conditions. | Identify exact public-service and parking layers through service metadata, without extracting features. |
| Palmela municipal GIS | Parking/mobility, play/recreation and public equipment | ArcGIS REST directories, layer catalogues and EPSG:3763; some services support JSON, GeoJSON and PBF with response limits. | Resource-level licence, current dates, exact layer identifiers and public-access semantics. | Prioritise named amenity layers and find explicit resource terms. Attribution to SIG/CMM is not an open licence. |
| Vila Franca de Xira tree inventory | Trees and green infrastructure | Official public viewer and municipal reports describe tree IDs, species, locations, survey dates and annual updates. | Machine-readable public service, explicit reuse licence, current feature date and reproducible export. | Check public layer metadata and terms. Do not request private access or contact the municipality. |

A technically queryable GIS endpoint remains at **rights unknown** until the exact layer's reuse terms are established. Query format, public visibility, attribution text and editing capability are not substitutes for a licence.

### Priority 4: Keep as discovery evidence until a structured resource exists

| Source family | Categories | Why it remains below the resource-validation queue |
|---|---|---|
| AML public-library network and DGLAB directory | Public services | Strong regional coverage across all 18 municipalities and useful catalogue discovery. No complete, verified, openly licensed, geocoded branch dataset was established in the category audit. |
| TML pedestrian-accessibility study | Pedestrian accessibility | Comparable metropolitan evidence around selected public-transport stops and interchanges, but not a current, complete municipal footway or accessible-route inventory. |
| TML Intervenções amL OGC API | Benches and shelters | Records stop-infrastructure interventions, not the complete current bench and shelter asset state. |
| Municipal public Wi-Fi pages and operator evidence | Public Wi-Fi | Service evidence exists in 14 municipalities, but no openly reusable hotspot dataset was identified. Access conditions and historical deployments vary. |
| Municipal pages, procurement, park guides and assembly minutes | Public toilets, benches, play/recreation and public services | Useful discovery evidence, but generally not exact machine-readable facility resources with verified reuse rights and feature dates. |
| TML Estacionamento amL | Parking and mobility | CC BY 4.0 is declared, but the catalogue description contains an unresolved semantic inconsistency between parking capacity and taxi-licence references. The resource schema and intended meaning must be resolved first. |
| Oeiras undifferentiated-waste equipment record | Waste and recycling | CC0 is declared, but the catalogue record dates to 27 November 2017 and lacks temporal coverage/update frequency. Treat as stale until current source data is independently established. |
| Lisboa automatic public-toilet resource | Public toilets | CC0 is declared, but resource metadata reports an unknown data-update date, metadata last updated in 2016, inactive datastore and incomplete record availability. Treat as stale/incomplete. |

## 4. Cross-category findings

1. **Declared licences are concentrated in a small set of municipal publishers.** Cascais and Lisboa have the clearest exact municipal resource records in the current AML sample. Oeiras has many declared open licences, but weaker resource-distribution and temporal metadata.
2. **Technical access is more common than verified reuse rights.** Loures, Seixal, Almada, Odivelas and Palmela expose useful GIS discovery routes, but exact reuse conditions remain unresolved for the candidate layers.
3. **Metadata freshness and feature freshness are repeatedly confused.** A recent catalogue update is not evidence that the underlying facilities were recently surveyed or verified.
4. **CRS handling needs explicit validation.** Several Lisboa records use the shorthand “WGS84 (WKID:3857)”. Treat this as WGS 84 / Web Mercator, distinct from EPSG:4326. Record source-service CRS and GeoJSON export CRS separately.
5. **No complete, comparable AML asset inventory has been established.** Category evidence across 18 municipalities is not equivalent to feature-level coverage across all 18.
6. **Static location data cannot support live operational claims.** Opening hours, accessibility, potable status, service availability, installed DAE status, parking vacancy and emergency capability need separate evidence and validity dates.
7. **Navigation remains outside this backlog's acceptance criteria.** A public-amenity point or facility layer does not establish road access, pedestrian connectivity, legal access, routing suitability or safety.

## 5. Recommended validation sequence

1. Prepare synthetic-only validation contracts for Lisboa toilet, playground and fire schemas. Keep service linkage and feature-date gaps explicit. Confirm Cascais attribution wording separately.
2. Reconcile Cascais DAE, sports and health resource timestamps with feature-date evidence. Continue metadata review of parking. Keep provider ownership, installed status and facility type explicit.
3. Resolve whether the Oeiras CC BY 4.0 records have actual resource distributions. Stop if the catalogue has no usable resource or no adequate temporal metadata.
4. Inspect published metadata for Seixal and Loures layer IDs, rights and freshness. Do not issue bulk queries.
5. Resolve Almada, Odivelas and Palmela resource-level rights before any technical test is considered.
6. Reassess regional discovery sources only where they can provide a stable identifier, open resource, coverage denominator or reliable update commitment.
7. Update the source inventory readiness state with dated evidence. Do not promote any candidate solely because its metadata page is recent.

## 6. Readiness decision rules

Use the canonical states in the [AML municipal source inventory](aml-municipal-source-inventory.md#7-assessment-and-readiness-rules):

- **Discovery:** a portal or source is identified.
- **Metadata checked:** the exact dataset/resource metadata is inspected.
- **Rights checked:** exact licence and relevant conditions are verified.
- **Technical test eligible:** resource access, format, schema, CRS and limits are reviewed. This does not authorise acquisition.
- **Validated:** provenance, quality, coverage, freshness and the intended product use pass documented checks.
- **Rejected or stale:** rights, quality, access, freshness or suitability make the resource unusable for the intended purpose.

Never skip a state. Preserve separate evidence for each dimension. An unresolved rights issue blocks data acquisition even when the technical endpoint is accessible.

## 7. Approval boundary

This backlog uses public documentation and previously inspected metadata only. It does not authorise resource downloads, bulk API requests, scraping, local storage, caching, transformations, data imports, provider contact, credentials, paid services, redistribution, publication, external integration, production use or deployment.

Any future technical test must have its own bounded scope, acceptance criteria, isolated environment, storage preflight and owner approval under the [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md). Approval of this research backlog does not approve any of those downstream actions.

## 8. First resource-level metadata verification

Detailed evidence and source links are recorded in the [AML Resource Metadata Verification report](aml-resource-metadata-verification-2026-12-30.md).

Key findings:
- **Cascais Bebedouro:** GeoJSON and GeoPackage resource IDs, sizes and update timestamps verified. The linked Open Definition entry identifies CC BY 4.0 for data. Dataset-specific attribution wording remains unresolved.
- **Cascais DAE, sports and health:** GeoJSON resources updated 30 December, 23 December and 30 December 2026 respectively. All three datastores are inactive; feature survey dates remain unknown. Linked licence entries identify CC BY 4.0 for data.
- **Oeiras:** CC BY 4.0 records have metadata quality between 44% and 56%, with resource distributions and temporal coverage missing. The parks/gardens record cites PDM 2015 and cartography from 2016, homologated in 2018.
- **Lisboa toilets:** general sanitary metadata exposes ownership, condition and date fields but no service CRS/edit date. The separate automatic-toilet layer reports EPSG:3857 and a 21 September 2026 service edit. **Playgrounds:** two point-layer metadata publications expose schema and EPSG:3857, but exact service linkage and feature dates remain unresolved.
- **Lisboa trees:** the catalogue resource metadata dates to 2016 and is incomplete, while the ArcGIS layer reports a 28 December 2026 service edit. Feature survey dates remain unknown.
- **Lisboa playgrounds:** the MapServer layer exposes DTM_ADD and DTM_UPD fields, but their values and service-level edit timestamp were not established. The catalogue resource remains stale/incomplete.
- **Lisboa water features:** resource metadata is old/incomplete, while the ArcGIS layer reports a 28 December 2026 edit. It mixes fountains, taps, wells, lakes and other water structures; published fields do not establish potability.
- **CRS:** WKID 3857 is WGS 84 / Pseudo-Mercator, distinct from EPSG:4326. It is not inherently contradictory when labelled with the WGS84 datum.

**Access incident:** opening the catalogue Transferir links for four Lisboa resources inadvertently triggered full GeoJSON collection requests. No local files were saved or imported. This is documented in the detailed report. No further feature queries were made. Future checks must use metadata-only pages unless a separately approved test authorises feature access.
