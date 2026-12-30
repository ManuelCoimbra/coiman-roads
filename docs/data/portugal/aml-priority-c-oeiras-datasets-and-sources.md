# AML Priority C: Oeiras datasets and source findings

## 2. Oeiras

### 2.1 Oeiras Interativa and open-data infrastructure

- [Oeiras Interativa](https://oeirasinterativa.oeiras.pt/#/portal/home).
- [GeoPortal](https://oeirasinterativa.oeiras.pt/#/ig/home).
- [Municipal open-data catalogue](https://oeirasinterativa.oeiras.pt/dadosabertos/).
- [Municipal works dataset on dados.gov.pt](https://dados.gov.pt/pt/datasets/obras-municipais).

Oeiras Interativa combines a public GeoPortal, open-data downloads, metadata catalogue, dashboards, public participation, live information and other municipal modules. An ECOXXI case description reports 241 open datasets, 954 published files and 76 interoperable WFS services for 2025. It also reports 1,813 georeferenced infrastructures. These are platform-level figures, not a verified count of datasets suitable for CMR.

### 2.2 Identified datasets and terms

The national open-data catalogue exposes several Oeiras resources with explicit licences:

| Dataset | Subject | Published licence | Data date or limitation |
|---|---|---|---|
| [Quiosques](https://dados.gov.pt/pt/datasets/quiosques-1) | Kiosk locations and characteristics | CC BY 4.0 | European data catalogue lists a GeoJSON distribution dated 30 November 2022 and a WFS distribution; verify current municipal resource |
| [Equipamentos de Jogo e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio) | Fitness, play and recreation equipment | CC BY 4.0 | Catalogue record updated 29 July 2026; source-data date and frequency fields missing |
| [Espaços de Jogo e Recreio](https://dados.gov.pt/pt/datasets/espacos-jogo-recreio) | Areas for play, recreation and fitness | CC BY 4.0 | Catalogue record updated 29 July 2026; source-data date and frequency fields missing |
| [Espaços Verdes de Gestão Municipal](https://dados.gov.pt/pt/datasets/espacos-verdes-gestao-municipal/) | Municipal-managed green-space polygons | CC BY 4.0 | Record updated 28 July 2026; underlying feature dates need verification |
| [Espaços Verdes: Parques e Jardins](https://dados.gov.pt/pt/datasets/espacos-verdes-parques-e-jardins) | Parks and gardens | CC BY 4.0 | Derived partly from PDM 2015 green-space typology and 1:2,000 topographic cartography from 2016, homologated in 2018 |
| [Animais: Dispensadores de sacos](https://dados.gov.pt/pt/datasets/animais-dispensadores-de-sacos) | Dog-waste bag dispensers and condition attributes | CC BY 4.0 | Record updated 28 July 2026; source-data cadence not stated |
| [Equipamentos de Utilização Coletiva: Abastecimento e Consumo](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-abastecimento-e-consumo) | Markets, fairs, shopping centres and other relevant facilities | CC BY 4.0 | Record updated 29 July 2026; resource and temporal metadata incomplete |
| [Equipamentos de Recolha - Indiferenciado](https://dados.gov.pt/pt/datasets/indiferenciado/) | Public unsorted-waste collection equipment | CC0 | Record updated 27 November 2017; likely stale until source data is checked |
| [Hidrografia do concelho de Oeiras](https://dados.gov.pt/pt/datasets/hidrografia-do-concelho-de-oeiras) | Hydrography | CC BY 4.0 | Derived from 1:2,000 homologated cartography from 2016 |
| [Obras Municipais](https://dados.gov.pt/pt/datasets/obras-municipais) | Georeferenced municipal works and public-road constraints | CC BY 4.0 | Catalogue updated 29 July 2026; metadata lacks resource, temporal-coverage and frequency fields |
| [Áreas inundáveis do Rio Jamor](https://dados.gov.pt/pt/datasets/ehh-areas-inundaveis-rio-jamor-periodos-retorno/) | Hydraulic flood extents for 20, 50, 100 and 500-year return periods | CC BY 4.0 | Study-derived hazard information, not a live flood warning feed |
| [Lugares Estatísticos: Toponímia e N.ºs de Polícia](https://dados.gov.pt/pt/datasets/lugares-estatisticos-toponimia-e-n-s-de-policia) | Street names and building numbers | CC BY 4.0 | Based on 2016 planimetry; assess address-data precision and permitted use |
| [Cartografia Topográfica 2016](https://dados.gov.pt/pt/datasets/cartografia-topografica-2016-altimetria-e-planimetria) | Homologated 1:2,000 topographic cartography, DWG and SHP | Creative Commons Attribution Share-Alike as shown in catalogue | Cartography edition 2016; confirm exact licence version and attribution conditions before reuse |

The national catalogue's record update date is not necessarily the date when the source features were surveyed or last edited. Missing resource links, temporal coverage and update frequency must remain explicit metadata gaps.

### 2.2.1 Resource-level metadata checks

A focused check of the national catalogue confirms CC BY 4.0 for the following records, but also exposes gaps that prevent treating all of them as fully verified downloadable resources:

| Dataset | Confirmed metadata | Unresolved technical evidence |
|---|---|---|
| [Equipamentos de Utilização Coletiva: Espaços Verdes e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-espacos-verdes-e-recreio) | CC BY 4.0; catalogue record updated 29 July 2026; includes public recreation areas, parks and gardens | National record leaves resource distributions, temporal coverage and update frequency blank; inspect the municipal catalogue's current download/WFS entry before acquisition |
| [Espaços Verdes: Parques e Jardins](https://dados.gov.pt/pt/datasets/espacos-verdes-parques-e-jardins) | CC BY 4.0; record updated 19 October 2026; source description identifies PDM 2015 green-space typology, supplemented with orthophotos and 1:2,000 topographic cartography from 2016, homologated in 2018 | Resource distribution, feature-level survey date and update frequency are not supplied in the national record |
| [Espaços de Jogo e Recreio](https://dados.gov.pt/pt/datasets/espacos-jogo-recreio) | CC BY 4.0; record updated 29 July 2026; areas classified for play, recreation and fitness | Resource distributions, temporal coverage and update frequency are blank |
| [Quiosques](https://data.europa.eu/data/datasets/67a5e925a3ee7360b61cd5da) | Public access; GeoJSON distribution dated 30 November 2022 and a WFS distribution are listed | Accrual periodicity is unknown; inspect current feature currency and exact municipal licence statement before relying on the distribution |

The national catalogue's "updated" date is the metadata record date, not necessarily the feature-data date. A catalogue-level CC BY 4.0 label supports reuse subject to its attribution terms, but does not fill missing schema, CRS, temporal coverage or update-frequency fields. Preserve these as unresolved until the actual distribution and metadata record are inspected.

The Oeiras Interativa 2025 platform report describes 241 datasets, 954 published files and 76 interoperable WFS services. These are platform-wide figures, not proof that every listed dataset is spatial, downloadable or suitable for CMR.

### 2.2.2 Additional transport, public-space and environmental datasets

A broader catalogue review identifies further Oeiras datasets relevant to CMR. The national catalogue currently displays CC BY 4.0 for the records below. Several records have low metadata completeness and explicitly omit resource distributions, temporal coverage or update frequency. The file formats below are confirmed by the publisher catalogue index, which is a third-party mirror of the national catalogue. They are discovery evidence, not a substitute for checking each current municipal resource.

| Dataset | Published subject and licence | Listed resource format | Main limitation and CMR use |
|---|---|---|---|
| [Mobilidade: Estações da CP](https://dados.gov.pt/pt/datasets/mobilidade-estacoes-da-cp) | Locations of CP railway stations on the Cascais and Sintra lines; CC BY 4.0 | WFS, GeoJSON | Station locations only; does not provide live services, timetables, accessibility or operational status |
| [Mobilidade: Parquímetros](https://dados.gov.pt/pt/datasets/mobilidade-parquimetros) | Parking meters and tariffs; CC BY 4.0 | WFS, GeoJSON | Tariff validity, payment methods, restrictions and update cadence need verification before journey-cost use |
| [Mobilidade: Praça de Táxis](https://dados.gov.pt/pt/datasets/mobilidade-praca-de-taxis) | Taxi ranks, shelter/bay presence and maximum capacity; CC BY 4.0 | WFS, GeoJSON | Does not establish current taxi availability or operating hours |
| [Mobilidade: Vias Ferroviárias](https://dados.gov.pt/datasets/vias-ferroviarias) | Railway alignment geometry; publisher index lists WFS and GeoJSON | WFS, GeoJSON | Check exact licence, geometry date and whether it duplicates or differs from the national railway network source |
| [Espaço público: Docas de estacionamento de bicicletas](https://dados.gov.pt/pt/datasets/espaco-publico-docas-de-estacionamento-de-bicicletas) | Bicycle parking locations and number of spaces; CC BY 4.0 | GeoJSON | No feature date or update frequency in national metadata |
| [Espaço público: Estações de reparação de bicicletas](https://dados.gov.pt/pt/datasets/espaco-publico-estacoes-de-reparacao-de-bicicletas) | Bicycle repair-station locations; CC BY 4.0 | GeoJSON | European catalogue lists a GeoJSON distribution dated 21 May 2025; no update frequency or current operational status |
| [Rede Viária: Ciclovias](https://dados.gov.pt/pt/datasets/rede-viaria-ciclovias) | Cycling routes and spaces, including existing and planned sections; CC BY 4.0 | WFS, GeoJSON | Existing and planned infrastructure must be represented separately. Do not route cyclists over planned sections |
| [Biodiversidade: Património Arbóreo](https://dados.gov.pt/pt/datasets/biodiversidade-patrimonio-arboreo) | Municipal tree heritage; CC BY 4.0 | WFS | Catalogue record updated 25 November 2026, but survey date, feature freshness and service schema are not supplied in the national metadata |
| [Equipamentos de Utilização Coletiva: Saúde](https://dados.gov.pt/pt/datasets/equipamentos-utilizacao-coletiva-saude) | Hospitals, primary-care facilities, pharmacies and other health facilities; CC BY 4.0 | WFS, GeoJSON, PDF | A facility directory is not a live service-status, appointment or emergency-capacity feed |
| [Equipamentos de Utilização Coletiva: Proteção Civil e Segurança Pública](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-protecao-civil-e-seguranca-publica) | Public-safety and civil-protection facilities; listed by the publisher index with WFS, GeoJSON and PDF distributions. Apply the national portal's CC BY 4.0 default only after checking that the individual record has no different licence | WFS, GeoJSON, PDF | Verify facility categories, public display restrictions, operational status and whether sensitive infrastructure is excluded |
| [Equipamentos de Utilização Coletiva: Abastecimento e Consumo](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-abastecimento-e-consumo) | Markets, fairs, shopping centres and other relevant facilities; CC BY 4.0 | WFS, GeoJSON, PDF | Catalogue describes categories, not necessarily opening hours, current tenants or service availability |

The publisher index reports 181 datasets and 674 files for Câmara Municipal de Oeiras, with 83 WFS and 73 GeoJSON files in its 28 November 2026 snapshot. It reports 177 CC BY, three CC BY-SA and one CC0 dataset-level licence labels. These are counts from a third-party catalogue mirror of dados.gov.pt, not counts of CMR-ready datasets. The index lists only 100 of the 181 dataset records in its visible sample. Use it to discover candidates, then verify every selected record on the national and municipal source pages.

The national portal's terms state that data uploaded by public bodies are published under CC BY 4.0 unless a different licence is specified. The individual dataset record remains the first check, especially where a record shows CC BY-SA or another exception. Preserve the licence statement and attribution instructions from the specific record.

### 2.2.3 Roadworks and operational freshness

The [Obras Municipais dataset](https://dados.gov.pt/pt/datasets/obras-municipais) is a particularly valuable Navigation candidate. Its description says that georeferenced works and road constraints are made available immediately in the GeoPortal's public-space module and that restrictions are also reported to Waze so drivers can be alerted to traffic closures in real time. The record carries CC BY 4.0 and lists GeoJSON and WFS distributions in the publisher catalogue index.

This establishes a documented municipal operational workflow, not a guaranteed public real-time API for third-party applications. Before any Navigation integration, verify:
- The current WFS/GeoJSON endpoint and whether it is public without credentials.
- Feature attributes for affected road segments, restriction type, direction, start/end dates, status and source timestamp.
- Whether completed works are retained and how historical versus active restrictions are distinguished.
- Update latency, service availability, rate limits, pagination and outage behaviour.
- Whether the municipal licence covers the actual service payload and any embedded third-party material.
- Whether the Waze reporting workflow and municipal GeoPortal expose identical restriction states.

Until those checks pass, treat this dataset as a high-priority source candidate, not an operational routing feed. Navigation must never infer that a road is open merely because no restriction feature is returned.

