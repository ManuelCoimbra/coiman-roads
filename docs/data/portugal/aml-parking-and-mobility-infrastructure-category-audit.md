# AML Parking and Mobility Infrastructure Category Audit

**Status:** Category-led regional source audit, checked 30 December 2026. This is a research record, not a complete parking inventory, live availability service, accessibility certification or permission to acquire or reuse data.

## 1. Scope and category definitions

Compare parking and mobility infrastructure across all 18 AML municipalities. Keep these distinct categories separate:

1. Public car parks, park-and-ride facilities and on-street parking.
2. Regulated parking zones, tariffs, payment rules and operating hours.
3. Accessible parking bays, including dimensions, access aisles, signage and restrictions.
4. Bicycle parking, including stands, secure lockers, capacity and access control.
5. Shared bicycle and scooter docks, which are distinct from parking for privately owned bicycles.
6. Taxi ranks and taxi waiting areas, which are not live taxi availability.
7. Public-transport interchanges and pedestrian/cycling connections between modes.
8. Motorcycle, heavy-vehicle, loading and other specialist parking where a distinct public use case exists.

A parking polygon does not establish individual bay locations or current vacancy. A mapped car park does not establish opening hours, access restrictions, height limits, fees, capacity or whether it is full. A planned facility must never be shown as operational.

## 2. Strongest AML-wide source: TML Estacionamento amL

