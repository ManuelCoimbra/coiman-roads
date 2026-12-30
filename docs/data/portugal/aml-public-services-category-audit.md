# AML Public Services Category Audit

**Checked:** 30 December 2026  
**Scope:** Public-facing municipal and community services across all 18 AML municipalities.  
**Status:** Public-source research and review of existing municipal GIS metadata only. No datasets were downloaded, imported, cached, transformed or tested in a CMR application.

## 1. Purpose and category boundaries

This audit compares public-facing services across the same 18 municipalities. It covers:
- Public libraries and library branches, including intermunicipal catalogue and borrowing networks.
- Municipal service counters, citizen-service centres, municipal one-stop shops and mobile citizen-service units.
- Public-facing municipal administration and citizen-information facilities.
- Social-support and community-service facilities.
- Public cultural and civic facilities where they function as service destinations.
- Public health facilities as a separately classified service subtype, where a source record exists.

Keep the following separate:
- Emergency response, police, fire and safety facilities remain in the emergency and safety category.
- Playgrounds, sports and recreation facilities remain in play and recreation.
- Schools and education campuses are not automatically public service counters. Record them only where the dataset's stated scope requires an education-service category.
- Postal establishments remain in postal services.
- Private clinics, private social providers, commercial venues and facilities with restricted access must not be presented as public services without a clear ownership/provider and access classification.
- A public-facing office location does not establish that every service is available there. Counter, provider, appointment and opening-hour details can differ within one building.

Evidence codes follow the [AML Municipal Category Coverage Matrix](aml-municipal-category-coverage-matrix.md):
- **R:** exact dataset record identified.
- **S:** public GIS service or relevant map layer identified or inspected.
- **P:** official portal, directory or municipal source describes the category, but no exact reusable dataset/layer was established.
- **H:** historical, planning or secondary evidence.
- **—:** no category-specific evidence recorded. This does not prove absence.

## 2. Regional public-library network

### 2.1 Rede de Bibliotecas Públicas da AML

