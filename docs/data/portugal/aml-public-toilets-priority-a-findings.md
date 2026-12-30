# AML Public Toilets: Priority A discovery group

Part of the [AML Public Toilets Category Audit](aml-public-toilets-category-audit.md). These municipality group labels identify the earlier source-discovery batches, not data quality or service rankings.

### Almada — Multiple public facilities identified

The municipal 2021 management report records that the municipality ensured the operation of public toilets at Parque da Paz and Parque Urbano de Santo António da Caparica. A municipal procurement document also identifies public toilets at Trafaria and Largo Gabriel Pedro, Almada. A municipal price schedule lists a charge of €0.50 per use for automatic public toilets, but does not identify which locations use that system.

- Evidence: municipal management report for 2021; municipal procurement documentation; municipal price schedule.
- Locations explicitly identified in the reviewed evidence: Parque da Paz, Parque Urbano de Santo António da Caparica, Sanitários Públicos da Trafaria and Sanitários Públicos de Almada, Largo Gabriel Pedro.
- Access, opening hours and current operational status: require fresh verification. The 2021 report is historical and must not be treated as a current opening confirmation.
- Fees: the municipal schedule lists €0.50 for use of automatic public toilets. Do not apply this fee to every facility.
- Dataset/API, licence and export: not identified.
- Sources: [Almada 2021 management report](https://www.cm-almada.pt/sites/default/files/2022-05/Relatorio_Conta_Gerencia_2021.pdf); [municipal price schedule](https://www.cm-almada.pt/sites/default/files/2024-12/621%20-%20Tabela%20de%20Pre%C3%A7os%20%28TPPSMA%29.pdf); [procurement document listing municipal facilities](https://community.vortal.biz/archive/api/PublicDownload/download?token=NTg3NkIyODdEMjBCODVCNjkzRDg4MDFBNkExRjJBMzA0MENDNEFEN0I3RkZGMkRCQkUwRDBCOCNDYWRlcm5vIGRlIEVuY2FyZ29zIENQVTAwMjU1UzIwMjYucGRmI3siQnV5ZXJQUEkiOiJQVDEuUFBJLjEzMzUyMDY3NSIsIkNvbXBhbnlDb2RlIjoiVk9SVEFMIn0%3D).


### Cascais — Public and accessible facility identified

The municipality describes public toilets at Parque Marechal Carmona. The official page states that the facilities are public and have access for people with disabilities.

- Evidence: official municipal visitor information.
- Location: Parque Marechal Carmona, Praceta Domingos D’Avilez / Avenida da República.
- Published coordinates: 38.693097, -9.422733.
- Park hours stated on the page: winter 08:30–17:45; summer 08:30–19:45. Confirm the current seasonal schedule before presenting it as live opening information.
- Accessibility: the municipality explicitly states access for people with disabilities. A technical accessibility audit was not found.
- Fees and current operational status: not stated.
- Dataset/API, licence and export: no public-toilet dataset identified. Do not infer that the separate Cascais drinking-fountain dataset covers toilets.
- Source: [Câmara Municipal de Cascais, Parque Marechal Carmona](https://www.cascais.pt/camara-residentes-visitantes/destaque/parque-marechal-carmona-tem-novo-espaco-multiusos-inauguracao).


### Lisboa — Two exact dataset records identified

Lisboa has two separate public-toilet catalogue records:

1. **Instalações Sanitárias:** a GeoJSON resource with declared CC0. The catalogue metadata was updated 18 November 2026, but its separate resource metadata has an unknown data-update date, a 2016 metadata date and inactive datastore. Geocortex layer 21 metadata identifies a point layer with address, parish, owner, conservation-state and record-date fields. The service CRS, edit date and exact linkage to the catalogue resource remain unresolved. Its `WS_EquipamentoPrivado` service grouping and owner field require explicit public/private access verification.
2. **Instalações Sanitárias Públicas Automáticas:** a separate CC0 dataset with stale/incomplete catalogue resource metadata. Its ArcGIS layer 1 is a point layer in EPSG:3857, supports GeoJSON, has a 2,000-record limit and reports a 21 September 2026 data/schema edit. Feature survey dates, completeness, access and operation remain unknown.

- Evidence: two exact municipal dataset records and GeoJSON resource references.
- Licence: CC0 is declared on both catalogue records. Preserve each record and resource identifier when assessing reuse.
- Neither catalogue metadata update date nor stated cadence proves when each toilet feature was last surveyed or whether it is operating.
- Opening hours, fees, accessible facilities and public access restrictions: require feature-level and independent verification.
- Technical status: two records identified; actual geometry CRS, automatic-toilet resource completeness and feature freshness unresolved.
- Sources: [Instalações Sanitárias](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias); [Instalações Sanitárias Públicas Automáticas](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias-publicas-automaticas); [automatic-toilet resource metadata](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias-publicas-automaticas/resource/bdada6e1-2862-4bc6-95da-7e704c9f25b6).


### Loures — Conditional public-venue facility identified

A municipal notice dated 24 March 2023 describes the concession at Parque Urbano do Infantado. The concession building includes a cafeteria, male and female changing rooms and sanitary facilities. The source does not establish that the toilets are independently open to all park visitors or whether access is limited to cafeteria or sports users.

- Evidence: official municipal concession notice.
- Location: Parque Urbano do Infantado.
- Classification: conditional public-venue facility. Do not count it as an unrestricted public toilet until access conditions are confirmed.
- Hours, fees, accessibility and current operator conditions: not established.
- Dataset/API, licence and export: not identified.
- Source: [Câmara Municipal de Loures, Parque Urbano do Infantado concession](https://cm-loures.pt/noticia.aspx?displayid=15044).


### Seixal — Multiple public facilities confirmed by the municipality

The minutes of the municipal council meeting of 21 October 2026 record the Vice-President's statement that public toilets existed in several public spaces, specifically the Amora waterfront, Parque do Serrado, Quinta de Marialva, Paio Pires and different waterfront and bathing areas. The statement says some facilities are self-cleaning and free to use. The same discussion recognises a need to assess further installations and maintain existing facilities. The minutes also record an earlier intervention arguing that public sanitary facilities were insufficient in the municipality. Read these statements together: they confirm the existence of facilities in named areas while recording a separate concern about distribution and sufficiency. They do not establish a complete or evenly distributed network.

- Evidence: official municipal council minutes, 21 October 2026.
- Locations: Amora waterfront; Parque do Serrado; Quinta de Marialva; Paio Pires; other waterfront and bathing areas not individually named.
- Fees: some facilities are stated to be free. Do not infer that every facility is free.
- Maintenance: some are self-cleaning; the municipality also acknowledges maintenance and conservation needs.
- Accessibility, hours and live operating status: not specified.
- Dataset/API, licence and export: no exact public-toilet dataset identified.
- A separate municipal park page confirms WC at Parque Municipal do Serrado, Rua de Cacheu, Amora.
- Sources: [Seixal Municipal Council minutes, 21 October 2026](https://www.cm-seixal.pt/sites/default/files/editais/ata_no_20_21outubro2026.pdf); [Parque Municipal do Serrado](https://www.cm-seixal.pt/equipamento/parque-municipal-do-serrado).

