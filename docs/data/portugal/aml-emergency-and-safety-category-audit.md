# AML Emergency and Safety Facilities Category Audit

**Research checked:** 30 December 2026  
**Coverage:** all 18 Área Metropolitana de Lisboa municipalities  
**Status:** category-level source discovery and initial resource assessment. This is not a complete emergency-facility inventory, a response-capacity assessment or approval to acquire or reuse data.

## 1. Scope

This audit compares four public-facing facility groups:

1. Fire and rescue stations and publicly identified volunteer/sapadores fire corps.
2. PSP and GNR public-facing police facilities.
3. Publicly accessible automatic external defibrillators (DAE) and fixed emergency equipment.
4. Public municipal civil-protection facilities and designated public emergency points.

Hospitals, health centres and ordinary healthcare facilities remain in the existing health/public-services documentation. Maritime rescue and harbour authority facilities require a separate maritime-safety comparison where relevant.

The audit excludes staffing levels, rosters, vehicle deployment, vehicle locations, response times, incident records, dispatch procedures, tactical facilities, live operational status and sensitive resource inventories. A public address or map point does not prove that a service is staffed, open or able to respond.

## 2. Research method and evidence

The comparison uses official municipal sources and the national GNR, PSP and ANEPC public directories. Each municipality is assessed against the same categories. The structured evidence register is data/research/aml-emergency-safety-register.json.

Evidence codes follow the canonical matrix:
- **R:** an exact dataset record was identified.
- **S:** a public GIS service or relevant map layer was identified or inspected.
- **P:** an official directory, municipal source or public programme identifies the category, but no exact reusable dataset was established.
- **H:** historical or dated evidence supports a lead, but current status or completeness remains uncertain.
- **—:** no category-specific evidence recorded after a documented search. This is not proof of absence.

A cell can contain more than one code. The category register does not infer a stronger code from the existence of a website or a search result.

## 3. Cross-municipality findings