The national open-data catalogue lists [Estacionamento amL](https://dados.gov.pt/pt/datasets/estacionamento-aml), published by Transportes Metropolitanos de Lisboa (TML), under **CC BY 4.0**. Its record was updated on 23 November 2026.

The description says the information was supplied directly by all 18 AML municipalities and harmonised by TML for the Plano Metropolitano de Mobilidade Urbana Sustentável (PMMUS). It describes a polygon layer representing municipal areas and attributes relating to parking capacity and type.

**Important metadata inconsistency:** the same record says the visual classification distinguishes municipalities by the number of taxi licences, while other passages describe parking spaces and capacity. The metadata does not document the data fields or update frequency. The exact resource schema, source snapshot, meaning of the taxi-licence reference and relationship between parking and taxi attributes must be resolved before treating this as a reliable parking dataset. The record's CC BY 4.0 declaration applies to the dataset record; inspect the exact resource and attribution before reuse.

This is a valuable regional discovery and comparison source, not a verified point or polygon inventory of individual parking facilities.

Source: [TML Estacionamento amL, dados.gov.pt](https://dados.gov.pt/pt/datasets/estacionamento-aml).

## 3. Metropolitan bicycle-parking programme

On 2 July 2026, TML announced public tender CPI02/2026 for a network of **57 secure Bicicletários navegante®** at public-transport interfaces. The announced base price was €1.36 million. The facilities are planned as modular, access-controlled structures for privately owned bicycles, with a common regional access system and free use for valid navegante® pass holders.

TML says the first phase covers all 18 municipalities and selected locations from an assessment of 263 PMMUS interfaces. The published distribution is:

| Municipality | Planned facilities |
|---|---:|
| Lisboa | 15 |
| Sintra | 6 |
| Cascais | 5 |
| Oeiras | 5 |
| Odivelas | 4 |
| Almada | 3 |
| Amadora | 2 |
| Barreiro | 2 |
| Mafra | 2 |
| Moita | 2 |
| Palmela | 2 |
| Seixal | 2 |
| Vila Franca de Xira | 2 |
| Alcochete | 1 |
| Loures | 1 |
| Montijo | 1 |
| Sesimbra | 1 |
| Setúbal | 1 |
| **Total** | **57** |

These are tender programme quantities, not evidence that the facilities have been installed, opened or commissioned. The tender announcement does not provide the final stop-level location list, individual capacity, opening hours, access-control implementation, operational feed or completion schedule. Do not mark any of the 57 facilities as operational without a later official completion and service source.

Source: [TML, 57 Bicicletários navegante® tender announcement, 2 July 2026](https://www.tmlmobilidade.pt/comunicacao/noticias/tml-lanca-concurso-publico-para-criar-rede-metropolitana-de-57-bicicletarios-navegante/).

## 4. Verified municipal dataset discoveries

### Cascais

- [Estacionamento](https://dados.gov.pt/pt/datasets/geocascais-estacionamento): municipal geographic parking data from GeoCascais, declared WGS84 / EPSG:4326 and CC BY 4.0. The catalogue record was updated 29 December 2026. Its metadata does not provide the resource distributions, temporal coverage or update frequency. It is not yet possible to establish whether it represents every car park, on-street bay, accessible bay or only selected parking features.
- [Zonas de Parqueamento Tarifado](https://dados.gov.pt/pt/datasets/zonas-de-parqueamento-tarifado-1/): paid-parking zones by category and charging hours, declared CC0, catalogue updated 19 August 2026. Inspect resource geometry, tariff validity dates and current status before operational use.
- Five secure TML bicycle lockers are planned for Cascais. This is a separate programme from the municipal parking datasets.

### Oeiras

- [Docas de estacionamento de bicicletas](https://dados.gov.pt/pt/datasets/espaco-publico-docas-de-estacionamento-de-bicicletas): bicycle-dock locations and number of spaces, declared CC BY 4.0, catalogue updated 29 July 2026. Feature dates, resource distributions, update frequency and present operational status are not supplied in the national metadata.
- [Parquímetros](https://dados.gov.pt/pt/datasets/mobilidade-parquimetros): parking meters and associated tariffs, declared CC BY 4.0, catalogue updated 29 July 2026. It is not a live payment or vacancy service.
- Oeiras records also identify CP stations, taxi ranks and bicycle parking. The taxi-rank record describes rank locations and capacity attributes, not current taxi availability.
- Five secure TML bicycle lockers are planned for Oeiras.

### Lisboa and EMEL

The national catalogue identifies several distinct datasets:
- [Áreas reguladas de estacionamento na via pública](https://dados.gov.pt/pt/datasets/parkingzone): regulated on-street parking polygons, tariffs, parking types and charged hours. The catalogue declares Creative Commons Attribution Share-Alike; confirm the exact licence version and attribution before reuse.
- [Estatísticas do número de lugares, por freguesia e por tipologia](https://dados.gov.pt/en/datasets/estatisticas-do-numero-de-lugares-por-freguesia-e-por-tipologia-de-lugar): counts of spaces in ZEDL and ZAAC by parish and type, declared CC BY 4.0.
- [Lugares de estacionamento na via pública para residentes ou público em geral](https://dados.gov.pt/en/datasets/lugares-de-estacionamento-na-via-publica-para-residentes-ou-publico-em-geral): location, type, orientation, hours, zone, tariff and payment method for EMEL-regulated spaces, declared CC BY 4.0. Catalogue record updated 14 May 2025.
- [Estacionamento para velocípedes](https://dados.gov.pt/pt/datasets/estacionamento-para-velocipedes): locations of short-, medium- and long-duration bicycle parking areas. The catalogue search index identifies the record, but its exact resource endpoint, licence, feature date and current completeness still need individual verification.
- EMEL also publishes historical on-street parking records for 2014–2020 and historical car-park occupancy for 2020–2022. These are historical datasets, not current availability feeds.
- Fifteen secure TML bicycle lockers are planned for Lisboa.

Source discovery index: [dados.gov.pt parking datasets](https://dados.gov.pt/pt/datasets/?tag=estacionamento).

## 5. Public-transport interfaces and taxi integration

TML's February 2025 accessibility diagnostic maps pedestrian connections between modes at 24 selected interfaces. Its interface analysis includes all public transport modes present, including taxi ranks, and car parks formally associated with or immediately near the interfaces.

The TML 2019 PAMUS/PMMUS planning material identifies 263 interfaces for the broader metropolitan programme. The 24-interface accessibility study and 263-interface planning inventory are different scopes and must not be conflated.

The 2019 PAMUS describes uneven park-and-ride provision, including a lack of long-duration parking at examples such as Moita, São Pedro do Estoril and the Setúbal terminal. This is dated strategic evidence, not proof of present-day capacity or operating status.

Sources:
- [TML accessibility diagnostic A3, February 2025](https://www.tmlmobilidade.pt/wp-content/uploads/2025/04/PETPCD_REL_A3_v04-1.pdf).
- [TML PAMUS AML, August 2019](https://www.tmlmobilidade.pt/wp-content/uploads/2022/02/PAMUS-AML_VERSAO_AGOSTO_2019.pdf).

## 6. Municipality-by-municipality evidence register

The TML secure bicycle-parking programme supplies a comparable planned count for all 18 municipalities. The counts below are not operational assets. Additional municipal evidence is recorded only where an exact source was identified in this audit or an earlier municipal dataset audit.

| Municipality | TML planned secure bicycle lockers | Additional evidence identified | Main unresolved issue |
|---|---:|---|---|
| Alcochete | 1 | TML regional programme. | Exact local car-park, accessible-bay, taxi-rank and cycle-parking inventories not verified. |
| Almada | 3 | Earlier municipal source audit identified a public-parking dataset and municipal GIS services. | The parking record's resource-level reuse rights, feature date, schema and current completeness remain unresolved. |
| Amadora | 2 | TML regional programme. | No exact reusable city-wide parking or accessible-bay dataset established in this category pass. |
| Barreiro | 2 | TML regional programme; dated strategic evidence about parking near transport interfaces. | Current park-and-ride capacity and municipal asset dataset not verified. |
| Cascais | 5 | Exact geographic parking and paid-parking-zone dataset records. | Resource endpoints, feature freshness, asset coverage and operational availability. |
| Lisboa | 15 | EMEL regulated-zone, space, statistics and historical occupancy records; municipal bicycle-parking dataset record. | Separate current from historical datasets; verify each resource, licence, feature dates and vacancy feed. |
| Loures | 1 | TML regional programme. | Exact reusable parking and accessible-bay inventories not verified. |
| Mafra | 2 | TML regional programme. | Exact reusable parking and accessible-bay inventories not verified. |
| Moita | 2 | Dated regional planning evidence identifies historic park-and-ride gaps near an interface. | Current capacity and any completed later improvements require verification. |
| Montijo | 1 | Earlier municipal GIS discovery identified public road/mobility services. | Exact parking layer, licence, feature dates and live capacity not verified. |
| Odivelas | 4 | Earlier municipal GIS discovery identified a public layer group including parking/utilities. | Exact parking layer metadata, licence and current feature coverage not verified. |
| Oeiras | 5 | Exact bicycle-dock, parking-meter and taxi-rank dataset records; CP station locations. | Feature dates, resource endpoints, operational status and taxi availability semantics. |
| Palmela | 2 | Earlier public road/mobility GIS discovery. | Exact parking resources and rights need verification; distinguish taxi ranks and shelters from car parking. |
| Seixal | 2 | TML regional programme. | No exact reusable car-park or accessible-bay dataset established in this category pass. |
| Sesimbra | 1 | TML regional programme. | Exact reusable parking and accessible-bay inventories not verified. |
| Setúbal | 1 | Setúbal transport interchange includes rail and bus services, underground car parking and bicycle facilities. | Current access, capacity, fees, occupancy and public-data rights are not established by the project announcement. |
| Sintra | 6 | Earlier municipal GIS discovery and TML regional programme. | Exact parking dataset, accessible-bay coverage and current availability remain unverified. |
| Vila Franca de Xira | 2 | TML regional programme. | Exact reusable parking and accessible-bay inventories not verified. |

### Regional programme totals by municipality group

The TML programme covers every municipality. Lisboa receives 15 of 57 planned facilities, approximately 26.3% of the first phase. Sintra receives six; Cascais and Oeiras receive five each. The remaining 14 municipalities receive between one and four each.

The distribution reflects TML's selection of 57 facilities from 263 assessed interfaces, considering existing and planned cycle routes, interface demand and public-transport supply. It is not a measure of current bicycle-parking coverage, municipal population need or equity.

## 7. Data-readiness requirements

For every parking or mobility resource, record:
- Exact resource title, responsible owner and stable source identifier.
- Geometry type, CRS, schema, resource URL and export/API method.
- Exact licence/version and attribution wording at resource level.
- Survey date, feature update date, catalogue date and observed update frequency.
- Facility status: planned, under construction, commissioned, open, temporarily closed, permanently closed or unknown.
- Capacity and capacity definition: total spaces, accessible spaces, bicycle stands, locker compartments or vehicle spaces.
- Access rules, eligibility, fees, opening hours, height/weight limits, vehicle restrictions and seasonal validity.
- For accessible parking: bay dimensions, transfer area, signage, proximity to accessible entrance and legal eligibility rules.
- For bicycle parking: public/private ownership, short/long duration, secure enclosure, access-control method, capacity and current operating status.
- For taxi ranks: rank geometry, legal capacity, operating restrictions and observation date. Never infer live taxi supply.
- For park-and-ride: public-transport connection, walking route, tariff integration, maximum stay and current operating status.
- For occupancy feeds: timestamp, update latency, total capacity, occupied spaces, unknown/error state and source reliability.

Catalogue metadata update dates are not feature survey dates. A service endpoint does not itself grant reuse rights. A planned procurement quantity does not prove installation.

## 8. CMR product suitability

- **Wiki:** explain municipal parking schemes, interchanges and bicycle-parking programmes with source dates and clear planned/operational status.
- **Maps:** display verified car parks, regulated zones, accessible bays, bicycle stands and taxi ranks only after resource rights, geometry, feature freshness and category semantics are checked.
- **Navigation:** use current access restrictions, vehicle dimensions, tariffs and verified availability only where the provider supplies reliable operational data. Do not route into private or access-controlled areas based on a generic parking point.
- **What If?:** compare parking supply, park-and-ride access and intermodal coverage only with comparable definitions, dates and denominators across municipalities.

Accessible parking must be modelled as a distinct facility type with legal access rules and physical accessibility attributes. It must not be inferred from a generic parking record.

## 9. Next research tasks

1. Inspect the TML *Estacionamento amL* resource schema and resolve its parking-capacity versus taxi-licence metadata inconsistency.
2. Verify the exact resource URLs, fields, CRS and dates for Cascais and Oeiras parking records.
3. Inspect the Lisboa/EMEL bicycle-parking record and distinguish current assets from historical parking datasets.
4. Verify the final stop-level locations and commissioning status of the 57 TML bicycle lockers after the tender process.
5. Compare accessible parking records and legal designation rules across all 18 municipalities.
6. Identify park-and-ride facilities and public car parks with current capacity, tariffs, hours and access restrictions.
7. Keep the 24-interface accessibility sample distinct from the 263-interface PMMUS planning inventory.

## 10. Approval and source boundaries

This audit authorises documentation and public-source research within applicable access terms. It does not authorise feature queries, bulk access, downloads, imports, caching, transformations, provider contact, credentials, API integration, field surveys, redistribution, production routing, deployment or release.

Any later acquisition, integration, prototype or application implementation must follow the supervised development workflow and its separate approval gates.