The [Rede de Bibliotecas Públicas da Área Metropolitana de Lisboa](https://www.aml.pt/iniciativas/rede-de-bibliotecas-publicas-da-aml/) was created on 26 June 2024 and brings together public libraries from all 18 AML municipalities. The network has common procedures for library operation, user management and borrowing.

A central catalogue aggregator allows users to search holdings across all 18 municipalities and then request the item from the library that holds it. This is a strong regional discovery and service-integration source.

The AML's 2026 project information reports 512 PRR-funded computers made available to library users in 16 municipalities. The network itself covers all 18 municipalities. Do not infer that each municipality received the same number of computers or that all branches have identical facilities.

The [AML January 2026 announcement](https://www.aml.pt/?p=11423) describes the integrated catalogue and the investment programme. The [June 2026 second-anniversary update](https://www.aml.pt/noticias/rede-de-bibliotecas-aml-celebra-2o-aniversario/) confirms that the catalogue aggregator is implemented and that the 512 computers are available in libraries across 16 municipalities.

### 2.2 National discovery and digital-library services

- The [DGLAB RNBP directory](https://bibliotecas.dglab.gov.pt/pt/Bibliotecas/Bibliotecas/Paginas/default.aspx) provides a searchable directory, map and Excel/PDF lists. The directory describes 207 libraries in the RNBP; this count is not the same as the number of municipal branches across AML.
- The [gov.pt RNBP service](https://www.gov.pt/servicos/consultar-a-rede-nacional-de-bibliotecas-publicas), updated 19 October 2026, allows searches by library name, type, municipality and district and returns location and contact information.
- [BiblioLED](https://www.biblioled.gov.pt/find_library) identifies the AML network and all 18 member municipalities. It provides a digital-book and audiobook lending route through participating public libraries.

These services establish useful discovery and digital access routes. They do not by themselves establish a complete, current, geocoded branch inventory, exact opening hours, accessible entrances, current occupancy, public Wi-Fi availability or reuse rights for catalogue metadata.

## 3. Municipality-by-municipality comparison

| Municipality | Evidence | Public-service evidence | Main limitation |
|---|---|---|---|
| Alcochete | P | Member of the AML public-library network. The municipal contacts directory identifies the municipal library, culture and social-development divisions and their contacts. | A dedicated central-government Espaço Cidadão location was not independently confirmed on the canonical municipal website in this pass. A preview-host page is not treated as proof of a live service. |
| Almada | P | AML library network and the official [Espaço Cidadão de Almada](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-de-almada). A second location is listed in Cacilhas. | The government directory is a location/service listing, not a complete geospatial inventory of municipal counters or library branches. |
| Amadora | P | AML library network and official [Espaço Cidadão da Amadora](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-da-amadora). A further location is listed in Mina de Água. | Service counters and appointment requirements differ. No complete public-service asset dataset was established. |
| Barreiro | P | AML library network and [Loja de Cidadão do Barreiro](https://www.gov.pt/locais-de-atendimento/loja-de-cidadao-do-barreiro), with municipal, tax, registry, transport and Espaço Cidadão counters. | The building contains several providers with different counter hours and service conditions. |
| Cascais | R | AML library network and [Loja de Cidadão de Cascais](https://www.gov.pt/locais-de-atendimento/loja-de-cidadao-de-cascais). Exact municipal [Equipamentos Saúde](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentosaude) dataset record provides multiple geospatial formats and declares WGS84 and CC BY 4.0 through its linked licence entry. Its GeoJSON resource updated 30 December 2026 (17.2 KiB); datastore inactive. | Resource update is not a feature survey date. Health records may mix provider types and ownership. Completeness and operational status remain unknown; dataset-specific attribution wording needs confirmation. |
| Lisboa | P | AML library network and several gov.pt Loja/Espaço Cidadão locations, including [Saldanha](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-da-loja-de-cidadao-do-saldanha), Laranjeiras and Estrela. | The examples are not a full inventory of municipal and central-government counters. |
| Loures | S | AML library network, [Espaço Cidadão de Loures](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-de-loures-loureshopping) and the municipal public-equipment GIS service. The earlier Priority A audit identifies administration, social support, culture/leisure, education, health and other facility layers. | Exact service-layer identifiers, feature dates and reuse terms remain unresolved. The LoureShopping counter is one locality-specific location. |
| Mafra | P | AML library network and Loja de Cidadão in Mafra. gov.pt also lists Espaço Cidadão locations in Malveira, Ericeira and Encarnação. | The locations provide different services and hours. No complete municipality-wide spatial inventory was identified. |
| Moita | P | AML library network and [Espaço Cidadão da Moita](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-da-moita). | The directory records service-specific hours, including earlier closing for payment services. No complete municipal counter inventory was established. |
| Montijo | P | AML library network and [Espaço Cidadão de Canha](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-de-canha). | This is a locality-specific service point. A full municipal counter and mobile-service inventory was not established. |
| Odivelas | S | AML library network, [Loja de Cidadão de Odivelas](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-da-loja-de-cidadao-de-odivelas) and municipal public map services with collective-equipment categories. | Exact public-service layer schema, feature dates and reuse rights remain unresolved. Counter schedules and services vary. |
| Oeiras | R | AML library network and [Espaço Cidadão de Oeiras Parque](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-de-oeiras-parque). Exact [Equipamentos de Utilização Coletiva: Saúde](https://dados.gov.pt/pt/datasets/equipamentos-utilizacao-coletiva-saude) catalogue record covers hospital care, primary care, pharmacies and other health facilities and declares CC BY 4.0. | The catalogue has no populated resource distributions, temporal coverage or update frequency. Metadata quality is 56%. The dataset does not establish current operation or public ownership for every facility. |
| Palmela | P | AML library network, [Loja de Cidadão do Pinhal Novo](https://www.gov.pt/locais-de-atendimento/loja-de-cidadao-do-pinhal-novo) and the [Loja de Cidadão Móvel](https://www.gov.pt/noticias/nova-loja-de-cidadao-movel-reforca-oferta-de-servicos-publicos-em-palmela). The mobile unit serves all parishes with a variable route and schedule. | Mobile locations are time-dependent. A fixed point cannot represent the complete route or timetable. |
| Seixal | S | AML library network, [Loja de Cidadão do Seixal](https://www.gov.pt/locais-de-atendimento/loja-de-cidadao-do-seixal), municipal Loja do Munícipe branches and the municipal GIS service. Local shops provide water, urban hygiene, education, housing and library-related services. | Branch service portfolios and hours differ. GIS layer dates and reuse rights remain unresolved. |
| Sesimbra | P | AML library network and Espaço Cidadão locations in [Alfarim](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-de-alfarim) and Cotovia. | These are locality-specific service points, not a complete municipal inventory. |
| Setúbal | P | AML library network and [Loja de Cidadão de Setúbal](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-da-loja-de-cidadao-de-setubal), with multiple public counters. | Counter-specific hours and service restrictions differ. The government directory does not establish all municipal service locations. |
| Sintra | P | AML library network and [Espaço Cidadão de Sintra](https://www.gov.pt/locais-de-atendimento/espaco-cidadao-de-sintra) at the municipal building in Portela de Sintra. | One confirmed location does not establish complete coverage across the municipality's parishes. |
| Vila Franca de Xira | P | AML library network and the municipal [Atendimento ao Público](https://www.cm-vfxira.pt/loja-do-municipe) directory. It lists the main Loja do Munícipe, Póvoa de Santa Iria, Alverca and other citizen-service points. | Service portfolios and schedules differ by counter. The directory is not a verified machine-readable facility inventory. |

## 4. Exact dataset and GIS findings

### 4.1 Cascais health facilities

The [Equipamentos Saúde](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentosaude) record identifies Câmara Municipal de Cascais as publisher and GeoCascais as the source. It declares Creative Commons Attribution and WGS84 (EPSG:4326), with GeoPackage, Shapefile, DXF, KML, CSV, JSON and GeoJSON resources.

The GeoJSON resource reports a 30 December 2026 update (17.2 KiB), but its datastore is inactive. The linked licence entry identifies CC BY 4.0 for data. The resource timestamp is not a feature survey date. The record establishes an exact dataset, not that every feature is public, operational or complete. Preserve provider/ownership and facility-type fields if the dataset is ever separately approved for acquisition.

### 4.2 Oeiras health facilities

The [Equipamentos de Utilização Coletiva: Saúde](https://dados.gov.pt/pt/datasets/equipamentos-utilizacao-coletiva-saude) record describes hospital care, primary care, pharmacies and other health facilities. It declares CC BY 4.0 and was updated in the catalogue on 29 July 2026. Its metadata quality is 56%; resource distributions, temporal coverage and update frequency are missing.

The catalogue update date is not a feature-survey date. No downloadable resource was established in this review. Do not classify all listed facilities as public providers without inspecting ownership and provider attributes.

### 4.3 Municipal GIS leads

- **Loures:** the Priority A audit identifies municipal public-equipment layers for administration, social support, culture/leisure, education, health and other facilities. The service uses EPSG:3763 and supports JSON, GeoJSON and PBF queries. No reuse licence was established.
- **Odivelas:** the Priority B audit identifies public map services and collective-equipment categories. The precise service layer, schema, feature date and reuse terms for public-facing services remain to be established.
- **Seixal:** the Priority A audit identifies municipal service and public-facility layers. Layer-specific classifications, feature dates and reuse rights remain unresolved.

A GIS service or query format is evidence of technical discoverability. It does not authorise bulk extraction, caching, transformation, redistribution or production use.

## 5. Coverage and data-readiness findings

- All 18 municipalities are represented in the AML public-library network.
- The AML integrated catalogue provides a shared discovery route across all 18 municipal library systems.
- 512 PRR-funded user computers are reported across libraries in 16 municipalities. This does not establish equal provision or branch-level availability.
- Official gov.pt records identify at least one Loja/Espaço Cidadão or related public counter in 17 municipalities. Alcochete has official municipal contacts for its library, culture and social-development services, but a dedicated central-government citizen-service point was not confirmed on the canonical municipal website in this pass.
- Palmela's mobile Loja de Cidadão must be modelled as a route with dated stops and service windows, not as a single permanent point.
- Exact health-facility dataset records were identified for Cascais and Oeiras. Their licence and metadata quality differ, and neither record proves public ownership, current operation or completeness.
- Municipal GIS service leads exist in Loures, Odivelas and Seixal. Layer-level metadata and reuse rights remain unresolved.
- No common denominator exists for municipal service counters, library branches, social-support offices or other public-service facilities.
- The current evidence does not support a ranking of municipal service provision or an assertion that one municipality has better access.

## 6. Product interpretation

Public-service locations can support CMR Wiki and CMR Maps after facility identity, public access, provider, source rights and freshness are verified. Store the service provider separately from the building and the counter. One building may contain several counters with different opening hours and eligibility rules.

Navigation must not infer that every mapped building has a public entrance, step-free access, walk-in service or current opening hours. Mobile service units require valid stop locations and date-specific schedules.

What If? may use validated service locations for non-operational accessibility and distribution scenarios. Such analysis requires comparable service definitions, population denominators, travel-network assumptions and service-capacity evidence. A point inventory alone cannot establish service adequacy.

## 7. Next research actions

1. **Alcochete:** confirm whether the municipal Espaço Cidadão described on the preview website is active on the canonical municipal site. Do not use the preview page as an operational source.
2. **Libraries:** reconcile the AML network's branch characterisation with the DGLAB RNBP directory. Establish branch-level identifiers, addresses, coordinates, opening hours, accessibility and mobile-library stops where available.
3. **AML catalogue:** document the aggregator's public URL, search behaviour, stable identifiers and access terms. Do not assume it exposes a public API or reusable catalogue export.
4. **Palmela:** inspect the current mobile Loja de Cidadão route, dated stops and service windows from official sources. Preserve timetable validity periods.
5. **Loures, Odivelas and Seixal:** identify exact public-service GIS layer IDs, fields, feature dates, ownership classifications, public access status and reuse terms from public metadata only.
6. **Cascais and Oeiras:** resolve the health datasets' resource distributions, provider classifications, data dates and licence details. Distinguish public, private and mixed-provider facilities.
7. Continue a balanced municipal check for social-support centres, citizen-service branches and cultural/civic service venues, rather than treating library coverage as proof of complete public-service coverage.

## 8. Approval boundary

This audit covers public portals, published catalogue records, official service directories, municipal pages and existing documented GIS metadata. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformations, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

A public directory does not establish permission to reuse its contents. A mapped service point does not prove current operation, walk-in availability, accessibility or eligibility. Follow the [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md) before any separately approved data operation or implementation.