| Municipality | Fire and rescue | PSP / GNR | DAE and fixed emergency equipment | Civil protection evidence | Matrix |
|---|---|---|---|---|---|
| Alcochete | Municipal source identifies Bombeiros Voluntários de Alcochete and its public address. | GNR directory lists Posto Territorial de Alcochete. | No exact public DAE inventory identified. | Municipal protection-civil contact page identifies the service and emergency contacts. | P |
| Almada | Municipal source confirms three volunteer corps: Almada, Cacilhas and Trafaria. | GNR directory lists Almada-area posts; municipal page identifies the PSP division in Pragal. | Municipal programme identifies six public outdoor DAE cabins. Public access hours and current device-level status require verification. Two vehicle-mounted devices and one internal municipal-yard device are excluded from a fixed public-point layer. | Municipal protection-civil service is publicly described. | P |
| Amadora | The 2026 consultation draft identifies Bombeiros Voluntários da Amadora. | PSP division and local public-facing stations are listed in official sources. | A municipal page says implementation is underway for nine public-street DAE devices and identifies Paços do Concelho as already installed. It does not confirm that the remaining devices were commissioned or remain available. A current device-level list and access status were not verified. | A 2026 municipal emergency-plan consultation draft is public. It is not treated as an approved final plan. | P/H |
| Barreiro | Municipal emergency contacts list Bombeiros Voluntários do Barreiro and Bombeiros Voluntários do Sul e Sueste. | GNR directory lists Posto Territorial de Santo António da Charneca; municipal contacts also list PSP. | No exact public DAE point register identified. | Municipal protection-civil contacts are current to March 2026. | P |
| Cascais | Municipal service guide identifies several volunteer fire corps and their public contact addresses. | GNR and PSP public directories identify local facilities. | Exact GeoCascais dataset record Desfibrilhador declares CC BY 4.0 and WGS84 / EPSG:4326. Its GeoJSON resource last updated 30 December 2026 (20.8 KiB); datastore inactive. Feature survey date, temporal coverage and update frequency remain unknown. The municipal DAE page separates installed devices from devices awaiting licensing and planned devices. | A municipal emergency plan is available. Any reserved resource inventory and contact list are excluded. | R/P |
| Lisboa | Exact municipal Bombeiros dataset record is CC0 and exposes a GeoJSON resource. Catalogue metadata says bimonthly updates and was updated on 17 November 2026. The feature survey date is unknown. Its CRS field reports WGS84 with WKID 3857. WKID 3857 identifies the WGS84 / Web Mercator projected CRS, distinct from EPSG:4326. Record the service CRS and GeoJSON export CRS separately. | PSP public directory lists multiple Lisbon divisions and stations. | The 2021 participatory-budget page proposed 17 emergency terminals with DAE and first-aid equipment. It remains marked in execution, but does not prove installation or current availability. | Municipal fire-station dataset is the strongest reusable point-data candidate found in this pass, subject to CRS, feature-date and coverage validation. | R/P/H |
| Loures | Municipal directory lists seven volunteer fire associations, including Bucelas, Camarate, Fanhões, Loures, Moscavide-Portela, Sacavém and Zambujal. | Official PSP and GNR directories list local facilities. | No exact public DAE inventory identified. | Municipal emergency and safety contact information is publicly available. | P |
| Mafra | Municipal directory lists Bombeiros Voluntários de Mafra, Ericeira and Malveira. | GNR public directory and municipal contacts identify posts in Mafra, Ericeira, Malveira and Livramento. | No exact public DAE inventory identified. | Municipal protection-civil contact information is public. | P |
| Moita | Historical municipal records confirm the replacement volunteer fire station was inaugurated in October 2007. The former barracks were acquired by the Ministry in 2009 and must not be mapped as an active fire station. A current exact public station point was not independently verified. | GNR directory lists Posto Territorial da Moita. | No exact public DAE inventory identified. | Municipal records document the station transition, but the older facility evidence is historical. | P/H |
| Montijo | ANEPC's credited-firefighter directory includes a Montijo association for the specific purpose of regular inspections of second-risk-category buildings. This is not a complete rescue-station register. | GNR directory lists Posto Territorial de Montijo. | No exact public DAE inventory identified. | Public source coverage for the fire station itself remains incomplete. | P/H |
| Odivelas | Municipal records identify Bombeiros Voluntários de Odivelas, Caneças and Pontinha. | PSP directory lists local police facilities. | No exact public DAE inventory identified. | A municipal 2024 emergency-plan document identifies public agencies; reserved resource inventories and contact appendices are not used as source data. | P |
| Oeiras | The 2018 municipal emergency plan and 2021 seismic-risk study identify several volunteer fire corps, including examples in Paço de Arcos, Carnaxide, Linda-a-Pastora, Algés, Barcarena, Oeiras and Dafundo. These are historical leads, not a current complete station directory. | PSP sources identify the Queijas and Oeiras public-facing stations. | No exact public DAE inventory identified. | The 2018 plan describes the municipal emergency coordination centre and civil-protection service. Current locations and service status need verification. A previously noted publisher-index lead for a civil-protection/public-safety dataset was not independently verified as an exact reusable resource, so the matrix entry is P/H rather than R. | P/H |
| Palmela | The municipal/intermunicipal forest-fire operational plan identifies volunteer corps in Palmela, Águas de Moura and Pinhal Novo. | GNR directory lists posts in Palmela, Pinhal Novo and Poceirão. | No exact public DAE inventory identified. | Fire-prevention roles are documented, but the plan is not a full current geospatial station inventory. | P |
| Seixal | Municipal sources identify the Seixal and Amora volunteer fire corps. | GNR directory lists posts in Fernão Ferro and Paio Pires. | No exact public DAE inventory identified. | The municipality reports eight public earthquake meeting points installed in 2024. These are assembly points, not emergency-service stations. The 2025 emergency plan is approved; reserved resource inventories are excluded. | P |
| Sesimbra | Current municipal protection-civil page confirms the municipal service. An older 2019 emergency plan is available, but current plan status and a complete fire-station register were not established in this pass. | GNR directory lists Posto Territorial de Sesimbra. | No exact public DAE inventory identified. | The municipal page states that the emergency plan is in preparation. | P/H |
| Setúbal | Municipal emergency contacts identify the Companhia de Bombeiros Sapadores and Bombeiros Voluntários de Setúbal. The municipal operations centre operates 24/7 at the Sapadores station, but it is not a public walk-in facility. | GNR directory lists Posto Territorial de Setúbal. | No exact public DAE inventory identified. | Municipal emergency contact and operations-centre information is current. | P |
| Sintra | A 2026 municipal announcement confirms support for the nine volunteer fire corps in the municipality. A complete current address list was not verified. | GNR and PSP public directories identify local facilities. | No exact public DAE inventory identified. | Municipal protection-civil portal publishes emergency-plan information. | P |
| Vila Franca de Xira | Municipal directory lists six volunteer fire associations with public addresses. | GNR and PSP directories identify local facilities. | No exact public DAE inventory identified. | The municipal emergency plan was approved on 28 September 2023. Reserved inventory and contact material are excluded. | P |

