# AML Resource Metadata Verification, 30 December 2026

**Scope:** First resource-level metadata checks for the highest-priority AML candidates. This report supports the [cross-category source-readiness backlog](aml-cross-category-source-readiness-backlog.md).

## Resource-level metadata results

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

The metadata-only [Geocortex layer page](https://websig.cm-lisboa.pt/MuniSIG/REST/sites/BCK_LisboaInterativa_22Set26/map/mapservices/24/layers/21) identifies a point layer named **Instalações Sanitárias**, under map service `WS_EquipamentoPrivado`, layer 21. The service name and owner field make public/private ownership and access semantics an explicit unresolved issue; do not assume every record is a public facility. It exposes `COD_SIG`, `MORADA`, `FREGUESIA`, `PROPRIETARIO`, `ESTADO_CONSERVACAO` and `SE_ANNO_CAD_DATA`; the page marks it queryable and copyable. It does not publish the source service CRS or a layer edit timestamp. The metadata page links to the same Geodados dataset page, but the exact relationship between this configured map layer and the catalogue GeoJSON resource still needs confirmation.

The automatic-toilet dataset is separate. Its [ArcGIS layer 1 metadata](https://services.arcgis.com/1dSrzEWVQn5kHHyK/ArcGIS/rest/services/Equipamentos_EspacoPublico/FeatureServer/1) identifies **Instalação Sanitárias Automáticas**, point geometry, spatial reference 102100 (3857), GeoJSON support, a 2,000-record limit, GlobalID, and fields `COD_SIG`, `IDTIPO`, `MORADA` and `DESIGNACAO`. Its data and schema last-edit timestamps are 21 September 2026. This is stronger service-freshness evidence than the 2016 catalogue resource metadata, but it does not establish feature survey dates, completeness, access hours or operational status.

**Assessment:** both records declare CC0 at catalogue level. The general sanitary layer has useful schema and condition/ownership fields, but its CRS, edit date and exact resource linkage remain Unknown. The automatic-toilet layer has confirmed point geometry, EPSG:3857 and a 21 September 2026 service edit; feature freshness, completeness and current operation remain Unknown. No feature queries or downloads were made during this follow-up.

### Lisboa trees and water features

The [Arvoredo record](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo) and [Elementos de Água record](https://dados.cm-lisboa.pt/dataset/elementos-de-agua) each declare CC0 and list GeoJSON. The separate [Arvoredo resource metadata](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo/resource/268a877d-6d9b-4868-82d5-55e17b324f04) reports data last updated unknown, metadata last updated 14 September 2016, datastore inactive, source-file completeness unconfirmed and views available. The [Elementos de Água resource metadata](https://dados.cm-lisboa.pt/dataset/elementos-de-agua/resource/2daf5d1f-76d7-48cd-9c1d-47b8e69e4866) has the same unknown data-update date, 14 September 2016 metadata date, inactive datastore and unconfirmed source-file completeness. Both records point to the [`Ambiente_DMEVAE` ArcGIS FeatureServer](https://services.arcgis.com/1dSrzEWVQn5kHHyK/arcgis/rest/services/Ambiente_DMEVAE/FeatureServer).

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

The [Parques Infantis catalogue record](https://dados.cm-lisboa.pt/pt_PT/dataset/parques-infantis) declares CC0 and lists GeoJSON. Its separate [resource metadata](https://dados.cm-lisboa.pt/dataset/parques-infantis/resource/74208cbf-873b-492b-81e6-b373b63db1b3) remains stale: data-update date unknown, metadata date 6 June 2016, datastore inactive and source-file completeness unconfirmed. The catalogue reports a bimonthly metadata update on 18 November 2026 and WKID 3857.

Two metadata-only service descriptions now add schema evidence:
- [MapaBase_WGS84 MapServer layer 13](https://gisbase.cm-lisboa.pt/arcgis/rest/services/MapaBase_WGS84/MapServer/13), named **Parques Infantis**, is point geometry in 102100 (3857), supports GeoJSON and has a 1,000-record limit. Fields include `COD_SIG`, `IDTIPO`, `MORADA`, `DESIGNACAO`, `DTM_ADD`, `DTM_UPD`, `GESTAO` and `SERVICO_CML`. The page does not expose a service-level last-edit timestamp or the values of the per-record date fields.
- [Geocortex map layer 32](https://websig.cm-lisboa.pt/MuniSIG/REST/sites/BCK_LisboaInterativa_22Set26/map/mapservices/17/layers/32) is also named **Parques Infantis**, point geometry, with `COD_SIG`, `MORADA`, `DESIGNACAO` and `SE_ANNO_CAD_DATA`. Its metadata links to the Geodados Parques Infantis record. It is a second publication/configuration; its exact relationship to MapServer layer 13 and the catalogue GeoJSON resource is not established.

The [Bombeiros catalogue record](https://dados.cm-lisboa.pt/dataset/bombeiros) declares CC0, lists GeoJSON and reports a 17 November 2026 catalogue update. The [POISocorro layer 1 metadata](https://services.arcgis.com/1dSrzEWVQn5kHHyK/ArcGIS/rest/services/POISocorro/FeatureServer/1) identifies **Bombeiros**, point geometry in 102100 (3857), GeoJSON support, a 1,000-record limit and fields `COD_SIG`, `CODIGO`, `NOME`, `MORADA`, `FREGUESIA`, `TELEFONES`, `CODIGO_POS` and `TIPO`. Its data and schema last-edit timestamps are 30 October 2026. The service copyright text is CMLisboa 2026. The service edit date is not a station survey date or proof of current operation.

**Assessment:** playground rights are declared CC0; source metadata is materially better than the old resource page but exact resource linkage, feature dates, completeness, accessibility and operational condition remain Unknown. Fire-station rights are declared CC0, with point geometry, EPSG:3857, schema and a 30 October 2026 service edit confirmed. Completeness, feature survey date and current public-facing status remain Unknown. Public station locations do not establish staffing, vehicle deployment or response readiness. No feature queries or downloads were made during this follow-up.

### Data-access incident and boundary

Following catalogue `Transferir` links for Lisboa public toilets, playgrounds, ecopoints and fire stations caused the browser retrieval to request each linked full GeoJSON feature collection. This was unintended. No response was saved as a local file, imported, transformed, cached or used in a CMR application. No additional feature queries were made after identifying this behaviour. Further verification must use metadata-only pages unless a separately approved technical test explicitly authorises feature access.

### Updated next steps

1. Confirm the dataset-specific Cascais attribution wording and any additional conditions. Keep resource metadata dates separate from feature survey dates.
2. Prepare a bounded synthetic-fixture validation for the Lisboa toilet, playground and fire schemas. Exact service-to-catalogue linkage and feature-level dates remain unresolved; no live feature access is included.
3. For the Lisboa water-elements layer, identify the exact typology values through published schema documentation or metadata-only layer descriptions. Do not infer potability.
4. For trees and ecopoints, document the 28 December 2026 service edit timestamps as service metadata only. Establish whether the publisher exposes feature survey or maintenance dates.
5. Keep every dataset at metadata-review stage until rights, exact resource access, schema, CRS, feature freshness and completeness are separately supported. The separate synthetic validation proposal does not approve real-data acquisition or implementation.

## Priority 2: Cascais and Oeiras

### Cascais defibrillators

The [Desfibrilhador dataset](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-desfibrilhador) declares WGS84 / EPSG:4326 and Creative Commons Attribution. Its linked Open Definition CC-BY entry identifies CC BY 4.0 for data. The [GeoJSON resource metadata](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-desfibrilhador/resource/073e2257-3bb8-4065-a503-a901dff66295) reports:
- Resource ID `073e2257-3bb8-4065-a503-a901dff66295`.
- Data and metadata last updated 30 December 2026.
- Created 9 March 2026; GeoJSON size 20.8 KiB.
- Resource state active, datastore inactive, views available.

**Assessment:** rights Partial because dataset-specific attribution wording remains unclear; resource metadata Partial; feature survey date, completeness and current operational state Unknown. Keep the municipal distinction between installed devices, awaiting licensing and planned devices. The resource timestamp does not establish when each device was verified.

### Cascais sports facilities

The [Equipamentos Desportivos dataset](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentodesportivo) declares WGS84 / EPSG:4326 and Creative Commons Attribution. Its linked Open Definition CC-BY entry identifies CC BY 4.0 for data. The [GeoJSON resource metadata](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentodesportivo/resource/de595b77-b9b3-45d7-abd5-cf1a0ab98439) reports:
- Resource ID `de595b77-b9b3-45d7-abd5-cf1a0ab98439`.
- Data and metadata last updated 23 December 2026.
- Created 9 March 2026; GeoJSON size 184 KiB.
- Resource state active, datastore inactive, views available.

**Assessment:** rights Partial pending dataset-specific attribution; resource metadata Partial; feature survey date, schema-level facility classification, public access and completeness remain Unknown. Sports facilities are not a playground inventory. The resource timestamp is not a feature survey date.

### Cascais health facilities

The [Equipamentos Saúde dataset](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentosaude) declares WGS84 / EPSG:4326 and Creative Commons Attribution. Its linked Open Definition CC-BY entry identifies CC BY 4.0 for data. The [GeoJSON resource metadata](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentosaude/resource/1f32f448-7ea4-4d16-a64b-9e4eb4fffa12) reports:
- Resource ID `1f32f448-7ea4-4d16-a64b-9e4eb4fffa12`.
- Data and metadata last updated 30 December 2026.
- Created 9 March 2026; GeoJSON size 17.2 KiB.
- Resource state active, datastore inactive, views available.

**Assessment:** rights Partial pending dataset-specific attribution; resource metadata Partial; provider ownership, feature survey date, completeness and current operation remain Unknown. Preserve public/private provider distinctions. The resource timestamp is not a feature survey date.

All three Cascais resource pages have the same pattern: an active resource record with a recent update timestamp, an inactive datastore and a preview. This does not prove that the linked file is complete, current at feature level or suitable for ingestion. No resource was downloaded.

### Oeiras catalogue-only records

The following Oeiras records declare CC BY 4.0, but their catalogue pages report no resource distributions, temporal coverage or update frequency:

| Dataset | Catalogue update | Metadata quality | Remaining limitation |
|---|---:|---:|---|
| [Equipamentos de Utilização Coletiva: Espaços Verdes e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-espacos-verdes-e-recreio) | 29 July 2026 | 56% | No direct resource distribution or temporal coverage. Broad categories include parks, gardens, recreation and play assets. |
| [Equipamentos de Jogo e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio) | 29 July 2026 | 44% | Description, resource distribution, temporal coverage and update frequency are missing. |
| [Equipamentos de Utilização Coletiva: Saúde](https://dados.gov.pt/pt/datasets/equipamentos-utilizacao-colectiva-saude) | 29 July 2026 | 56% | Resource distribution, temporal coverage and update frequency are missing. Categories include hospital care, primary care, pharmacies and other facilities; ownership is not established by the catalogue. |
| [Espaços Verdes: Parques e Jardins](https://dados.gov.pt/pt/datasets/espacos-verdes-parques-e-jardins) | 19 October 2026 | 56% | No resource distribution, temporal coverage or update frequency. Description cites the PDM 2015 green-structure plan and additional boundaries based on current orthophotos and topographic cartography from 2016, homologated in 2018. This is park/garden polygon evidence, not an individual tree inventory. |

**Assessment:** declared CC BY 4.0 licences are useful rights evidence, but missing resource distributions prevent exact-resource verification. Catalogue update dates and cartographic source dates do not establish feature freshness. Keep these records at discovery or metadata-review stage. Do not treat catalogue downloads, views or record counts as proof that a reusable file exists.

