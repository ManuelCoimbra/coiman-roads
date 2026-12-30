# AML Waste and Recycling Category Audit

**Status:** Initial category-led comparison across all 18 AML municipalities. **Research date:** 30 December 2026. **Scope:** Public-space waste containers, selective recycling points, ecocentres, mobile ecocentres, municipal collection and specialist waste streams. This is source discovery, not a complete asset inventory or operational service register.

## 1. Regional result

Official category evidence was identified in all 18 municipalities. Four exact municipal dataset/GIS candidates were identified: Lisboa, Almada, Oeiras and Seixal. This does not mean that every municipality exposes machine-readable or openly reusable location data.

| Code | Municipalities | Evidence |
|---|---|---|
| R | Almada, Lisboa, Oeiras | Exact municipal dataset record identified. Rights, freshness and technical readiness differ. |
| S | Seixal | Public GIS service with dedicated waste layers inspected. Reuse rights and freshness remain unresolved. |
| P | Alcochete, Amadora, Barreiro, Cascais, Loures, Mafra, Montijo, Odivelas, Palmela, Sesimbra, Setúbal, Sintra | Official municipal/operator portal, location finder, service or facility evidence identified, without a verified reusable exact dataset. |
| P/H | Moita, Vila Franca de Xira | Official service evidence plus dated inventory/planning evidence. Historical counts remain tied to source dates. |

Codes follow the [AML Municipal Category Coverage Matrix](aml-municipal-category-coverage-matrix.md). They measure evidence type, not service quality or facility count.

## 2. Regional responsibility model

The AML's [waste-management responsibility table](https://www.aml.pt/iniciativas/gestao-de-residuos-solidos/) identifies three upper-tier systems and separate lower-tier collection entities. Do not treat the treatment operator as the owner of every street container or local collection service.

| Municipalities | Lower-tier collection | Upper-tier treatment |
|---|---|---|
| Alcochete, Almada, Barreiro, Moita, Montijo, Palmela, Seixal, Sesimbra, Setúbal | Respective municipalities | Amarsul |
| Cascais, Mafra, Oeiras, Sintra | EMAC/Cascais, Câmara Municipal de Mafra, Câmara Municipal de Oeiras, SMAS Sintra | Tratolixo |
| Amadora | Câmara Municipal da Amadora | Valorsul |
| Lisboa | Câmara Municipal de Lisboa | Valorsul |
| Loures, Odivelas | SIMAR Loures/Odivelas | Valorsul |
| Vila Franca de Xira | Câmara Municipal de Vila Franca de Xira | Valorsul |

The AML page is dated 17 February 2025. Verify the current responsibility and contractual model before operational use.

### Operator location finders