## 4. National source assessment

### 4.1 GNR

The official GNR unit directory lists public-facing territorial posts and detachments across 14 AML municipalities in this research pass: Alcochete, Almada, Barreiro, Cascais, Loures, Mafra, Moita, Montijo, Palmela, Seixal, Sesimbra, Setúbal, Sintra and Vila Franca de Xira.

The directory exposes unit names and, on individual detail pages, public addresses and coordinates. It is an HTML directory, not an open geospatial dataset. No bulk export, API contract or reuse licence was established. Individual entries must be checked before being treated as current public-facing locations.

### 4.2 PSP

The PSP's official public directory provides contact and address information for units in the Lisbon district. It supplements the GNR directory in municipalities where PSP is the relevant public-facing force, including Amadora, Lisboa, Oeiras and Odivelas. Exact reuse rights and a machine-readable geospatial export were not established.

The PSP directory and municipal contact pages should be treated as discovery sources. Do not infer jurisdiction boundaries or complete station coverage from a single directory result.

### 4.3 ANEPC

ANEPC publishes a list of volunteer fire associations with personnel accredited to carry out regular inspections of second-risk-category buildings. The list includes entries for Barreiro, Montijo and Setúbal. Its purpose is narrow. It is not a national register of all fire stations or emergency-response facilities.

Municipal fire-service directories provide more direct public-address evidence in several AML municipalities. Their coverage and update practices differ. No single open, reusable, current geospatial register covering all 18 municipalities was verified.

## 5. DAE and public emergency equipment

### Cascais

The Desfibrilhador dataset is an exact municipal record with a CC BY 4.0 licence and declared EPSG:4326. Its catalogue record was updated on 29 December 2026. The record does not state the actual feature survey date or update frequency, and the inspected catalogue page does not expose a direct resource distribution. The municipal programme page separates installed, awaiting-licensing and planned devices. Do not combine these statuses.

### Almada

The municipal DAE page identifies six fixed public cabins. It separately mentions two devices in municipal-protection-civil vehicles and one inside the municipal yard. The vehicle and internal devices are not fixed public points. Public access hours, current device-level status, exact coordinates and an exportable resource remain unverified.

### Amadora

The municipal programme announced nine public DAE cabins in 2022. The announcement said the Paços do Concelho device was already installed and described other locations as planned. A later management report describes implementation, but the present operating state and exact locations were not independently verified. Retain the locations as historical leads.

### Lisboa

The municipal Bombeiros dataset is a fire-station dataset, not a DAE dataset. A separate 2021 participatory-budget project proposed 17 emergency terminals with DAE and first-aid equipment. The project page does not prove that all terminals were commissioned or remain accessible.

### National DAE register

The INEM PNDAE licensing framework is the authoritative regulatory route for DAE programmes. A secondary research page reports an INEM list of licensed programmes updated on 19 August 2026, with entity, establishment, type and locality but no addresses or coordinates. The primary INEM file and its reuse terms were not independently verified in this pass. Treat it as a source-discovery lead, not an open national geospatial dataset.

No complete national public DAE point layer with verified coordinates, public access hours and device-level operational status was established.

## 6. Civil-protection facilities and public emergency points

Municipal emergency plans are valuable for understanding responsibilities and public risk-preparedness information. Their resource inventories and contact lists may be reserved. This audit does not reproduce those sections.

Specific public-facing evidence includes:
- **Seixal:** eight public earthquake meeting points were installed in 2024. They are assembly points, not staffed emergency facilities.
- **Setúbal:** the Centro Municipal de Operações de Socorro operates 24 hours a day at the Sapadores station. Its dispatch role does not make it a public walk-in service.
- **Oeiras:** the 2018 plan describes the municipal emergency coordination centre and municipal civil-protection service. Current site and service status need verification.
- **Amadora, Cascais, Seixal and Vila Franca de Xira:** official emergency plans or consultation documents are publicly available. Reserved resource inventories and contact lists are excluded.
- **Sesimbra:** the current municipal protection-civil page states that the municipal emergency plan is in preparation.

A designated assembly point, municipal coordination office, fire station, police station and DAE cabinet are different feature types. Keep them separate in the data model.

## 7. Data-readiness findings

