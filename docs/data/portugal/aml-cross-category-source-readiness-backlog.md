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
| Lisboa public toilets | Public toilets | Exact municipal dataset record; CC0 declared; GeoJSON resource listed. | Catalogue reports WGS84 with WKID 3857. This identifies the WGS84 datum with Web Mercator, not EPSG:4326. The exact source-layer metadata and feature date remain unknown; a linked GeoJSON resource is listed. | Compare the catalogue, resource metadata and source-layer spatial-reference declarations. Record whether the contradiction is corrected by authoritative resource metadata. |
| Lisboa water features | Drinking-water points | Exact municipal water-feature dataset record; CC0 declared; GeoJSON resource listed. | The generic water-feature dataset must be reconciled with actual drinking-fountain features; potable classification, actual geometry CRS, feature date and operational status remain unknown. | Compare resource metadata and source-layer fields with the municipal drinking-fountain evidence. Record which feature types are potable and which must be excluded. |
| Lisboa tree inventory | Trees and green infrastructure | Exact [Arvoredo](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo) record; CC0 declared; GeoJSON and WGS84 listed. | Feature dates, schema, positional accuracy and current completeness are unknown; catalogue update is not a field-survey date. | Inspect exact resource metadata and source-layer fields. Record feature date, tree identifiers, geometry and completeness limitations. |
| Lisboa selective-collection points | Waste and recycling | Exact [Ecoponto](https://dados.cm-lisboa.pt/dataset/ecoponto) record; CC0 declared; GeoJSON listed; metadata update recorded in November 2026. | Catalogue reports WGS84 with WKID 3857. The ArcGIS Ecopontos layer confirms spatial reference 102100 (3857), point geometry and GeoJSON support. Feature survey date, accepted waste streams and completeness remain unknown. | Inspect exact resource metadata and field definitions. Verify the source-layer CRS and whether each feature is a public ecopoint. |
| Lisboa playgrounds | Play and recreation | Exact [Parques Infantis](https://dados.cm-lisboa.pt/pt_PT/dataset/parques-infantis) record; CC0 declared; GeoJSON listed. | Catalogue reports WGS84 (WKID:3857), a WGS84-datum Web Mercator CRS. The exact playground layer CRS and export behaviour were not independently inspected. Feature dates, completeness, accessibility and operational condition are unknown. | Resolve the CRS at the resource/source-layer level, then document playground type, identifiers, feature date and known omissions. |
| Lisboa fire stations | Emergency and safety | Exact municipal Bombeiros dataset; CC0 declared; GeoJSON resource listed. | Catalogue reports WGS84 with WKID 3857. The POISocorro service metadata confirms spatial reference 102100 (3857) and identifies the Bombeiros layer. Feature survey date, completeness and current public-facing status remain unknown. | Resolve actual CRS and feature dates. Keep public station locations separate from staffing, vehicle deployment and response capability. |

These Lisboa records must remain separate dataset assessments. WKID 3857 identifies the WGS84 / Web Mercator projected CRS. Do not treat it as EPSG:4326, and do not infer that every dataset in the same catalogue uses the same service CRS.

### Priority 2: Resolve licence and resource distribution for Cascais and Oeiras

| Candidate | Categories | Existing evidence | Blocking questions | Next desk-based check |
|---|---|---|---|---|
| Cascais defibrillators | Emergency and safety | Exact [Desfibrilhador](https://dados.gov.pt/en/datasets/geocascais-desfibrilhador) record; CC BY 4.0 and EPSG:4326 declared. | Direct resource distribution, feature date, update cadence, installed versus planned/licensing-pending status, public access and completeness. | Verify resource links and exact attribution. Preserve the municipal programme's separate installed, awaiting-licensing and planned statuses. |
| Cascais sports facilities | Play and recreation | Exact [Equipamentos Desportivos](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentodesportivo) record; Creative Commons Attribution and WGS84 declared; multiple formats listed. | Exact licence version, attribution, direct resource links, feature date and completeness. Sports facilities are not a playground inventory. | Resolve resource metadata and schema. Confirm facility subtypes and public-access conditions. |
| Cascais health facilities | Public services | Exact [Equipamentos Saúde](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentosaude) record; Creative Commons Attribution and WGS84 declared; multiple formats listed. | Exact licence version, provider ownership, facility subtype, resource dates, operational status and completeness. | Verify licence and resource metadata. Preserve provider and ownership distinctions; do not assume every health facility is public. |
| Cascais parking | Parking and mobility | Exact [Estacionamento](https://dados.gov.pt/pt/datasets/geocascais-estacionamento) record; CC BY 4.0 declared; EPSG:4326 recorded. | Resource distributions, temporal coverage, update frequency and whether the dataset covers car parks, on-street bays, accessible bays or only selected features. | Resolve exact resource URL and schema from the publisher record. Define the asset classes before any technical assessment. |
| Oeiras green spaces and recreation | Trees and green infrastructure; play and recreation | Exact [Espaços Verdes e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-espacos-verdes-e-recreio) record; CC BY 4.0 declared. | Resource distributions, feature dates, update frequency, metadata quality and separation of park polygons from individual play assets. | Determine whether a current direct resource exists and whether it has feature-level identifiers and dates. |
| Oeiras tree heritage | Trees and green infrastructure | Exact [Biodiversidade: Património Arbóreo](https://dados.gov.pt/pt/datasets/biodiversidade-patrimonio-arboreo) record; CC BY 4.0 declared; catalogue record updated 25 November 2026. | Resource distributions, temporal coverage and update frequency are missing; metadata quality reported at 44%. The catalogue date is not a tree survey date. | Establish whether a current direct resource exists, then inspect schema, feature dates and exact attribution. |
| Oeiras play equipment | Play and recreation | Exact [Equipamentos de Jogo e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio) record; CC BY 4.0 declared. | Resource distributions, feature dates and update frequency missing; metadata quality reported at 44%. | Resolve the actual resource and metadata before considering a technical test. |
| Oeiras health facilities | Public services | Exact [Equipamentos de Utilização Coletiva: Saúde](https://dados.gov.pt/pt/datasets/equipamentos-utilizacao-coletiva-saude) record; CC BY 4.0 declared. | Resource distributions, temporal coverage and update frequency missing; metadata quality reported at 56%; public/private provider distinctions. | Identify the resource distribution and schema. Establish provider ownership and source-data dates. |
| Oeiras parking and mobility | Parking and mobility | Exact records for bicycle docks, parking meters and taxi ranks; several records declare CC BY 4.0. | Resource URLs, feature dates, current operational state and differences between static infrastructure and live availability. | Assess each dataset independently. Do not treat parking meters, taxi ranks and bicycle docks as interchangeable assets. |

Cascais has stronger format and CRS evidence in its municipal records than many other municipalities. Its generic Creative Commons Attribution declaration still needs an exact version and attribution statement. Oeiras has a broader catalogue and declared licences, but missing resource distributions and temporal metadata prevent a technical-readiness claim.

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

1. Complete desk-based exact-resource metadata checks for Cascais drinking fountains and the Lisboa CC0 candidates. Resolve licence text, direct resource identifiers, CRS, schema and feature dates.
2. Verify Cascais DAE and sports/health/parking resources individually. Keep provider ownership, installed status and facility type explicit.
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

**Checked:** 30 December 2026. **Method:** catalogue records, resource metadata pages and ArcGIS service/layer metadata only. No local dataset files were retained or imported.

### Cascais drinking fountains

The exact [Bebedouro dataset record](https://dadosabertos.cascais.pt/en_AU/dataset/geocascais-bebedouro) declares Creative Commons Attribution, identifies GeoCascais as its source and states WGS84 / EPSG:4326. It lists KML, GeoPackage, Shapefile, DXF, CSV, JSON and GeoJSON resources.

The [GeoJSON resource metadata](https://dadosabertos.cascais.pt/en_AU/dataset/geocascais-bebedouro/resource/271d3e44-c0d0-4123-85ff-5c5fc2db6c22) reports:
- Resource ID `271d3e44-c0d0-4123-85ff-5c5fc2db6c22`.
- Resource created 9 March 2026.
- Data and metadata last updated 30 December 2026.
- Format GeoJSON, reported size 164.1 KiB.
- Resource state active, URL type upload, datastore active false, views available.

The [GeoPackage resource metadata](https://dadosabertos.cascais.pt/en_AU/dataset/geocascais-bebedouro/resource/3dc0e949-a16f-4a2b-be60-448a83d54bb8) reports ID `3dc0e949-a16f-4a2b-be60-448a83d54bb8`, size 204 KiB, datastore active false and no views. The linked [Open Definition CC-BY entry](https://opendefinition.org/licenses/cc-by/) identifies CC BY 4.0 for data. The resource pages do not provide a complete dataset-specific attribution statement or any additional conditions.

**Assessment:** rights Partial; resource metadata Partial; temporal quality Partial; spatial reference declared but not independently checked against file contents; schema Unknown; completeness Unknown. The 30 December resource update is not a feature survey date. The record is a strong candidate for a separately approved technical validation, not yet validated for use.

### Lisboa public toilets

The [Instalações Sanitárias record](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias) declares CC0 and lists a GeoJSON resource. Its catalogue record reports a bimonthly metadata cadence and an 18 November 2026 metadata update. The separate [GeoJSON resource metadata](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias/resource/a84b3919-f139-46d2-a4c9-83909e8ed21b) reports data last updated unknown, metadata last updated 6 June 2016, datastore inactive, source-file completeness unconfirmed and views available. The resource is marked active, but the datastore is not active. The catalogue reports WGS84 with WKID 3857, meaning WGS 84 / Pseudo-Mercator, not EPSG:4326.

The advertised GeoJSON resource link resolves to the municipal `Utilidades` ArcGIS FeatureServer layer 1 query endpoint. The service-layer metadata page could not be inspected in this review. The GeoJSON link was opened inadvertently while following the catalogue's Transferir link; this triggered a single full-collection request. No local file was saved or imported. No further feature queries were made.

**Assessment:** rights Partial pending exact resource provenance; resource access Partial because the resource is listed and active but its datastore is inactive; resource metadata is stale/incomplete and the underlying service feature freshness remains Unknown; service-layer CRS Unknown; completeness Unknown; operational status Unknown. The GeoJSON resource link was opened inadvertently through the catalogue Transferir link and triggered a full-collection request. No local file was saved or imported.

### Lisboa trees and water features

The [Arvoredo record](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo) and [Elementos de Água record](https://dados.cm-lisboa.pt/dataset/elementos-de-agua) each declare CC0 and list GeoJSON. The separate [Arvoredo resource metadata](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo/resource/268a877d-6d9b-4868-82d5-55e17b324f04) reports data last updated unknown, metadata last updated 14 September 2016, datastore inactive, source-file completeness unconfirmed and views available. Both records point to the [`Ambiente_DMEVAE` ArcGIS FeatureServer](https://services.arcgis.com/1dSrzEWVQn5kHHyK/arcgis/rest/services/Ambiente_DMEVAE/FeatureServer).

The published service metadata identifies:
- Service spatial reference 102100 (3857), units metres.
- Maximum record count 2,000.
- [Tree layer ID 0](https://services.arcgis.com/1dSrzEWVQn5kHHyK/arcgis/rest/services/Ambiente_DMEVAE/FeatureServer/0), point geometry, GeoJSON support, stable SIG and GlobalID fields, species, address, maintenance and typology attributes.
- [Water-elements layer ID 1](https://services.arcgis.com/1dSrzEWVQn5kHHyK/arcgis/rest/services/Ambiente_DMEVAE/FeatureServer/1), point geometry, GeoJSON support, SIG and GlobalID fields, address, designation, typology and a mobility-reduced field.
- Both layers report a service data last-edit timestamp of 28 December 2026.

The water-elements description explicitly combines fountains, taps, wells, lakes, reservoirs, aqueducts and other water features. The published field list does not expose a potable-water status field. Do not treat this layer as a drinking-fountain inventory without separate feature classification and potability evidence. The tree layer's data last-edit timestamp is not an individual tree survey date. The old resource-catalogue metadata does not reflect the service layer's later edit timestamp; retain both dates with their respective meanings.

**Assessment:** catalogue rights Partial pending exact resource attribution and reuse conditions; service access Partial; spatial service CRS Confirmed as 102100 (3857); schema Partial; feature survey dates and completeness Unknown. The tree resource's catalogue metadata is stale/incomplete despite the later service edit timestamp. No feature queries were made for these two layers.

### Lisboa selective-collection points

The [Ecoponto record](https://dados.cm-lisboa.pt/dataset/ecoponto) declares CC0 and lists GeoJSON. The [Ecoponto GeoJSON resource metadata](https://dados.cm-lisboa.pt/dataset/ecoponto/resource/29e1dcc3-c57b-4f60-bf1a-03c422a549a0) reports unknown data-update and creation dates, CC0, no views and an active resource state. The linked [`Amb_Reciclagem` ArcGIS layer metadata](https://services.arcgis.com/1dSrzEWVQn5kHHyK/arcgis/rest/services/Amb_Reciclagem/FeatureServer/layers) identifies layer 2 as `Ecopontos`, point geometry, spatial reference 102100 (3857), and supports JSON, GeoJSON and PBF. Its fields include SIG code, type identifier, description, parish, address/locality and installation type. The service distinguishes surface ecopoints from underground ecopoints. The layer metadata reports a data last-edit timestamp of 28 December 2026. This is a service edit timestamp, not a feature survey date, and it differs from the undated GeoJSON resource metadata.

The GeoJSON resource link was opened inadvertently while following the catalogue's Transferir link, triggering a single full-collection request. No local file was saved or imported. No further feature queries were made.

**Assessment:** service CRS and schema Confirmed for the published structural metadata; rights Partial pending exact resource provenance; temporal quality Partial because the service edit timestamp is not a feature survey date and the separate resource record has no update date; completeness and operational status Unknown. The layer represents ecopoints, not every municipal waste container or collection facility.

### Lisboa playgrounds and fire stations

The [Parques Infantis record](https://dados.cm-lisboa.pt/pt_PT/dataset/parques-infantis) and [Bombeiros record](https://dados.cm-lisboa.pt/dataset/bombeiros) declare CC0 and list GeoJSON. The [playground resource metadata](https://dados.cm-lisboa.pt/dataset/parques-infantis/resource/74208cbf-873b-492b-81e6-b373b63db1b3) reports data last updated unknown, metadata last updated 6 June 2016, datastore inactive, source-file completeness unconfirmed and views available. The resource state is active. The playground catalogue record reports WGS84 with WKID 3857; exact layer metadata was not independently inspected. The [`POISocorro` service metadata](https://services.arcgis.com/1dSrzEWVQn5kHHyK/arcgis/rest/services/POISocorro/FeatureServer) identifies a Bombeiros layer (ID 1), service spatial reference 102100 (3857), a maximum record count of 1,000 and GeoJSON support at the service level. The fire-service feature date and layer schema remain unknown.

The GeoJSON resource links for both records were opened inadvertently while following their catalogue Transferir links. Each triggered a single full-collection request. No local files were saved or imported. No further feature queries were made.

**Assessment:** playground resource metadata is stale/incomplete and its feature date and exact layer metadata remain Unknown; fire-service service CRS Confirmed at service level but layer-level schema and feature date Unknown; rights Partial pending exact resource provenance; completeness and current operational status Unknown. Public fire-station locations do not establish staffing or response readiness.

### Data-access incident and boundary

Following catalogue `Transferir` links for Lisboa public toilets, playgrounds, ecopoints and fire stations caused the browser retrieval to request each linked full GeoJSON feature collection. This was unintended. No response was saved as a local file, imported, transformed, cached or used in a CMR application. No additional feature queries were made after identifying this behaviour. Further verification must use metadata-only pages unless a separately approved technical test explicitly authorises feature access.

### Updated next steps

1. Obtain and inspect the exact Cascais licence text and attribution conditions from its linked licence target. Keep the resource metadata dates separate from feature survey dates.
2. Locate metadata-only ArcGIS layer pages for Lisboa public toilets, playgrounds and fire stations. Do not open catalogue Transferir links or query endpoints.
3. For the Lisboa water-elements layer, identify the exact typology values through published schema documentation or metadata-only layer descriptions. Do not infer potability.
4. For trees and ecopoints, document the 28 December 2026 service edit timestamps as service metadata only. Establish whether the publisher exposes feature survey or maintenance dates.
5. Keep every dataset at metadata-review stage until rights, exact resource access, schema, CRS, feature freshness and completeness are separately supported.