- [Amarsul installations map](https://www.amarsul.pt/pt/contactos/instalacoes/) lists ecocentres, ecoparks and transfer facilities, with addresses, coordinates and published hours for listed sites.
- [Amarsul selective collection](https://www.amarsul.pt/pt/areas-de-negocio/servicos-recolha-seletiva/recolha-seletiva/) describes the ecopoint location finder and collection system for the nine Península de Setúbal municipalities.
- [Valorsul ecopoint finder](https://www.valorsul.pt/pt/area-de-utilizador/ecopontos/) provides an interactive map for its area, except Lisboa and Vila Franca de Xira. Valorsul directs users to those municipalities for their locations.
- [Tratolixo reception and waste types](https://www.tratolixo.pt/actividade-e-infra-estruturas//recepcao-e-tipologia-de-residuos) describes the four-municipality system. [Tratolixo facilities](https://www.tratolixo.pt/actividade-e-infra-estruturas/infra-estruturas) identifies its ecoparks and ecocentres.

These are public-facing finders and service descriptions. They are not confirmed open bulk datasets or API contracts. No automated extraction or bulk query was performed.

## 3. Exact dataset and GIS candidates

### 3.1 Lisboa — R

[**Ecoponto**](https://dados.cm-lisboa.pt/dataset/ecoponto) is an exact municipal dataset record for selective collection locations. It declares **CC0** and lists a GeoJSON resource. The record reports a metadata update on 18 November 2026 and a bimonthly metadata cadence. Its source is the municipal [Geodados recycling layer](https://geodados-cml.hub.arcgis.com/datasets/CML::amb-reciclagem-1/explore?layer=2).

The CRS field states “WGS84 (WKID: 3857)”. WKID 3857 identifies WGS 84 / Pseudo-Mercator, a projected CRS whose coordinates are in metres. It is distinct from geographic WGS84 / EPSG:4326, but the catalogue wording is not inherently contradictory. The ArcGIS Ecopontos layer metadata confirms spatial reference 102100 (3857), point geometry and GeoJSON support. Its data last-edit timestamp is 28 December 2026; this is a service edit timestamp, not a feature survey date. The separate [GeoJSON resource metadata](https://dados.cm-lisboa.pt/dataset/ecoponto/resource/29e1dcc3-c57b-4f60-bf1a-03c422a549a0) reports unknown data-update and creation dates, no views and an active resource state. A catalogue metadata update does not prove that the underlying locations were surveyed or changed on that date.

### 3.2 Almada — R

The municipal [Gestão Territorial catalogue](https://www.cm-almada.pt/taxonomy/term/10010?page=230) identifies three exact waste-related geographic records, dated 2021: **Centros de receção de resíduos**, **Ecoponto** (paper, glass and batteries) and **Oleões**. WFS and WMS endpoints are listed under the municipal waste GIS service.

The municipal [FAQ](https://www.cm-almada.pt/perguntas-frequentes?page=7) says Amarsul manages recycling ecopoints, while the municipality manages undifferentiated and organic-waste containers. Keep these operational responsibilities separate from dataset ownership.

The exact resource licence, endpoint availability, feature freshness, schemas and CRS remain unresolved.

### 3.3 Oeiras — R

[**Equipamentos de Recolha - Indiferenciado**](https://dados.gov.pt/pt/datasets/indiferenciado/) is an exact municipal dataset record describing public unsorted-waste collection equipment. It declares **CC0**, but the catalogue record was last updated on 27 November 2017. Temporal coverage and update frequency are missing. Treat it as a stale candidate until the current municipal layer and feature set are independently verified.

### 3.4 Seixal — S

The municipal [SERV_GEST_MUNI_INTER ArcGIS service](https://sig.cm-seixal.pt/arcgis/rest/services/SERV_GEST_MUNI_INTER/MapServer/layers) exposes a **Resíduos urbanos** group, layer 690, with dedicated point/polygon layers. The service supports JSON, GeoJSON and PBF and uses EPSG:3763.

| Layer ID | Layer | Metadata |
|---:|---|---|
| 682 | Contentor convencional | Conventional waste containers |
| 683 | Contentor semienterrado | Semi-underground containers |
| 684 | Contentor enterrado | Underground containers |
| 685 | Ecoponto | Recycling-point types include glass+packaging and paper+packaging |
| 686 | Oleão | Description states last update 14 May 2020 |
| 687 | Contentor de roupa usada | Used-clothing containers |
| 688 | Ecoparque | Description states last update 2020 |
| 689 | Ecocentro | Description states last update 2020 |
| 751 | Papeleira | Public litter bins |
| 772 | Centro municipal de higiene urbana | Municipal hygiene facility |

Several feature layers cap responses at 2,000 records. The service metadata does not establish an open licence or redistribution rights. Some layers allow editing at service level; this does not imply CMR permission to modify or reuse data. The stated 2020 dates apply only to the specified layers.

## 4. Municipality-by-municipality findings

- [Priority A findings](aml-waste-and-recycling-priority-a-findings.md): Lisboa, Cascais, Almada, Loures and Seixal.
- [Priority B findings](aml-waste-and-recycling-priority-b-findings.md): Odivelas, Palmela, Mafra, Sintra, Barreiro, Montijo and Alcochete.
- [Priority C findings](aml-waste-and-recycling-priority-c-findings.md): Oeiras, Amadora, Vila Franca de Xira, Sesimbra, Setúbal and Moita.

## 5. Data model requirements

Do not collapse all waste assets into one generic “recycling point”. Distinguish:
- Residual/undifferentiated containers.
- Selective packaging ecopoints, with accepted streams recorded separately.
- Single-stream glass, paper/cardboard or packaging containers.
- Organic/food-waste and garden-waste containers.
- Used cooking-oil containers.
- Batteries, lamps, textiles, electrical/electronic equipment and other specialist collection points.
- Public ecocentres, municipal reception centres, ecoparks and transfer stations.
- Fixed versus mobile collection facilities.
- Door-to-door collection areas, schedules and eligibility.
- Bulky-waste collection by appointment, municipal drop-off or operator collection.
- Construction and demolition waste services, with household limits and authorisation rules.

A physical site can contain several containers and accept several streams. Model the site, collection equipment and accepted material streams as related but distinct entities. Do not count each container as a separate public facility unless the source defines it that way.

Required attributes include source ID, operator, municipality/parish, coordinates and CRS, equipment/site type, accepted streams, public access conditions, opening hours, service calendar, fees/eligibility, fixed/mobile status, operational state, last verification date, source-data date, licence and attribution.

For mobile ecocentres, preserve each stop and its validity dates. A recurring route is not a permanent facility at every historic stop. For door-to-door services, map service coverage and collection calendars separately from physical drop-off points.

## 6. Cross-municipality findings and limits

- All 18 municipalities have official waste/recycling evidence, but only Lisboa, Almada, Oeiras and Seixal have exact dataset/GIS candidates identified in this pass.
- Operator finders improve location discovery. Public visibility does not establish open reuse, bulk export or a stable API.
- Lisboa and Almada expose exact municipal records, but technical or licensing questions remain. Oeiras has a CC0 record with a 2017 metadata date. Seixal exposes detailed layers but no confirmed open licence.
- Moita's PAPERSU provides detailed dated equipment/service counts, but it is a planning document, not a current geospatial inventory.
- Vila Franca de Xira has a current municipal service description and mobile ecocentre schedule. Historical container counts must remain tied to their source dates.
- Amadora has detailed mobile ecocentre location information. It is not a confirmed openly licensed machine-readable dataset.
- Setúbal's municipal climate-action plan describes more than 400 ecopoints and around 50 single-stream container locations, and points users to the SMS ecopoint map. This is a reported service snapshot, not an inspected open dataset.
- Amarsul's profile and selective-collection pages show different headline ecopoint totals. Their scope and reference dates are not reconciled here. Do not use either as a verified AML facility denominator.

### Product suitability

- **Wiki:** sourced descriptions of municipal services, operator responsibilities and facilities, with dates and limitations.
- **Maps:** candidate after coordinates, duplicates, accepted streams, public access, licence, feature date and operating status are verified.
- **Navigation:** only verified public access, opening hours, restrictions and temporary closure information can support destination guidance. Do not imply that a stale point is available or accepts a particular stream.
- **What If?:** service accessibility and coverage analysis requires comparable municipal data, defensible denominators, consistent stream definitions and aligned dates. Current sources do not support regional completeness claims.

## 7. Next verification work

1. Inspect Lisboa's source-layer metadata and reconcile it with the undated GeoJSON resource metadata. Do not open the Transferir link or query features without separate data-access approval.
2. Resolve Almada WFS/WMS licence, current layer names, schemas, CRS and feature dates.
3. Establish whether Oeiras has a current replacement for its 2017 residual-container dataset.
4. Review Seixal layer metadata, update dates and exact reuse terms before any acquisition or publication proposal.
5. Check whether operator finders expose documented public APIs or downloadable data and record their terms. Do not scrape or bulk query interactive maps.
6. Verify current schedules, access restrictions and accepted material types for mobile ecocentres and fixed reception facilities.
7. Compare municipal PAPERSU baselines and targets only after aligning reference years, material streams and counting units.

## 8. Approval boundary

This audit authorises documentation and public-source research within applicable access terms. It does not authorise dataset downloads, bulk extraction, automated harvesting, imports, caching, transformations, provider contact, credentials, API integration, redistribution, publication or production use. Those activities require separate approval and technical gates. No dataset was downloaded, bulk queried, imported, cached, transformed or published during this audit.