| Source group | Evidence strength | Reuse status | Main unresolved work |
|---|---|---|---|
| GNR unit directory | Official public directory | Reuse licence not established | Stable identifiers, exact point records, coverage and current status |
| PSP unit directory | Official public directory | Reuse licence not established | Stable identifiers, exact point records, coverage and current status |
| Municipal fire directories | Official municipal contacts and directories | Resource-specific rights not established | Coverage, current addresses, CRS, source dates and exact geospatial resources |
| Lisboa fire-station dataset | Exact CC0 dataset record and GeoJSON resource | CC0 declared | CRS contradiction, feature date, completeness and current station status |
| Cascais DAE dataset | Exact CC BY 4.0 record | CC BY 4.0 declared | Direct resource, feature date, update cadence, public access and operational status |
| Almada DAE programme | Official list of six public outdoor devices | Reuse rights and export unknown | Coordinates, current operation and exact access conditions |
| Amadora DAE programme | Dated municipal rollout evidence | Reuse rights and current state unknown | Reconcile planned, installed and active devices |
| INEM PNDAE list | Secondary report of a national licensing list | Primary source and licence not verified | Locate primary INEM file and inspect fields, coverage and reuse terms |
| Municipal emergency plans | Official planning evidence | Plan-specific publication conditions | Current plan status; exclude reserved inventories and contacts |

### Product suitability

- **Wiki:** suitable for sourced descriptions of public emergency services, fire associations, municipal programmes and emergency-preparedness facilities, with dates and status qualifications.
- **Maps:** consider only fixed public-facing locations with exact coordinates, source provenance, reuse rights and current access status. Keep police, fire, DAE, municipal civil protection and assembly points as distinct categories.
- **Navigation:** do not use mapped facilities to infer response time, emergency coverage, dispatch availability or safe access. DAE access hours and temporary closures need explicit verification before any availability claim.
- **What If?:** coverage analysis requires comparable definitions, facility types, current dates and defensible denominators. The current evidence does not support municipal rankings or response-capacity comparisons.

## 8. Research gaps and next actions

1. Obtain the primary INEM PNDAE list and confirm whether it can be reused, whether it includes exact establishments, and whether addresses or coordinates are available.
2. Identify direct municipal resource endpoints for the GNR and PSP directories, then check their licence, terms and current feature dates.
3. Compare municipal fire-station directories with exact official GIS resources, beginning with municipalities that already publish public directories.
4. Record the Lisboa service CRS and GeoJSON export CRS separately, then verify feature freshness before considering the dataset for Maps.
5. Inspect the Cascais DAE resource distribution and verify feature dates and current access conditions. Do not treat the catalogue metadata date as a feature date.
6. Reconcile Amadora's DAE rollout announcement with a current public inventory.
7. Verify current public-facing fire-station points for Moita, Montijo and Oeiras. Keep historic records separate from current station records.
8. Verify current status and public access for Seixal's eight assembly points and Setúbal's municipal operations centre.
9. Keep the 18-municipality comparison balanced. Do not let the richer Lisboa or Cascais records stand in for the other municipalities.

## 9. Approval and safety boundaries

This audit records publicly available source evidence only. It does not authorise acquisition, bulk querying, caching, transformation, import, provider contact, credentials, API integration, redistribution, publication of a new operational facility layer, deployment or release.

Do not publish staffing, vehicle deployment, live response capability, incident locations, dispatch details, restricted plan annexes or other sensitive operational information. Keep emergency-service facility locations separate from operational readiness.

## 10. Sources

### National directories and frameworks
- [GNR unit contacts directory](https://www.gnr.pt/MVC_GNR/UnEnderecos).
- [PSP public unit directory, Lisbon district](https://www.psp.pt/Pages/onde-estamos.aspx?d=Lisboa).
- [ANEPC credited fire associations](https://prociv.gov.pt/pt/seguranca-contra-incendio/consultas/bombeiros-credenciados/).
- [Decree-Law 188/2009, national DAE programme and licensing framework](https://diariodarepublica.pt/dr/detalhe/decreto-lei/188-2009-493514).

### Municipal and dataset sources
- [Lisboa Bombeiros dataset](https://dados.cm-lisboa.pt/dataset/bombeiros).
- [Lisboa public GeoJSON resource](https://services.arcgis.com/1dSrzEWVQn5kHHyK/arcgis/rest/services/POISocorro/FeatureServer/1/query?f=geojson&outFields=*&where=1%3D1). A single public GeoJSON feature-collection request was opened to verify format; no local file was saved or imported.
- [Cascais Desfibrilhador dataset](https://dados.gov.pt/en/datasets/geocascais-desfibrilhador).
- [Cascais DAE municipal programme](https://www.cascais.pt/projeto/rede-concelhia-de-desfibrilhacao-automatica-externa).
- [Cascais municipal service guide](https://www.cm-cascais.pt/sites/default/files/anexos/gerais/new/guia_de_servicos_cmcbaixa_resolucao.pdf).
- [Almada DAE programme](https://www.cm-almada.pt/viver/protecao-civil/desfibrilhador-automatico-externo-dae).
- [Almada volunteer fire corps](https://www.cm-almada.pt/bombeiros-receberam-medalhas-e-insignias-municipais).
- [Amadora DAE rollout](https://cm-amadora.pt/pt/municipio/6054-autarquia-implementa-cabines-de-desfibrilhacao-automatica-externa-pela-cidade.html).
- [Amadora 2026 emergency-plan consultation notice](https://cm-amadora.pt/pt/11332-plano-municipal-de-emergencia-de-protecao-civil-da-amadora-em-consulta-publica.html).
- [Amadora 2026 emergency-plan consultation draft](https://www.cm-amadora.pt/images/MUNICIPIO/CONSULTAS_PUBLICAS/2026/PLANO_MUN_EMERG_PC/plano_mun_emergencia_pc_consulta_publica.pdf).
- [INEM PNDAE list research lead](https://www.vizinhos.org/propostas/relatorio-propostas-acessibilidade-desfibrilhadores), secondary source.
- [Alcochete protection-civil contacts](https://www.cm-alcochete.pt/Detalhe/protecao-civil).
- [Barreiro emergency contacts](https://www.cm-barreiro.pt/municipio/protecao-civil/contactos-e-links-uteis/).
- [Loures fire-service directory](https://www.cm-loures.pt/artigo.aspx?displayid=318).
- [Mafra fire-service directory](https://www.cm-mafra.pt/pages/848).
- [Moita municipal record on former fire-station premises](https://www.cm-moita.pt/cmmoita/uploads/document/file/1761/Delibera__es_da_Reuni_o_de_C_mara_de_7_de_novembro_de_2017.pdf).
- [Odivelas 2025 municipal bulletin](https://www.cm-odivelas.pt/cmodivelas/uploads/document/file/11310/boletim_municipal_das_deliberacoes_e_decisoes_n_o_7_de_2025.pdf).
- [Odivelas 2024 emergency-plan consultation draft](https://www.cm-odivelas.pt/cmodivelas/uploads/writer_file/document/5958/pmepc_de_odivelas_2024_consulta_publica.pdf).
- [Oeiras 2018 municipal emergency plan](https://oeirasinterativa.oeiras.pt/dadosabertos/dataset/ab96d8f9-80c0-47d3-af58-7ce1290e74c9/resource/6025fb3f-94a4-42b6-8f16-182209dbe562/download/20180510_planomunicipalemergenciaprotecaocivil_pmepco.pdf).
- [Oeiras 2021 seismic and tsunami risk assessment](https://oeirasinterativa.oeiras.pt/dadosabertos/dataset/6979ed67-c710-426b-a7b2-d739a4c55ddb/resource/09e11fef-452b-4b06-a15d-644434f5e185/download/_20210415_estudoriscosismicotsunami_relatoriofinal.pdf).
- [Palmela intermunicipal forest-fire operational plan](https://www.cm-palmela.pt/cmpalmela/uploads/writer_file/document/23986/pidfci_programaoperacionalmunicipal.pdf).
- [Seixal Amora volunteer fire association](https://www.cm-seixal.pt/associacao/associacao-humanitaria-de-bombeiros-mistos-de-amora).
- [Seixal eight public earthquake meeting points](https://www.cm-seixal.pt/noticia/em-caso-de-sismo-sabe-o-que-deve-fazer).
- [Seixal 2025 emergency-plan approval](https://www.cm-seixal.pt/noticia/aprovado-plano-municipal-de-emergencia-de-protecao-civil).
- [Sesimbra protection-civil page](https://www.sesimbra.pt/viver/protecao-civil).
- [Setúbal emergency contacts](https://www.mun-setubal.pt/contactos-urgencias/).
- [Setúbal Municipal Operations Centre](https://www.mun-setubal.pt/atividade-municipal/prociv/cmos/).
- [Sintra support to its nine volunteer fire corps, 29 September 2026](https://cm-sintra.pt/noticias/institucional/sintra-reforca-apoio-aos-bombeiros-voluntarios).
- [Vila Franca de Xira fire-service directory](https://www.cm-vfxira.pt/municipio/camara-municipal/protecao-civil/bombeiros).
- [Vila Franca de Xira emergency-plan approval and planning page](https://www.cm-vfxira.pt/municipio/camara-municipal/protecao-civil/planeamento-e-planos-de-emergencia).
