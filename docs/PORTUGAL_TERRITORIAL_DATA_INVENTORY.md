# Portugal Territorial Data Inventory

**Status: Initial source inventory and research plan. This is not a complete national dataset catalogue, a verified facility register or approval to ingest data.**

## 1. Purpose

This document is the canonical, detailed research register for candidate Portuguese datasets and source assessments. It extends beyond roads and aviation to settlements, buildings, essential services, land use, environment, hazards, utilities, economy, culture and public planning. `docs/RESEARCH_AND_DATA_SOURCES.md` is the concise navigation index and must not maintain a competing detailed assessment. When a summary differs from a detailed record here, this inventory is authoritative until the source is rechecked.

The initial scope is mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Every source must be assessed separately for geographic coverage, spatial resolution, temporal coverage, licence, access method, update cadence, completeness and suitability.

## 2. Source discovery and reuse rules

Use the following catalogues as discovery infrastructure:
- **DGT Open Data Centre:** https://cdd.dgterritorio.gov.pt/
- **DGT OGC API:** https://ogcapi.dgterritorio.gov.pt/
- **SNIG and the National Geographic Data Register:** https://snig.dgterritorio.gov.pt/
- **dados.gov.pt:** https://dados.gov.pt/
- **iGEO:** https://igeo.pt/
- **INE:** https://www.ine.pt/

DGT states that geographic information downloaded from its Open Data Centre is made available under CC BY 4.0, with attribution to DGT. Check the individual dataset record and terms before use. The DGT OGC API currently exposes selected collections, not necessarily every dataset in the catalogue.

SNIG is a metadata catalogue, not a blanket open licence. It can contain open, restricted, licensed, public-sector and privately produced records. A WMS/WFS/OGC viewing endpoint does not by itself grant download, republication, caching or derivative-work rights.

dados.gov.pt distinguishes open data from information that is merely publicly accessible. Public data is not automatically reusable. Record the licence and any conditions for each exact resource, not just the portal or publisher.

## 3. Initial candidate source register

| Domain | Candidate source or dataset | Current evidence and limitations | Initial CMR use |
|---|---|---|---|
| Administrative boundaries | DGT CAOP via Open Data Centre and OGC API | DGT identifies CAOP among available OGC API collections. Verify current version, geometry, effective date and island coverage. | Canonical administrative geometry and identifiers. |
| Addresses and buildings | DGT, SNIG, INSPIRE high-value datasets; INE Census 2021 building tables | EU high-value geospatial themes include administrative units, geographical names, addresses, buildings and cadastral parcels. INE building tables are statistical aggregates, not an address or building-footprint register. | Discover address/building datasets. Keep statistical aggregates separate from individual building geometry. |
| Land use | DGT COS2025 and SMOS | DGT published COS2025 in October 2026. COS is vector reference land-use mapping, with 0.5 ha minimum mapping unit and a 3 to 5 year update cycle. Verify exact geographic coverage and individual licence. | Land-use context and long-term territorial change. |
| Annual land-cover context | DGT COSc | COSc is a 10 m raster product with annual updates. It describes the observed land cover for a particular year and is not a replacement for structural land-use COS. | Recent change/context layer, with year and classification caveats. |
| Built-up areas | DGT Carta de Áreas Edificadas 2018 | The catalogue describes mainland Portugal coverage and categories for clusters of 10 or more residential buildings, dispersed/isolated areas and non-residential areas. The dataset record was updated in December 2026. | Settlement and built-up context, not a building-by-building footprint layer. |
| Population and housing | INE Census 2021 and current statistical tables | Population and building tables are available with CC BY 4.0 in dados.gov.pt. Many are decennial and aggregated by statistical or administrative geography. | Dated statistical context. Do not present 2021 counts as live population. |
| Healthcare | INE health-centre and hospital statistics; municipal facility datasets; official SNS/ULS directories | INE tables describe counts and service characteristics by geography, not necessarily exact facility locations. Lisbon and Águeda examples demonstrate local georeferenced records, but local datasets do not establish national completeness. | Facility discovery, identity, services and public access after validation. |
| Education | DGEEC/INE statistics; TML georeferenced AML education equipment; municipal school datasets | National statistical tables may be aggregated. TML lists georeferenced education facilities for AML, but its dataset licence is unspecified. A Cascais school dataset is archived and should not be treated as current. | School register assembled from authoritative, current, reusable records. |
| Social support | Carta Social and municipal social-network datasets | A Cascais Carta Social dataset is georeferenced and marked CC BY 4.0, but its data period is August 2022 to October 2023 and update information needs checking. It is not a national register. | Identify local social facilities and services, with dates and validation. |
| Protected areas | DGT/SNIT SRUP Protected Areas; ICNF datasets | The SRUP record covers mainland Portugal and states that legal geometry may be updated frequently. Some ICNF datasets have unspecified licences. | Legal protection and land-use restrictions after exact licence and legal-status checks. |
| Flood risk | APA/SNIAmb flood-risk and hazard services | Public records identify national flood-risk products and map services, but some metadata records show unspecified licences and incomplete metadata. | Historical/planning hazard context, never a live flood warning. |
| Water environment | APA, SNIRH and SNIAMB monitoring networks | Monitoring-station data and water-quality information are discoverable through official portals. Check the resource-level licence, measurement method, station status and timestamp. | Water bodies, monitoring stations and environmental observations. |
| Forests and wildfire context | ICNF REFLOA, protected-area and forest datasets; ANEPC public information | Some ICNF records have unspecified licences. Coverage and update cadence vary by dataset. | Public forest/land-management context and verified hazard information. |
| Weather and climate | IPMA | Official observations, forecasts and warnings are relevant, but each product has its own access, reuse, attribution and freshness terms. | Weather context and operational alerts through authorised feeds. |
| Energy and charging | DGEG, ERSE, REN, E-REDES, Mobi.E and charging operators | Public reports and coverage data must be separated from sensitive network topology and operator-only telemetry. Charging-point availability and tariffs need current operator evidence. | Public energy context, charging locations, service availability and confirmed disruptions. |
| Water and sanitation utilities | ERSAR and local water/sanitation operators | Regulatory indicators, operator territories and public service notices may be available at different levels. Do not infer a property connection from a service-area polygon. | Service territories, public indicators and confirmed interruptions. |
| Telecommunications | ANACOM and operator coverage publications | Coverage maps and statistics may be modelled or aggregated. Verify resolution, methodology, date and licence. | General connectivity context, never individual subscription or precise network infrastructure. |
| Economy and employment | INE, Eurostat, IEFP, municipal open data and relevant public agencies | Often statistical or aggregated. Preserve reference period, classification and geographic unit. | Employment, activity and regional context. |
| Agriculture and rural land | DGT, INE, IFAP, DGADR and agricultural authorities | Parcel-level data may be protected or restricted. Public statistics and broad land-use layers are preferable. | Rural economy and land-use context, without exposing personal landholder data. |
| Tourism, culture and heritage | Turismo de Portugal, regional tourism bodies, DGPC, municipalities and public cultural institutions | Public directories and heritage records differ in licence, detail and update frequency. | Public destinations, heritage records, opening information and access routes. |
| Public spaces and recreation | Municipal GIS, DGT, ICNF and public facility datasets | Municipal coverage and data models vary. Verify public access, seasonal restrictions and maintenance status. | Parks, beaches, sports facilities, trails and public spaces. |
| Planning and public works | DGT/SNIT, municipal planning systems, public procurement and competent project authorities | Legal plans, draft plans, public consultations, permits and construction status are different evidence types. | Proposed, approved, funded, under-construction and completed states with dates. |
| Aviation | NAV Portugal eAIP/eVFR, ANAC, ANA, SATA and DGT transport layers | The aviation plan documents eAIP copyright restrictions. Public access to a document does not authorise copying or redistribution. | Independently sourced facility register and verified service/access data. |
| Maritime and ports | DGRM, port authorities, Docapesca, municipal and regional authorities | Distinguish commercial ports, fishing ports, marinas, ferry terminals, naval facilities and private access. Check exact licences and operational feeds. | Facility, service, access and intermodal records. |

## 4. Important dataset distinctions

### DGT COS and COSc

COS is the structural land-use reference product. DGT describes COS as vector data, with a 0.5 ha minimum mapping unit and a 3 to 5 year update cycle. COSc is an annual 10 m raster land-cover product. It represents the observed cover in a given year and must not be interpreted as the legal or planned land use of a parcel.

COS2025 was announced in October 2026. Verify the downloadable resource, licence, class schema, geographic extent and any changes to previous versions before importing it.

### INE statistics versus facility locations

INE tables can provide valuable counts, population, housing and service indicators by statistical geography. A count of hospitals or schools in a municipality does not identify their exact entrances, coordinates, opening status or services. CMR must not turn an aggregated count into a fabricated point map.

### Local datasets versus national coverage

A municipal dataset can be excellent evidence for that municipality. It does not establish national coverage. Preserve its exact spatial extent and publisher. Combine local sources only after entity matching, duplicate resolution, licence checks and freshness review.

### Protected areas and hazards

Legal protection boundaries, historical hazard zones, modelled susceptibility, forecasts, active warnings and observed incidents are different data types. Keep their legal and temporal meaning separate. A static flood-risk polygon must never be shown as proof of a current flood.

## 5. Geographic completeness matrix

Audit each domain independently across:
- Mainland Portugal, by municipality and parish.
- Azores, by island and municipality.
- Madeira, including Porto Santo.
- Urban, peri-urban, rural, remote, coastal, mountain and border areas.

For each domain and geography, record:
- Dataset and publisher.
- Source identifier and exact resource URL.
- Licence and attribution.
- Geographic and temporal coverage.
- Spatial resolution and coordinate reference system.
- Publication date, effective date and retrieval date.
- Update frequency and last successful refresh.
- Completeness and known omissions.
- Access method, format and technical constraints.
- Confidence, verification method and responsible reviewer.
- Whether public display, caching, redistribution and derivative use are allowed.

Use source-assessment states consistently: not researched, source identified, licence unclear, access tested, coverage assessed, accepted for use, rejected, stale, incomplete and requires institutional clarification. These describe the evidence and dataset, not provider correspondence. Mark a source accepted for use only after the exact intended CMR uses are covered by a valid licence or written permission and the required owner review is complete. Section 15 uses a separate workflow vocabulary for contact preparation and permission outcomes. Permission granted by a provider does not by itself approve ingestion or production integration. Never convert an empty cell into a claim that no facility or feature exists.

## 6. Entity validation and integration

Before importing a source:
1. Read the metadata and the licence for the exact resource.
2. Check the data dictionary, geometry type, coordinate system and temporal meaning.
3. Compare geographic extent against the CMR coverage boundary.
4. Identify whether the source describes a place, organisation, service, legal zone, statistical unit, observation or event.
5. Match records against existing CMR entities using stable identifiers and reviewed matching rules.
6. Keep conflicting records and their provenance. Do not overwrite an authoritative value with an unverified match.
7. Validate public entrance and access separately from the facility's approximate centroid.
8. Record the source version, import date, transformation and review history.
9. Set a refresh schedule appropriate to the source, not a generic schedule for all datasets.
10. Reject or quarantine records whose licence, provenance, accuracy or meaning cannot be established.

## 7. Priority order

1. **Foundation:** CAOP, settlement names, address/building source discovery, statistical boundaries and source metadata.
2. **Essential services:** healthcare, education, social support, civic services, emergency-service public locations and accessibility.
3. **Land and environment:** COS2025, COSc, built-up areas, terrain, water, protected areas and flood-risk layers.
4. **Utilities:** public service territories, charging infrastructure, published coverage and confirmed service notices.
5. **Economy and destinations:** employment, agriculture, industry, commerce, tourism, culture and recreation.
6. **Planning and change:** public plans, consultations, works, proposed projects and verified completion.
7. **Regional completion:** close gaps across islands, rural areas, border areas and smaller municipalities.

Priorities do not imply that every dataset is already reusable or available for every region.

## 8. Institutional contact triggers

This section defines when contact may be justified. Section 15 is the canonical operational workflow, contact register, candidate list and correspondence status vocabulary. Do not maintain a second contact-status system here.

Do not contact organisations simply because they publish data through a portal. First exhaust available open datasets and document the precise gap.

Potential future contacts include:
- DGT for address/building resources, COS products, administrative geography, OGC access or reuse clarification.
- INE and DGEEC for statistical definitions, geographic breakdowns and data interpretation.
- SNS, ULS and health authorities for current facility identity, public entrances, service availability and accessibility.
- Education authorities and municipalities for school locations, campuses, opening information and public access.
- GEP/MTSSS and municipalities for social-service facility registers.
- APA, ARH and SNIRH for environmental and water monitoring feeds or finer-resolution data.
- ICNF and ANEPC for authorised public hazard, forest and civil-protection information.
- IPMA for forecast, warning and observation feeds and their reuse conditions.
- ERSAR, water operators, ERSE, DGEG, REN, E-REDES and energy operators for public service territories and confirmed outage notices.
- ANACOM and telecommunications operators for public coverage data and methodology.
- Turismo de Portugal, heritage bodies, port authorities, airports, universities and large campuses for facility-level information, indoor maps and service feeds.
- NAV Portugal and other aviation rights holders where protected aeronautical material or derived data requires written permission.

When a specific gap requires contact, prepare the organisation, department, dataset or permission requested, intended use, affected CMR products, redistribution needs, update expectations and exact questions. The project owner will send the request. Do not contact third parties or represent CMR without explicit instruction.

## 9. Sources and verification references

- DGT Open Data: https://www.dgterritorio.gov.pt/dados-abertos
- DGT Open Data Centre: https://cdd.dgterritorio.gov.pt/
- DGT OGC API: https://ogcapi.dgterritorio.gov.pt/
- DGT SMOS: https://smos.dgterritorio.gov.pt/
- DGT COS2025 announcement: https://www.dgterritorio.gov.pt/carta-de-uso-e-ocupacao-do-solo-2025-esta-disponivel
- DGT COScid 2018-2025 announcement: https://www.dgterritorio.gov.pt/coscid-versao-2018-2025-ja-esta-disponivel
- SNIG: https://snig.dgterritorio.gov.pt/
- SNIG high-value datasets: https://snig.dgterritorio.gov.pt/conjuntos-de-dados-de-elevado-valor
- dados.gov.pt open-data guidance: https://dados.gov.pt/pt/recursos/como-usar-o-portal/sobre-dados-abertos
- INE: https://www.ine.pt/
- APA/SNIAmb: https://sniamb.apambiente.pt/
- SNIRH: https://snirh.apambiente.pt/
- IPMA: https://www.ipma.pt/
- ICNF: https://www.icnf.pt/
- ANEPC: https://prociv.gov.pt/
- ANACOM: https://www.anacom.pt/
- ERSAR: https://www.ersar.pt/
- Turismo de Portugal: https://www.turismodeportugal.pt/

### Selected dataset records reviewed during this inventory

- [DGT Carta de Áreas Edificadas 2018](https://dados.gov.pt/pt/datasets/carta-de-areas-edificadas-2018/): mainland built-up area polygons, not individual building footprints.
- [DGT COS2025 announcement](https://www.dgterritorio.gov.pt/carta-de-uso-e-ocupacao-do-solo-2025-esta-disponivel): latest structural land-use mapping announced in October 2026.
- [DGT COScid 2018-2025](https://www.dgterritorio.gov.pt/coscid-versao-2018-2025-ja-esta-disponivel): updated citizen-facing land-cover viewer.
- [INE buildings, Census 2021](https://dados.gov.pt/pt/datasets/66ab165f3b641f0db8aa64c8): statistical building attributes by geographic unit, not a geocoded building inventory.
- [INE resident population, Census 2021](https://dados.gov.pt/pt/datasets/populacao-residente-n-o-104): population statistics by geographic unit.
- [INE health centres](https://dados.gov.pt/pt/datasets/centros-de-saude-n-o-1): annual counts by geography and service type, not a point register.
- [Lisbon municipal health centres](https://dados.gov.pt/pt/datasets/centros-de-saude): local georeferenced example, not national coverage.
- [Águeda public health facilities](https://dados.gov.pt/pt/datasets/estruturas-publicas-de-saude): local dataset with locations and facility information.
- [DGEEC/INE non-higher education establishments](https://dados.gov.pt/pt/datasets/estabelecimentos-de-ensino-nao-superior-n-o-2/): annual statistical counts by geography and education characteristics.
- [TML georeferenced schools in AML](https://dados.gov.pt/pt/datasets/escolas-da-area-metropolitana-de-lisboa/): potentially useful spatial source, but the listed licence is unspecified.
- [Cascais Carta Social facilities](https://dados.gov.pt/pt/datasets/equipamentos-sociais/): georeferenced local social-facility example, CC BY 4.0, data period August 2022 to October 2023, last updated July 2024.
- [DGT/SNIT SRUP Protected Areas](https://dados.gov.pt/pt/datasets/srup-areas-protegidas): mainland legal protected-area geometry, with ongoing updates noted in metadata.
- [APA flood-risk dataset](https://dados.gov.pt/pt/datasets/carta-de-risco-de-inundacao-portugal-continental-risco-de-inundacao): mainland flood-risk layer; the listed metadata does not specify a licence.
- [ICNF REFLOA](https://dados.gov.pt/pt/datasets/regime-florestal-e-outras-areas-refloa/): mainland forest-regime boundaries; the listed metadata does not specify a licence.
- [ICNF Natura 2000 conservation areas](https://dados.gov.pt/pt/datasets/zonas-especiais-de-conservacao-sitios-da-diretiva-habitats-zec-sic-rn2000/): conservation-site boundaries; verify resource-level terms and geometry before use.

These examples demonstrate the range of available information and the gaps that remain. They do not establish national completeness or blanket permission to reuse.

The source catalogue is a starting point. Each dataset must be checked at the exact resource level before CMR accepts it.


## Document ownership and record precedence

Sections 10–15 contain detailed findings from subsequent research passes. They supersede the corresponding high-level candidate rows in section 3 where they provide more specific evidence, dates, licence findings or limitations. Section 3 remains a discovery overview, not a second live status register.

For cross-document consistency:
- This inventory owns detailed Portuguese dataset findings, source-readiness assessments, unresolved licence questions and next verification tasks.
- `docs/RESEARCH_AND_DATA_SOURCES.md` provides concise source categories and links to the relevant inventory sections. It must not duplicate detailed claims, counts, dates or readiness decisions.
- `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md` owns the cross-sector domain model and CMR requirements, not dataset-by-dataset research status.
- `docs/PORTUGAL_COVERAGE_PLAN.md` owns geographic coverage goals and completeness criteria, not source licensing decisions.

Source-assessment states in section 5 and correspondence states in section 15 are separate vocabularies. A source may be technically accessible while its licence remains unclear. A message may be approved to send while the dataset remains unapproved for ingestion.

## 10. Follow-up research: verified source discoveries

Research checked on 29 December 2026. These findings refine the initial candidate register. They do not constitute a complete national facility inventory or authorise every service for bulk ingestion.

### 10.1 Addresses and building geometry

- **Base Nacional de Moradas (BNM), INE:** vector address data for mainland Portugal, organised by municipality and aligned with the INSPIRE Addresses theme. Its catalogue entry states CC BY 4.0. The entry was updated 8 January 2025, but resource links, documentation and temporal coverage fields are incomplete. Test the actual downloadable resources. It does not establish coverage for the Azores or Madeira. https://dados.gov.pt/en/datasets/base-nacional-de-moradas
- **Base Geográfica de Edifícios, INE:** listed as a High-Value Dataset, but its current catalogue entry has no specified licence and lacks resource links, format, documentation and geographic/temporal coverage. Do not ingest until the actual resource and reuse terms are established. https://dados.gov.pt/pt/datasets/base-geografica-de-edificios/
- **DGT OGC API:** currently lists CAOP, CRUS Portugal Continental, Cadastro Predial – Continente, COS Portugal Continental and OrtoSat 30 cm – Portugal Continental 2023. This is a useful machine-readable route for those collections, not a nationwide building-footprint or address API. DGT says downloads from its Open Data Centre are CC BY 4.0; verify that the exact collection and resource are covered by those terms. https://www.dgterritorio.gov.pt/dados-abertos

**Assessment:** address coverage is promising on the mainland, but the reviewed BNM record does not solve island coverage. Building footprints remain a separate unresolved source task. Census building counts are statistical aggregates and cannot substitute for footprints.

### 10.2 Healthcare, education and social services

- **INE Carta de Equipamentos e Serviços de Interesse Geral (CE-SIG):** released as an interactive statistical-geospatial application in June 2025. It supports point-based search of public and private facilities and services of general interest, descriptive attributes, service areas and accessibility/demand analysis. This is the strongest newly identified national discovery route for essential facilities. The public application is confirmed; bulk-download rights, API access, export completeness, exact source licences and refresh cadence for each underlying dataset still need verification. https://www.ine.pt/ine_novidades/CE_SIG/ManualAjuda/ and https://ine.pt/xportal/xmain?DESTAQUESdest_boui=706879177&DESTAQUESmodo=2&xpgid=ine_destaques&xpid=INE
- **Healthcare:** INE health-centre tables and pharmacy counts remain statistical series, not a complete point register. Local georeferenced records such as Águeda's public health facilities and Lisbon's municipal health centres can supplement national discovery only within their actual extent and date. Test CE-SIG for hospitals, health centres, pharmacies and other public-facing service types before contacting institutions.
- **Education:** the reviewed national DGEEC/INE series counts non-higher education establishments by geography and type. It does not supply a current facility point register. Cascais's public-school dataset is georeferenced and marked CC0, with records described for March 2018 to April 2023 and a last data update of 4 October 2024; despite a stated annual cadence, its catalogue status is archived. Treat it as a dated local reference, not a current national source. Private-school records are older still. https://dados.gov.pt/pt/datasets/estabelecimentos-escolares and https://dados.gov.pt/pt/datasets/estabelecimentos-escolares-privados/
- **Social services:** Cascais's Carta Social example is local and dated. It cannot establish national coverage. Use CE-SIG to discover the national facility landscape, then compare with current official social-service directories and municipal sources. Keep shelters and protected support locations subject to stricter disclosure controls.

**Assessment:** CE-SIG may reduce the need for separate contacts with every health and education authority, but it is currently a discovery and analysis application, not yet a confirmed bulk-reuse source. Test its underlying datasets and licensing first.

### 10.3 Telecommunications and digital connectivity

- **GEO.ANACOM:** ANACOM announced on 13 July 2026 that three geographic datasets had been published through dados.gov.pt: fixed-network coverage, mobile-network coverage and satellite internet access. They are available in open formats and through OGC WMS. ANACOM says they are updated quarterly. Check each catalogue record's exact licence, spatial resolution, methodology, date and permitted downloads before reuse. https://anacom.pt/render.jsp?contentId=1852442 and https://geo.anacom.pt/publico/home

**Assessment:** this is a strong nationwide coverage source for connectivity context. It describes network availability at the published resolution, not an individual address guarantee, actual indoor signal, subscription eligibility or live service quality.

### 10.4 Energy, charging, water and sanitation

- **DGEG geographic information:** DGEG publishes an online geographic viewer and a DGEGSIG open-data download area for energy and geology information. Exact datasets, licences, spatial extent and update schedules need resource-level inspection. Do not publish sensitive infrastructure detail. https://www.dgeg.gov.pt/pt/servicos-online/informacao-geografica/
- **MOBI.Data / Mobi.E:** the portal distinguishes the total public charging network reported to Portugal's National Access Point from the subset connected to Mobi.E. It provides static and dynamic information; real-time state is specifically associated with the connected network. This is a stronger discovery and live-data route than the older local LEVE catalogue entry, whose licence is unspecified. Confirm API access and reuse terms before production integration. https://data.mobie.pt/ and https://www.mobie.pt/portal-de-dados-mobi.e
- **ERSAR:** its consumer water-quality lookup covers management entities operating in mainland Portugal and reports water-quality results by entity and year. It is not a nationwide service-territory geometry and does not include autonomous-region completeness. Use it for dated service-quality context, not property-level connection claims. https://www.ersar.pt/pt_consumidor_qualidade-da-agua_pesquisa-por-entidade.html

**Assessment:** public energy/geology data and charging data have viable discovery paths. A consistent national map of water/wastewater service areas, including the islands, remains unresolved. Regulatory indicators must not be interpreted as exact household service coverage.

### 10.5 Environment, natural hazards and climate

- **ICNF burned areas:** the official cartographic service exposes annual burned-area layers, with 2025 as the latest downloadable annual layer. The ICNF page also lists 2025 and 2026 annual conjunctural fire-hazard cartography. Burned-area polygons are historical observations; structural or conjunctural hazard maps are risk classifications. Neither is a live fire location or warning. https://www.icnf.pt/florestas/gfr/gfrgestaoinformacao/dfciinformacaocartografica and https://sigservices.icnf.pt/server/rest/services/BDG/areas_ardidas/MapServer
- **IPMA API:** official API documentation lists forecasts, meteorological warnings and seismic-event information. Forecast runs are generally updated twice daily. The API asks users to read its conditions of use and email the service with their intended use. That email is a future contact step for the project owner, not an action already taken. Convert UTC timestamps carefully for mainland, Madeira and Azores time zones. https://api.ipma.pt/
- **Azores territorial planning portal:** provides geospatial information for land-use plans, natural-risk maps, land occupation and landscape-management systems across all nine islands. Dataset-level licences, services and update dates still need checking. https://ot.azores.gov.pt/Informacao-Geografica.aspx and https://ot.azores.gov.pt/Monitorizacao-do-Territorio.aspx
- **Madeira geoportal:** intended to expose vector and raster geographic datasets, but the current portal description says only a demonstration/test application is available and some services require authentication. Do not assume open public bulk access. https://geoportal-irig.madeira.gov.pt/
- **APA flood-risk layers:** the earlier candidate remains useful for mainland flood-planning research, but the catalogue record's unspecified licence prevents acceptance until the exact resource terms are confirmed. It does not cover the islands by itself.

**Assessment:** hazard coverage must be assembled from national and region-specific authorities. Mainland-only products must never be stretched to the islands. Historical hazard, modelled susceptibility, official warning and live observation remain separate layers.

### 10.6 Tourism, culture, sport and recreation

- **SIGTUR / TravelBI:** Turismo de Portugal's renewed SIGTUR, launched on 16 November 2026, combines its geographic viewer, open-data access and analysis tools. It covers tourism accommodation, activities, equipment, infrastructure and tourism planning. The platform supports geographic filtering and downloads in formats such as CSV and GeoJSON. Inspect each theme's metadata and licence before ingestion. https://www.turismodeportugal.pt/pt/Noticias/Paginas/sigtur-simplifica-navegacao-reforca-ferramentas-analise-geografica.aspx and https://travelbi.turismodeportugal.pt/turismo-portugal/sigtur-sistema-informacao-geografica-turismo/
- **Cultural heritage geoportal:** made available in November 2026. It provides georeferenced records for legally protected built heritage, terrestrial and maritime/submerged archaeology, intangible heritage and protection areas. Continental layers and intangible-heritage coverage for autonomous regions are described separately. The portal is updated daily, but viewing access does not by itself establish a bulk-reuse licence. https://www.patrimoniocultural.gov.pt/geoportal-do-patrimonio-cultural/ and https://www.patrimoniocultural.gov.pt/2026/11/disponibilizado-novo-geoportal-do-patrimonio-cultural/
- **Tourism activity layers:** Turismo de Portugal's GIS services expose themes such as golf courses, nautical tourism, nautical stations, cruise activity, ski resorts, tourist entertainment and travel agencies. Their technical availability is confirmed, but each layer's reuse terms and data freshness must be checked. https://geo.turismodeportugal.pt/server/rest/services/TDP/SIGTur_Internet_Search/MapServer/23
- **Public recreation:** parks, beaches, sports grounds, trails and local recreation facilities still require a combined national/regional/municipal approach. Do not treat tourism registration as proof of unrestricted public access, current opening or safe conditions.

**Assessment:** SIGTUR is a high-value national discovery source. The heritage geoportal is a major improvement for cultural mapping, but licensing and data extraction need confirmation. Recreation coverage remains fragmented.

### 10.7 Land use, planning and settlement context

- **DGT COS2025 and COSc:** retain the distinction between structural land use and annual land-cover observation. Confirm resource-level schema, extent and licence before import.
- **Azores:** the regional territorial-planning portal is a direct source for regional plans, natural-risk cartography and land-occupation information across the islands.
- **Madeira:** the regional geoportal is a discovery lead, but access is not yet demonstrated as open or complete.
- **eBUPi GeoPortal:** launched in March 2026 and aggregates geographic and statistical information, including an open-data channel. Treat cadastral and property-related content with care; only use resources explicitly published for open reuse and do not expose personal landholder information. https://bupi.gov.pt/pt/publicacoes/ebupi-lana-geoportal-a-soluo-integrada-para-quem-procura-informao-geogrfica-e-estatstica-sobre-o-territrio-portugus

### 10.8 Updated source-readiness assessment

| Domain | Best source found | Current readiness | Main unresolved issue |
|---|---|---|---|
| Administrative geography | DGT CAOP | Strong candidate | Verify release and island coverage/version |
| Addresses | INE Base Nacional de Moradas | Candidate for mainland | Resource links and islands |
| Building footprints | INE Base Geográfica de Edifícios | Not accepted | Licence, resources and extent unspecified |
| Healthcare and education facilities | INE CE-SIG | Strong discovery tool | Bulk export, underlying licences and refresh |
| School point records | Municipal/TML datasets | Local only | National current register |
| Social services | CE-SIG plus local Carta Social | Partial | National register and protected locations |
| Land use | DGT COS2025 / COSc | Strong candidate | Exact resource checks and island complement |
| Telecom coverage | GEO.ANACOM | Strong candidate | Exact licence, resolution and methods |
| Energy/geology | DGEG DGEGSIG | Candidate | Dataset-by-dataset terms and extent |
| EV charging | MOBI.Data / Mobi.E | Strong operational discovery | API, reuse and connected-network scope |
| Water/sanitation | ERSAR and operators | Partial | Service-area geometry and islands |
| Wildfire | ICNF | Strong for mainland historical/risk layers | Island sources and live incident separation |
| Weather/climate | IPMA API | Technically available | Conditions of use and project notification |
| Flood/water hazards | APA/SNIRH | Candidate | Licence, island coverage and freshness |
| Tourism | SIGTUR / TravelBI | Strong discovery source | Per-theme licence and data validation |
| Heritage | Cultural Heritage Geoportal | Strong discovery source | Bulk reuse and extraction rights |
| Recreation/sport | Municipal and regional sources | Fragmented | National coverage and current access status |
| Employment/economy | INE/Eurostat/IEFP | Strong for aggregate statistics | Point-level workplaces are not established |
| Planning/public works | DGT/SNIG and municipal portals | Fragmented | Current legal status and cross-municipal consistency |

### 10.9 Next verification tasks

1. Test CE-SIG searches and exports for hospitals, primary care, pharmacies, schools, universities, libraries, social facilities and emergency services. Record the exact geography and year for each category.
2. Test the BNM download and schema, then identify equivalent official address sources for the Azores and Madeira.
3. Inspect the Base Geográfica de Edifícios resources and obtain a licence decision before use.
4. Retrieve the three GEO.ANACOM dataset records and compare their spatial resolution, quarterly update metadata and licences.
5. Inspect DGEGSIG resource metadata and determine which public energy/geology layers are safe and reusable.
6. Determine whether MOBI.Data has a documented public API or export interface with terms that permit CMR caching and redistribution.
7. Identify island-specific water, flood, wildfire, weather, land-use and protected-area sources for every island group.
8. Inspect SIGTUR theme metadata and heritage-geoportal data terms before bulk export.
9. Build a national/local source crosswalk for healthcare, education, social support, culture, sport and recreation, with duplicate resolution and dated status.
10. Only after these tests, prepare narrowly scoped written requests for unresolved data or reuse permissions. The project owner will send any requests.



## 11. Follow-up research: economy, agriculture, beaches and sport

Additional catalogue and official-source checks completed on 29 December 2026.

### 11.1 Employment, businesses and economic activity

- INE's Integrated Business Accounts series includes annual counts of enterprises and establishments by economic activity and NUTS geography. The catalogue records carry CC BY 4.0, but several have incomplete resource and coverage metadata. These are aggregate statistics, not a geocoded register of individual businesses or workplaces.
- Examples: https://dados.gov.pt/pt/datasets/empresas-n-o-4 and https://dados.gov.pt/pt/datasets/numero-de-estabelecimentos
- INE also publishes annual employee counts by enterprise and economic activity. These can support regional employment context, but not exact workplace access or individual worker flows. https://dados.gov.pt/pt/datasets/pessoal-ao-servico-n-o-das-empresas-11
- INE confirms that some enterprise indicators can be disaggregated to municipality level, subject to the indicator's available geography and statistical disclosure rules. https://ine.pt/xportal/xmain?FAQSfaq_boui=157562945&FAQSmodo=1&xpgid=ine_faqs&xpid=INE

**Assessment:** strong basis for regional economic context and accessibility analysis. A public, reusable nationwide point register of workplaces and business entrances has not been established. Do not infer exact premises from enterprise statistics.

### 11.2 Agriculture, irrigation and rural infrastructure

- DGADR publishes geographic information and downloadable mapping for traditional irrigation systems and operating irrigation schemes. Its open-data page provides an explicit attribution requirement: “Informação cedida pela Direção-Geral de Agricultura e Desenvolvimento Rural”. Some statistical series are historical, including traditional-irrigation survey data from 2004/2005 and Group II irrigation statistics from 1986–2008. https://www.dgadr.gov.pt/pt/dgadr/dados-abertos
- This is a useful source for agricultural water infrastructure and rural territorial context, but it does not provide a complete parcel-level register of crops, farms or landowners.
- Parcel-level agricultural and subsidy information remains subject to access, personal-data and licensing controls. Use aggregated statistics and published infrastructure boundaries unless a specific resource clearly permits broader reuse.

**Assessment:** DGADR offers a concrete, reusable starting point with attribution. Current operational status of each irrigation scheme and the age of individual layers must be checked.

### 11.3 Beaches and bathing waters

- INE republishes APA annual statistics on bathing waters and quality classes under CC BY 4.0. The catalogue records were updated in September 2026, but the listed indicators are counts by statistical geography, not a geocoded beach inventory. https://dados.gov.pt/pt/datasets/aguas-balneares-n-o-6 and https://dados.gov.pt/pt/datasets/aguas-balneares-n-o
- A Cascais beach dataset is georeferenced but archived, with source data from May 2015 and last update 1 June 2022. It must not be used as a current national beach register. https://dados.gov.pt/pt/datasets/praias/
- CMR should seek current bathing-water identifiers, season dates, official quality classifications, temporary bathing prohibitions, facilities and accessible routes from APA and the competent regional authorities. The official status for a particular bathing season must remain date-specific.

**Assessment:** quality statistics are available nationally, but a current georeferenced register with facilities and access conditions remains a source gap. Mainland-only products must not be assumed to cover island beaches.

### 11.4 Sport, recreation and outdoor facilities

- Municipal open-data examples include Lisbon's sports entities and outdoor fitness equipment, Oeiras playground and recreation equipment, and Águeda's major sports facilities. These examples show useful local detail but do not establish national coverage. Examples: https://dados.gov.pt/pt/datasets/desporto-entidadesdesportivas, https://dados.gov.pt/pt/datasets/desporto-equipamentosfitness, https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio and https://dados.gov.pt/pt/datasets/equipamentos
- INE and IPDJ publish sports participation and municipal expenditure indicators. These are statistical measures, not mapped facility inventories. https://dados.gov.pt/pt/datasets/68704d168c1cd0da86631763 and https://dados.gov.pt/pt/datasets/despesas-em-atividades-e-equipamentos-desportivos-dos-municipios-por-habitante-eur-1
- Tourism-related sports and recreation layers in SIGTUR may add golf, nautical stations, surf-related destinations, ski resorts and tourist activities. Check the theme's geographic extent, licence and current status before using it as a facility source.

**Assessment:** local point datasets can support a municipality-by-municipality build, but national coverage requires a standard CMR schema and a systematic municipal source audit. A national sports-facility dataset with confirmed open reuse was not established in this research pass.

### 11.5 Updated source-readiness decisions

- **Can progress to technical testing:** BNM mainland addresses, CE-SIG facility discovery, GEO.ANACOM coverage, DGEG geographic catalogue, MOBI.Data public charging inventory, IPMA API, ICNF annual fire layers, DGADR irrigation mapping, SIGTUR themes and the Cultural Heritage Geoportal.
- **Can use as dated statistical context subject to exact dataset licence:** INE population, housing, education, health, enterprise, employment, bathing-water and sports indicators.
- **Local-only supplements:** Cascais schools and beaches, Águeda health and sports facilities, Lisbon health/pharmacy/sports records, Oeiras recreation/playground records.
- **Do not ingest yet:** INE Base Geográfica de Edifícios until its licence and resources are resolved; APA flood-risk resources with unspecified licence; any tourism or heritage service layer without confirmed reuse terms; utility data that exposes sensitive network topology.
- **Still unresolved:** nationwide address and building geometry for all islands; current nationwide facility points for health, education and social support; water/wastewater service-area geometry including the autonomous regions; national current beaches and recreation facilities; current workplace locations; consistent hazard datasets across mainland, Azores and Madeira.

### 11.6 Contact preparation triggers

No contact is required merely to continue this research. If later technical tests confirm a blocking gap:
- Ask INE about CE-SIG underlying datasets, machine-readable access, export completeness and resource-level reuse.
- Ask regional authorities for island address, building, hazard and bathing-water datasets not available through reusable catalogues.
- Ask APA and regional environment authorities for current beach identifiers, bathing-water status and flood/water datasets with explicit reuse terms.
- Ask DGADR only if an operational update or clarification is needed beyond the published irrigation mapping.
- Ask IPDJ or municipalities if a national sports-facility register cannot be assembled from reusable local sources.
- Ask utility regulators/operators only for safe public service coverage and confirmed public notices, never sensitive network plans.

The project owner will send any required messages. Prepare exact questions and a ready-to-send draft only when the technical gap is demonstrated.


## 12. Transport networks, public transport and maritime facilities

Research checked on 29 December 2026.

### 12.1 National road and rail geometry

- **Rede Rodoviária Nacional, Infraestruturas de Portugal:** downloadable Shapefile in PT-TM06/ETRS89, covering the national road network under direct and indirect IP management and the remaining concessioned network. The catalogue reports CC BY 4.0 and an update on 15 April 2026, with 89% metadata quality. This is a strong starting geometry for the national road network, but it does not replace detailed municipal streets, access roads, private roads, paths or field verification. https://dados.gov.pt/pt/datasets/rede-rodoviaria-nacional/
- **Rede Ferroviária Nacional:** geometry of the railway network in operation, also Shapefile in PT-TM06/ETRS89, CC BY 4.0, updated 15 April 2026. It is an infrastructure baseline, not a timetable, live train position, platform assignment or proof that every track is available for passenger service. https://dados.gov.pt/pt/datasets/rede-ferroviaria-nacional/
- **DGT Redes de Transporte 1:200 000:** high-value dataset covering mainland road, rail, airports and maritime transport, CC BY 4.0, updated 3 December 2026. Its 1:200 000 scale is suitable for regional context and cross-modal discovery, not detailed navigation geometry. https://dados.gov.pt/pt/datasets/redes-de-transporte-de-portugal-continental-1-200-000
- **EuroGlobalMap Portugal 1:1 000 000:** CC BY 4.0 and includes transport and hydrographic networks across mainland Portugal, the Azores and Madeira. This is a useful national overview and island-coverage cross-check, not a detailed map source. https://dados.gov.pt/pt/datasets/euroglobalmap-de-portugal-1-1-000-000

### 12.2 Public transport datasets and the GTFS opportunity

- **Carris Metropolitana stops:** TML publishes stop locations from its GTFS feed, covering the 18 AML municipalities. The catalogue record states CC BY 4.0 and was updated 23 November 2026. https://dados.gov.pt/pt/datasets/stops
- **Carris Metropolitana routes and shapes:** TML also publishes route and shape datasets derived from GTFS. The routes dataset describes lines, paths and geographic representation across AML; the shapes dataset was updated 12 November 2026. Both catalogue records state CC BY 4.0. https://dados.gov.pt/pt/datasets/rede-de-servicos-da-carris-metropolitana/ and https://dados.gov.pt/en/datasets/rota-carris-metropolitana-shapes-gtfs
- These are strong examples of structured operator data that can feed stops, routes and service geometry. They do not establish national coverage or live vehicle information. Each feed version must be archived with retrieval time, validity dates and source attribution.
- **CP station data:** the reviewed Oeiras dataset is municipal and covers only stations in that municipality. It must not be treated as a national CP station register. https://dados.gov.pt/pt/datasets/mobilidade-estacoes-da-cp
- The IP national railway geometry is the better network baseline. Station entrances, platforms, facilities, passenger service patterns and live operational states require separate authoritative sources.

### 12.3 Ports, marinas and recreational docks

- Turismo de Portugal exposes a GIS service layer named **Marinas, Portos e Docas de Recreio Existentes**, with query formats including JSON and GeoJSON. A separate service exposes ports and marinas with Blue Flag status. This gives CMR a practical discovery and technical-inspection route for recreational maritime facilities. The service endpoint alone does not establish an open-data licence, update frequency, completeness or permission to cache and redistribute. https://geo.turismodeportugal.pt/server/rest/services/TDP/OpenData_MarinasPortosDocas/MapServer and https://geo.turismodeportugal.pt/server/rest/services/TDP/OpenData_PortosMarinasBA/MapServer
- DGT's 1:200 000 transport dataset includes maritime transport context, but it is not a port-terminal operations database.
- Commercial ports, fishing ports, ferry terminals, cruise terminals, cargo facilities, shipyards, nautical ramps and public passenger embarkation points need separate inventories and authority/operator cross-checks. Keep public visitor access, passenger service, freight operation, restricted port areas and recreational berthing distinct.

**Assessment:** national road and rail baselines have strong reusable starting datasets. TML offers a well-structured regional GTFS example. Maritime facility discovery is promising, but service terms and operational coverage remain unresolved.

## 13. Water, waste, emergency response and public safety services

### 13.1 Waste management

- **Urban waste management zones:** APA publishes a high-value geospatial dataset delimiting areas covered by urban waste-management systems, updated 5 March 2026. Its catalogue licence is unspecified and metadata quality is 67%. Do not ingest or redistribute until the licence and actual resource terms are confirmed. https://dados.gov.pt/pt/datasets/residuos-urbanos-zonas-de-gestao-1
- **Urban waste quantities:** INE publishes annual quantities collected and managed by statistical geography and waste destination, under CC BY 4.0 in the reviewed records. These are aggregate statistics, not mapped collection routes, bin locations or service boundaries. https://dados.gov.pt/pt/datasets/residuos-urbanos-recolhidos-t-3 and https://dados.gov.pt/pt/datasets/residuos-urbanos-geridos-t/
- CMR may map public recycling points, ecocentres, waste containers, collection centres and municipal service facilities where current municipal or operator data is reusable. Do not infer collection schedules or accepted materials from a point location.

### 13.2 Wastewater treatment and water infrastructure

- **Urban wastewater treatment plants (ETAR):** APA's INSPIRE dataset describes plant location, capacity, treated load, treatment type and aggregated performance. Catalogue records are inconsistent: one record identifies CC BY 4.0 while another currently displays an unspecified licence; the source data dates to February 2021 and metadata quality is low. Treat this as a research lead only until the live resource and licence are reconciled. https://dados.gov.pt/pt/datasets/etars-da-diretiva-das-aguas-residuais-urbanas-conjunto-de-dados-geografico-inspire and https://dados.gov.pt/pt/datasets/etars-da-diretiva-das-aguas-residuais-urbanas/
- ERSAR's new **Dados+** platform, launched 15 September 2026, includes IQS service-quality indicators and AssetWise infrastructure-management indicators. The available IQS data described in the launch announcement covers 2024. This is useful for comparing service performance and asset-management context, not a public detailed network map or proof of service at an individual property. https://www.ersar.pt/pt_site-comunicacao_site-noticias_Pagin_ERSAR_DadosMais_explora_informacao_setor.html
- DGEG publishes locations of mainland natural mineral-water capture points under CC BY 4.0. This is a specialised resource, not a complete register of public drinking-water fountains or potable-water access points. https://dados.gov.pt/pt/datasets/captacoes-de-agua-de-nascente/

### 13.3 Emergency services and operational incidents

- Cascais publishes a georeferenced fire-brigade dataset with station locations, service areas and contact details. Its underlying period is April 2019 to July 2021, last data update 25 June 2024, and CC0 licence. It is a useful local example but not a current national register. https://dados.gov.pt/pt/datasets/bombeiros-1/
- The old ProCiv open-occurrences catalogue record describes ongoing emergency incidents, but was last updated 24 June 2021. It is not evidence of a current, maintained real-time feed. Do not build live incident integration on that record. https://dados.gov.pt/pt/datasets/prociv-ocorrencias-em-aberto/
- Emergency service locations and operational readiness must be separate. A mapped fire station, police station, hospital or ambulance base does not prove that a crew or unit is currently available. Sensitive facilities, protected response sites and operational resource positions require disclosure review.

### 13.4 Data readiness decisions

- **Proceed to technical testing:** IP national road geometry, IP national rail geometry, DGT 1:200 000 transport network, EuroGlobalMap national overview, TML GTFS-derived stops/routes/shapes, ERSAR Dados+ public indicators.
- **Discovery only pending terms or validation:** Turismo de Portugal marina/port GIS layers, APA urban-waste management zones, APA ETAR datasets, DGEG natural-water capture points.
- **Dated/local examples only:** Cascais fire-brigade stations and Oeiras CP stations.
- **Do not treat as live:** ProCiv open-occurrences catalogue record last updated in 2021.
- **Still missing:** a verified nationwide register of fire, police, ambulance and emergency facilities; national current waste-bin and recycling-point locations; current passenger and freight port service inventory; detailed national public transport stop/route/timetable feeds outside the operators that publish them.

### 13.5 Next verification tasks

1. Download and inspect the IP road and rail Shapefiles, record schema, topology, geometry quality, network status attributes and version dates.
2. Compare the DGT regional transport layer and EuroGlobalMap island coverage with IP geometry without treating small-scale lines as navigation-grade.
3. Inspect the full TML GTFS feed, including agency, routes, trips, stop_times, calendar, calendar_dates, shapes and feed validity. Check whether real-time feeds are separately available and licensed.
4. Inspect the Turismo de Portugal marina and port layers, query their attributes and metadata, and identify the applicable reuse policy.
5. Resolve the APA ETAR licence conflict against the actual authoritative resource and establish whether the 2021 data has been superseded.
6. Ask APA only if the urban-waste management-zone dataset remains valuable after a technical inspection and the licence is still unclear.
7. Identify current official emergency-facility directories and operational alert feeds. Treat emergency incidents as a separate live-data workstream with explicit freshness and source status.
8. Build a national port and maritime-service source matrix covering mainland, Azores and Madeira.


## 14. Postal services, public amenities, culture, recreation and public institutions

Research checked on 29 December 2026.

### 14.1 Postal network and parcel services

- **CTT geographic services:** CTT offers licensed address and geospatial databases, including postal codes, streets, door numbers, dwellings and coordinates associated with mailboxes. Delivery is by secure file transfer, usually quarterly, with alternative frequencies negotiable. This is a commercial licensing route, not an open-data source. Coordinates identify the mailbox associated with an address and may not precisely identify a building entrance, especially in rural areas. https://www.ctt.pt/empresas/marketing-publicidade/servicos-geograficos/
- **Postal establishments:** CTT's 2025 integrated report describes a national dataset of postal establishments with type, name, address, municipality, parish, services, opening hours and coordinates. It reports 97.4% of the population within 6 km of the nearest postal establishment. The report confirms the existence of structured records, not an open licence for reuse. https://www.ctt.pt/dA/9bbe13cb6c79c812f194fe28b278797b/ficheiro/Relat%C3%83%C2%B3rio_Integrado_2025_20260318_VF.pdf
- **Letter boxes:** ANACOM's 2017 decision requires CTT to disclose public letter-box locations, last collection time by weekday and accepted postal service types, and to keep the information updated. It recommends a downloadable complete listing. This is a regulatory disclosure obligation, but CMR must inspect the current CTT publication and its terms before automated extraction or redistribution. https://anacom.pt/render.jsp?contentId=1409003

**Assessment:** CTT's own data appears to contain the attributes CMR needs. Letter-box information has a specific public disclosure basis. A separate written request may be useful for machine-readable access and reuse terms, but should follow inspection of the current public listing.

### 14.2 Public toilets, drinking fountains and street amenities

- **Lisbon public toilets:** the municipal open-data catalogue provides GeoJSON under CC0. Its catalogue was updated on 18 November 2026 and states a bimonthly update cadence. Verify the source layer's actual last data update, opening status, access restrictions, fees and accessibility before display. https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias
- **Lisbon water points:** the municipal catalogue provides a CC0 dataset identifying water points by type, updated 18 November 2026, with a stated bimonthly cadence. A mapped water point is not proof that water is potable, currently flowing or publicly accessible. Store drinking-water confirmation separately. https://dados.cm-lisboa.pt/dataset/elementos-de-agua
- **Coimbra public-space facilities:** the catalogue includes buildings, public toilets and kiosks in CSV and Shapefile formats, but the licence is unspecified and the dataset was last updated 22 October 2024. Treat it as a discovery lead until reuse permission and currentness are confirmed. https://dados.gov.pt/pt/datasets/edificacoes-em-espaco-publico/
- **Lisbon street equipment:** a municipal ArcGIS FeatureServer exposes street lamps, automatic public toilets and kiosks. Technical query access is visible, but this alone does not establish a reuse licence or permission to redistribute. https://services.arcgis.com/1dSrzEWVQn5kHHyK/ArcGIS/rest/services/Equipamentos_EspacoPublico/FeatureServer

**Assessment:** municipal data can support useful amenity mapping, but national coverage requires a municipality-by-municipality source audit. Potability, opening hours, accessibility and maintenance status need their own verification.

### 14.3 Libraries and mobile library services

- **DGLAB / Rede Nacional de Bibliotecas Públicas (RNBP):** the official network page reports 494 municipal public libraries across 266 municipalities and 70 mobile libraries. It provides a map and lists in Excel/PDF. The page was updated 29 July 2024, so current totals and individual operating status need a fresh check. https://bibliotecas.dglab.gov.pt/pt/Bibliotecas/Paginas/default.aspx
- **RNBP search service:** the government service allows search by name, type, municipality and district and returns location and contact information. Its service page was updated 19 October 2026. https://www.gov.pt/servicos/consultar-a-rede-nacional-de-bibliotecas-publicas
- **Open statistical data:** DGLAB published RNBP statistical datasets for 2019–2024 on dados.gov.pt in April 2026. These are useful for service context but do not replace geocoded branch and mobile-stop locations. https://bibliotecas.dglab.gov.pt/pt/noticias/Paginas/RNBP-na-Plataforma-Dados-Abertos-Administracao-Publica.aspx

**Assessment:** a national library directory exists and is a strong starting point. Mobile libraries require route, timetable and stop data from the responsible municipality; a static library point does not describe that service.

### 14.4 Museums and cultural venues

- **Cultural Heritage Geoportal:** the public geoportal provides georeferenced legally protected heritage in mainland Portugal, with links to inventory records. Its current geographic scope must be read layer by layer; do not assume every heritage or museum layer covers the autonomous regions. Public viewing does not itself grant bulk-reuse rights. https://www.patrimoniocultural.gov.pt/geoportal-do-patrimonio-cultural/
- **Lisbon museums:** the municipal open-data catalogue provides a museums GeoJSON dataset under CC0. It is local and should be cross-checked against current opening, operator and visitor-access information. https://dados.cm-lisboa.pt/dataset/museus
- **Património Cultural 360:** offers public discovery of museums, palaces, monuments and archaeological sites. High-resolution originals may be requested for research, technical or conservation purposes; this is not blanket permission to reuse imagery in CMR. https://360.patrimoniocultural.gov.pt/

**Assessment:** combine the national heritage inventory with museum/operator directories and municipal datasets. Separate a legally protected asset from a visitor venue, and separate a venue's existence from current public opening.

### 14.5 Walking, cycling, hiking and nature routes

- **Turismo de Portugal SIGTUR Turismo de Natureza service:** exposes separate line layers for major walking routes, ecopistas and other walking routes; major cycling routes, EuroVelo, cycling ecopistas, other cycling routes; and BTT centres. It supports JSON, GeoJSON and PBF queries. This is a strong technical discovery source, but the service endpoint does not by itself establish the reuse licence, completeness, update cadence or operational status. https://geo.turismodeportugal.pt/server/rest/services/TDP/SIGTUR_TurismoNatureza/MapServer
- **Layer metadata:** the major walking routes layer is polyline geometry and supports feature queries. This can provide route geometry for research, but route status, surface, accessibility, seasonal closures, waymarking and landowner permissions need separate validation. https://geo.turismodeportugal.pt/server/rest/services/TDP/SIGTUR_TurismoNatureza/MapServer/1
- **Turismo de Portugal route standards:** its published characterisation guidance recommends fields such as start/end points, coordinates, distance, circular/linear type, difficulty, estimated duration, ascent/descent, maximum/minimum altitude, surface, bicycle type and recommended season. These are useful CMR schema candidates, not a licence for source content. https://business.turismodeportugal.pt/SiteCollectionDocuments/portuguese-trails/requisitos-caraterizacao-percursos.pdf
- Route data must distinguish official certified routes, maintained municipal routes, EuroVelo sections, ecopistas, informal tracks and user-submitted routes. A line on a map does not prove a legal right of passage or that a path is currently open.

**Assessment:** SIGTUR is a promising national discovery layer for walking and cycling. CMR still needs authoritative local verification, especially for temporary closures, land access, surface and safety.

### 14.6 Police, courts and justice facilities

- **PSP public-facing units:** the official “Onde estamos” directory provides unit names, addresses, postcodes, localities and contact details, with district filtering. It includes a mixture of public-facing stations and administrative/specialist units. CMR should include only facilities intended for public access or necessary public contact, not operationally sensitive units or tactical details. https://www.psp.pt/Pages/onde-estamos.aspx?lang=en
- **Justice equipment map:** the Ministry of Justice's DGPJ map provides location discovery for courts, arbitration centres, prisons, justices of the peace, forensic medicine facilities and registry/notary services. It says location/contact information is updated regularly. Public visibility does not establish an open bulk-reuse licence. https://justicanomapa.justica.gov.pt/
- A national, current, openly licensed point register for GNR posts, fire stations and ambulance bases was not established in this research pass. Official directories and local authority sources need to be cross-checked, with sensitive operational sites excluded.

**Assessment:** official public directories exist for PSP and justice services. A documented public API, bulk export and reuse licence remain to be confirmed. Emergency response facility mapping remains a separate controlled workstream.

### 14.7 Updated readiness decisions

- **Promising and technically accessible:** DGLAB RNBP directory and lists; Turismo de Portugal walking/cycling GIS service; Lisbon CC0 public-toilet, water-point and museum datasets; PSP public directory; Justice equipment map.
- **Public disclosure or commercial route, not open data:** CTT postal establishment and mailbox data; CTT geospatial address services.
- **Local discovery only pending terms or validation:** Coimbra public-space facilities; Lisbon ArcGIS street-equipment service; municipal route and amenity datasets.
- **Do not assume operational status:** mobile libraries, walking/cycling trails, toilets, drinking fountains, museums, police units and public buildings.
- **Still unresolved:** nationwide open data for postal points, public toilets, drinking fountains, libraries including mobile stops, museums and cultural venues, sports/recreation facilities, GNR/fire/ambulance facilities and public Wi-Fi.

### 14.8 Next verification tasks

1. Inspect CTT's current public letter-box search/listing and determine whether a complete downloadable dataset is available under explicit reuse terms. If not, prepare a narrow request for a machine-readable feed and reuse conditions.
2. Obtain the current DGLAB RNBP Excel lists, compare their coverage with the 494-library/70-mobile-library summary, and identify whether coordinates and mobile routes/stops are supplied.
3. Inspect the SIGTUR walking/cycling layers, fields, coverage and metadata; compare with EuroVelo and municipal/regionally maintained route registers.
4. Test the Lisbon CC0 toilets, water-points and museum datasets. Record feature IDs, source timestamps, opening/access status and accessibility attributes. Do not equate water-point presence with potable water.
5. Resolve Coimbra's public-space dataset licence before reuse and inspect its data age.
6. Determine whether PSP and Justice map records can be exported or queried in a permitted machine-readable format. Restrict CMR records to public-facing services.
7. Identify authoritative GNR, fire-brigade and INEM facility directories, with an explicit public-disclosure review.
8. Build a reusable municipal amenity checklist covering toilets, fountains, benches, shelters, playgrounds, lighting, public Wi-Fi, recycling points, kiosks and public buildings.


## 15. Data-provider correspondence and permission workflow

Written communication with public authorities, operators, municipalities, data publishers and rights holders is an approved part of the long-term CMR research plan. It can begin well before implementation. Early clarification is useful because legal review, data-sharing agreements, procurement, technical onboarding and approval processes may take months.

### 15.1 When to contact a provider

Contact should follow a documented source assessment. A request is justified when:
- A dataset appears essential but has no explicit reuse licence.
- A public map or directory exists, but machine-readable access or bulk export is unclear.
- Data is available commercially and a project-specific licence or non-commercial arrangement may be possible.
- A source needs clarification about update frequency, coverage, accuracy, attribution or permitted caching.
- An authoritative dataset is incomplete, stale or missing a region.
- A future production integration will require an API key, technical agreement, feed subscription or data-sharing agreement.

Do not contact providers merely to ask for information already clearly documented. Do not request personal data, protected records or sensitive infrastructure details.

### 15.2 Contact register

Maintain a correspondence register in project documentation or a dedicated tracked file. Each entry should include:
- Provider and responsible department.
- Dataset, service or subject.
- Reason for contact and evidence of the gap.
- Exact questions to resolve.
- Requested format and geographic coverage.
- Intended CMR use, including display, caching, transformation and redistribution.
- Expected update frequency and service expectations, if relevant.
- Licence, attribution, fees, restrictions and required agreements.
- Contact channel and official contact details.
- Draft status, owner approval, sent date and sender.
- Provider response date, reference number and named contact where appropriate.
- Outcome, conditions, expiry/review date and linked evidence.
- Follow-up date and responsible person.

Never record credentials, private personal data or unnecessary personal contact details in the public repository. Keep confidential correspondence and agreements in an appropriately restricted location. Public documentation should record only the decision, conditions and non-confidential references.

### 15.3 Drafting and approval process

1. Research identifies a specific data gap and records source evidence.
2. Prepare a concise, provider-specific message in the appropriate language.
3. Explain that CMR is a developing, non-commercial project if that remains accurate at the time of contact. Do not promise future commercial terms or imply official endorsement.
4. Ask separately about access, technical format, update frequency, licence, attribution, caching, transformation, public display, redistribution and fees.
5. Include only the minimum project description needed.
6. Present the draft to the project owner for review.
7. The project owner sends the message or explicitly authorises another sender. No message is sent automatically.
8. Record the sent date and response, then translate the response into explicit source-use conditions.
9. Do not ingest or publish restricted data until permission or licence is documented and approved.
10. Recheck permissions before material changes in use, redistribution, commercial status or data processing.

### 15.4 Contact priority

Prioritise requests by dependency and lead time.

- Priority A, foundational: national address/building data, administrative and transport networks, essential facility directories, official live transport/disruption feeds and core mapping licences.
- Priority B, high-value coverage: public amenities, libraries, healthcare, education, emergency facilities, ports, trails, environmental hazards and island-specific datasets.
- Priority C, enrichment: detailed opening hours, facilities, historical archives, specialist local records, imagery, cultural content and optional commercial services.

### 15.5 Current correspondence candidates

These are research candidates, not messages already sent.

| Provider | Subject | Reason to contact | Trigger |
|---|---|---|---|
| CTT | Letter-box and postal-establishment bulk data | Confirm machine-readable access, update frequency and reuse conditions | After current public listing and terms are inspected |
| INE | CE-SIG underlying facility datasets | Confirm export/API, source licences, coverage and refresh | After CE-SIG technical testing |
| DGLAB | RNBP branch and mobile-library records | Confirm current complete list, coordinates, mobile routes/stops and reuse | After published lists are compared |
| Turismo de Portugal | SIGTUR walking/cycling and marina layers | Confirm licences, completeness, update cadence and redistribution | After schema and coverage inspection |
| PSP / DGPJ | Public directory and justice-map data | Confirm bulk export/API and reuse conditions | After export options are tested |
| Municipalities | Public toilets, fountains, Wi-Fi, sport, recreation and street amenities | Fill verified local coverage gaps | After municipal source audit |
| APA / ERSAR / regional authorities | Water, wastewater, waste and bathing-water data | Resolve licence, freshness and island gaps | Only for datasets retained after technical review |
| IPMA | Weather and warning API | Confirm intended-use requirements, attribution and production access | Before integration planning or use beyond permitted testing |
| ANACOM / telecom operators | Connectivity coverage | Clarify resolution, methods and redistribution | After resource-level licence review |

The project owner has stated that they are willing to write to providers when the relevant stage is reached. Prepare the correspondence plan and drafts in advance, then present them for owner review. The project owner sends the approved message unless they explicitly authorise another sender. No message is sent automatically. The development timeline is not a reason to postpone identifying permission dependencies.

### 15.6 Approval and status vocabulary

Use these statuses only for the provider-correspondence workflow. They do not replace the source-assessment states in section 5:
- research-needed
- technical-test
- draft-needed
- draft-ready
- owner-review
- approved-to-send
- sent
- awaiting-response
- clarification-needed
- permission-granted
- permission-denied
- restricted-use
- no-response
- closed

Approved-to-send means the owner authorised sending that specific message. It does not authorise data ingestion, publication or production integration. Permission-granted must link to the actual written permission or licence and its conditions.

## 16. Fuel stations and public electric-vehicle charging

Research checked on 29 December 2026.

### 16.1 Road-fuel stations and prices

- **DGEG public fuel-station inventory:** the national open-data catalogue lists "Postos de Abastecimento de Combustíveis para Veículos Rodoviários" under CC BY 4.0. It covers public and cooperative road-fuel stations in mainland Portugal. The catalogue record was updated on 30 December 2024 and does not document temporal coverage. This date does not prove that the underlying station inventory was refreshed then. https://dados.gov.pt/pt/datasets/postos-de-abastecimento-de-combustiveis-para-veiculos-rodoviarios/
- **DGEG geographic service:** the PACVR ArcGIS MapServer and FeatureServer expose a point layer for mainland road-fuel stations. The layer supports JSON, GeoJSON and PBF queries. Visible fields include brand, latitude, longitude and identifiers. The service item states CC BY, while the catalogue states CC BY 4.0. Confirm that the exact endpoint and attributes are covered by the catalogue licence before reuse. https://servergeo.dgeg.gov.pt/arcgis/rest/services/Visualizadores/PACVR/MapServer and https://servergeo.dgeg.gov.pt/arcgis/rest/services/Visualizadores/PACVR/FeatureServer
- **DGEG Preços dos Combustíveis Online:** the official portal provides station name, type, district, municipality, price, brand, fuel type and last-update information, with CSV export. DGEG states that this information is free to reuse if DGEG is identified as the source, the date and time of the latest price update are shown, and the information is reproduced faithfully. The wider website content remains protected by copyright. Apply the reuse statement only to the specified fuel information, not to unrelated site content, branding, presentation or software. https://precoscombustiveis.dgeg.gov.pt/estatistica/postos/ and https://precoscombustiveis.dgeg.gov.pt/apresentacao/
- **Price provenance:** station operators are responsible for reporting price updates. DGEG says price changes must be communicated before taking effect and published with the relevant date and time. Retain the per-record update timestamp and do not imply that DGEG independently measured the price. https://www.dgeg.gov.pt/pt/areas-setoriais/energia/planeamento-energetico-e-seguranca-de-abastecimento/enquadramento/estatistica/

**Assessment:** DGEG is a strong mainland starting point for station discovery and price comparison. The inventory is mainland-only. No equivalent verified, openly licensed national point inventory for the Azores and Madeira was established in this pass. Treat the 2024 catalogue record, live price portal and geographic service as separate resources with separate freshness and reuse checks.

### 16.2 Public electric-vehicle charging

- **MOBI.Data and the National Access Point:** MOBI.E aggregates static and dynamic data reported by public charging-point operators and transmits it to Portugal's National Access Point, managed by IMT. The portal distinguishes the total public network reported to the national system from the subset connected to MOBI.E's own management platform. https://www.mobie.pt/portal-de-dados-mobi.e and https://data.mobie.pt/
- **National integration status:** MOBI.E reported on 9 October 2026 that the first operators previously outside its management platform had completed integration tests, while other integrations were still being completed. Do not assume that a national-network label proves every operator feed is complete, current or equally detailed. https://www.mobie.pt/en/noticias-e-imprensa/primeiros-operadores-nao-ligados-a-mobi.e-passam-a-integrar-a-plataforma-de-dados-da-mobilidade-eletrica
- **Technical data requirements:** MOBI.E Technical Rule 1/EADME/2026 defines static fields including operator, station location, GNSS coordinates, address, opening hours, vehicle compatibility, parking capacity and accessible parking, payment methods, connectors, connector types, power and related services. Dynamic fields include operational status, availability and ad-hoc price. https://data.mobie.pt/files/documents/0a50a38ce1b9-regra-tecnica-1-eadme-18052026.pdf
- **Update limits:** static data must be updated when a change occurs and no later than 24 hours after the change. Dynamic data must be updated when a change occurs and no later than one minute after the change. These are operator-to-aggregator reporting requirements, not a guarantee of equivalent latency in CMR. Monitor actual retrieval time, source timestamp, missing updates and feed health.
- **Interoperability:** the technical rule identifies DATEX II API links without authentication and OCPI as permitted operator-to-aggregator exchange methods. These are upstream obligations and formats. CMR must use the authorised public access route and confirm endpoint stability, terms, volume limits and caching rights before production integration.
- **Network scope:** MOBI.Data provides a national view of public charging infrastructure and a more detailed real-time view of the MOBI.E-connected network. Preserve that distinction. A point may be known nationally while live status, tariffs or connector details remain unavailable or stale. https://data.mobie.pt/ and https://www.mobie.pt/portal-de-dados-mobi.e/mobi.data

**Assessment:** the national public charging data framework is stronger than the earlier picture of a partial MOBI.E-connected network. Prioritise the National Access Point/EADME route while separately tracking the connected-network subset and incomplete operator integration. Never convert missing status into an available charger.

### 16.3 Fuel and charging record requirements

For every station or charging location, distinguish:
- Physical site, individual pump or charging station, charging point, connector and parking bay.
- Fuel or energy type, connector compatibility, rated power and supported vehicle class.
- Public, cooperative, private, restricted, fleet-only and customer-only access.
- Opening hours, staffed status, services, payment methods and accessibility.
- Published price, effective time, source update time, retrieval time and confidence.
- Static inventory, live operational status, live availability and user-reported information.

Do not infer pump layout, fuel grade, connector availability, vehicle compatibility, live queue length or free parking from a station marker. Do not show a stale or unknown price as current. Keep station closure and temporary equipment outage separate.


## 17. Accessibility, public Wi-Fi, markets and cemeteries

Research checked on 29 December 2026.

### 17.1 Physical accessibility and accessible journeys

- **Plataforma +Acesso / Acessibilidade 360:** the Instituto para os Direitos das Pessoas com Deficiência describes a public application covering Citizen Shops, hospitals, health centres, employment services, tax offices, municipalities, Social Security, schools, universities and cultural spaces. It provides accessible routes from reserved parking or public transport stops, building entrance and indoor navigation, and accessibility information for visual, hearing, intellectual and motor needs. The official page was updated on 4 November 2025. https://idipd.mtsss.gov.pt/app-acessibilidade-360
- **Live reserved-parking information:** the INR practical guide describes +Acesso as supporting real-time free/occupied information for reserved parking spaces. Treat this as a capability to verify against current coverage and source timestamps, not as a nationwide feed proven complete in this research pass. https://www.inr.pt/documents/11309/48776/Guia%2BPr%C3%A1tico%2B-%2BDireitos%2Bdas%2BPessoas%2Bcom%2BDefici%C3%AAncia_mar%C3%A7o_2026/2fd3cc05-baff-4291-a148-981551ace18b
- **Reuse status:** the public application demonstrates that structured building, entrance, indoor-route, accessible-parking and public-service accessibility information exists. The reviewed public pages do not establish an open-data licence, public API, bulk export or permission for CMR to republish the underlying records. Treat it as a high-priority institutional data-access lead, not an accepted dataset.
- **Physical street accessibility remains fragmented:** no complete, openly licensed national inventory of dropped kerbs, tactile paving, footway widths, gradients, crossing accessibility, obstruction-free widths, accessible pedestrian signals and step-free links was established in this pass. Municipal public-space datasets and local accessibility plans need individual checks.
- **Digital accessibility is separate:** the 2026 municipal digital-accessibility dataset evaluates municipal websites and pages. It does not describe physical access to buildings, pavements or transport. https://dados.gov.pt/pt/datasets/acessibilidade-digital-nos-municipios-portugueses-1-a-edicao-2026

**Assessment:** +Acesso/Acessibilidade 360 is a significant source lead for accessible public-service journeys, including indoor navigation. Investigate a formal data-sharing or API route before duplicating its records. Public street-level accessibility still requires local collection, municipal datasets and field verification.

### 17.2 Public Wi-Fi

- **Porto Free-WiFi access points:** Porto's open-data portal publishes a CSV of access-point locations in the Porto Free-WiFi network under CC0. It was published on 4 September 2026 and the catalogue shows an update on 1 October 2026. Its description says GPS coordinates are included, but the catalogue's "Georreferenciado" field says "Não". Inspect the CSV schema and coordinate quality before treating it as mappable. https://dadosabertos.cm-porto.pt/dataset/urban-platform-ap-location
- **Coverage limits:** the record is specific to Porto. Its update frequency is "as needed". An access-point coordinate does not establish that the network is currently broadcasting, that a user can authenticate, that coverage extends across the surrounding area or that service is free without conditions.
- **National coverage:** no national, openly licensed point register of public Wi-Fi access points was established in this pass. ANACOM's fixed, mobile and satellite coverage datasets describe telecommunications availability, not municipal or venue Wi-Fi hotspots. Keep these concepts separate.

**Assessment:** Porto provides a useful local discovery source under CC0, subject to resolving the coordinate-metadata inconsistency and validating operational status. National Wi-Fi mapping needs a municipality and venue-provider audit.

### 17.3 Markets, fairs and cemeteries

- **Lisbon markets:** the municipal open-data portal provides a GeoJSON dataset under CC0. The catalogue shows a bimonthly update cadence and an update on 18 November 2026. Confirm the underlying layer's actual data date, market status, opening days, operating hours and whether temporary market locations are represented. https://dados.cm-lisboa.pt/pt_PT/dataset/mercados
- **Cascais fairs and markets:** the municipal GeoCascais dataset is listed under CC BY 4.0 and was updated in the national catalogue on 28 December 2026. It is local to Cascais and its metadata does not specify temporal coverage or update frequency. https://dados.gov.pt/pt/datasets/feiras-e-mercados-2
- **Lisbon cemeteries:** the municipal portal provides a GeoJSON dataset under CC0, with a stated bimonthly catalogue update and a latest catalogue update of 18 November 2026. Verify whether geometry represents whole cemetery sites, entrances or internal areas. Public mapping should focus on visitor access, entrances, opening information and facilities. Do not expose personal burial or grave records unless separately authorised and lawful. https://dados.cm-lisboa.pt/dataset/cemiterios
- **National coverage:** these examples establish useful local source patterns, not a national cemetery, market or fair inventory. Search municipal open-data catalogues, municipal GIS portals and official facility directories across mainland Portugal and both autonomous regions.

**Assessment:** municipal open-data portals provide concrete, reusable starting points for markets and cemeteries. Extend the municipal audit to fairs, weekly markets, covered markets, market halls, cemeteries and crematoria. Keep venue geometry separate from opening schedules and event calendars.

### 17.4 Updated readiness decisions

- **Promising mainland source:** DGEG road-fuel station inventory, CC BY 4.0, with a separate live price portal and CSV export. Verify the exact geographic-service licence and station freshness.
- **Strong national framework:** MOBI.E/EADME and the National Access Point for public charging data. Track the difference between total reported network and MOBI.E-connected live data, and verify actual integration completeness.
- **High-value integration lead:** Plataforma +Acesso/Acessibilidade 360. Underlying data reuse and machine access remain unconfirmed.
- **Local open data:** Porto Free-WiFi access points (CC0), Lisbon markets (CC0), Lisbon cemeteries (CC0), Cascais fairs and markets (CC BY 4.0).
- **Unresolved national gaps:** fuel-station inventory for the autonomous regions; nationwide physical pedestrian accessibility; public Wi-Fi hotspots; complete markets/fairs and cemetery inventories.

### 17.5 Next verification tasks

1. Inspect the DGEG PACVR downloadable resource and ArcGIS layer fields, compare feature counts and dates, and confirm whether CC BY 4.0 covers the exact service endpoint and attributes.
2. Test the DGEG CSV export for station identifiers, fuel types, price timestamps, opening hours and available services. Confirm permitted automated retrieval and update frequency before building an integration.
3. Identify equivalent official fuel-station registers for the Azores and Madeira, including municipal licensing responsibilities and public access.
4. Inspect the IMT National Access Point and MOBI.E technical documentation for current production endpoints, formats, availability, access terms and actual operator coverage. Do not rely on third-party endpoint descriptions.
5. Investigate an authorised data-sharing route for +Acesso, including public-service coverage, accessibility attributes, indoor maps, accessible routes, reserved parking status, update frequency, licence and privacy restrictions.
6. Audit municipal datasets for footways, crossings, tactile paving, dropped kerbs, accessible parking, public-building entrances and step-free routes. Record each municipality's coverage separately.
7. Inspect Porto Free-WiFi CSV coordinates, identifiers and fields. Confirm whether the apparent non-georeferenced catalogue flag is a metadata error or whether coordinates are incomplete.
8. Compare Lisbon and Cascais market datasets with municipal calendars and venue records. Identify other municipal market and fair inventories.
9. Audit cemetery and crematorium records across municipalities and autonomous regions. Restrict mapping to public visitor information and exclude personal burial records.

## 18. Protected areas, nature recreation and outdoor facilities

Research checked on 29 December 2026.

### 18.1 Protected-area boundaries and conservation designations

- **National Network of Protected Areas (RNAP):** ICNF publishes the boundaries of protected areas classified under Decree-Law 142/2008. The national catalogue lists the dataset as a High-Value Dataset under CC BY 4.0, with a catalogue update on 13 April 2026. Its metadata still lacks temporal coverage and full documentation. https://dados.gov.pt/en/datasets/rede-nacional-de-areas-protegidas-rnap
- **ICNF geoCATALOGO:** the official catalogue provides RNAP, Natura 2000, Ramsar sites, biosphere reserves, geoparks, biogenetic reserves, geosites, public-interest trees, forest-regime areas, burned areas, fire-risk layers, water points and nature trails. Several layers offer Shapefile, KML, WMS and WFS access. Availability and formats vary by layer. https://geocatalogo.icnf.pt/catalogo.html
- **ICNF reuse conditions:** unless a layer says otherwise, the catalogue makes its geographic information available as open data for free use. Attribution must identify ICNF, the layer name, download URL and download date. ICNF warns that data may contain positional errors and is indicative, not a substitute for current legislation or official administrative information. Access can be changed or withdrawn. https://geocatalogo.icnf.pt/dados/condicoes_utilizacao.pdf
- **DGT SRUP protected areas:** the DGT dataset describes protected-area public utility restrictions in force in mainland Portugal. It is CC BY 4.0 and was updated on 6 March 2026. DGT says the source geometry is based on legally deposited information in SNIT and may be updated when legal boundaries change. Metadata quality is 44%, with missing resource links, documentation, temporal coverage and frequency. https://dados.gov.pt/pt/datasets/srup-areas-protegidas
- **National Ecological Reserve (REN):** DGT publishes the mainland REN public utility restriction dataset. The catalogue record was updated on 22 June 2026. Verify the exact resource, licence, municipal delimitation and legal status before using it as a definitive planning constraint. https://dados.gov.pt/pt/datasets/srup-reserva-ecologica-nacional
- **Forest regime (REFLOA):** ICNF publishes mainland polygons for land under forest regime and land under ICNF jurisdiction or management. The dataset is described as continuously maintained, but its catalogue licence is unspecified. Do not ingest until reuse terms are confirmed. https://dados.gov.pt/pt/datasets/regime-florestal-e-outras-areas-refloa/

**Assessment:** RNAP and the ICNF catalogue provide strong national starting points for protected-area and nature layers. DGT SRUP provides a separate legal-planning view for mainland Portugal. Keep ecological designation, legal restriction, land ownership/management and public access as distinct attributes. A protected area boundary alone does not establish a trail, visitor entrance, permitted activity or current closure.

### 18.2 Nature trails, picnic areas, shelters and campsites

- **ICNF nature trails:** geoCATALOGO includes a "Percursos na natureza" layer with Shapefile, KML, WMS and WFS access. Its metadata is currently shown as unavailable. ICNF reuse conditions apply unless the layer specifies otherwise. Verify geometry, route status, difficulty, access rights, maintenance and update date before publication. https://geocatalogo.icnf.pt/catalogo_tema6.html
- **Turismo de Portugal SIGTUR:** the national tourism GIS service directory includes walking and cycling routes, ecopistas, BTT centres, religious and cultural route themes, marinas and nautical facilities. The service directory confirms that layers exist, but the service listing alone does not establish each layer's licence, completeness, update cadence or operational status. https://geo.turismodeportugal.pt/server/rest/services/TDP
- **Camping and caravan establishments:** a national georeferenced RNET dataset under CC0 has since been identified. See section 20 for its scope, daily update claim and limitations. RNET does not cover every motorhome stopover, picnic area, mountain shelter or informal overnight location.
- **Mountain shelters:** no national open register with verified coordinates, access conditions, capacity, seasonal operation and current maintenance was confirmed. Potential records from ICNF, municipalities, mountain associations and protected-area managers need separate validation.
- **Picnic areas and recreation facilities:** ICNF's generic nature-recreation layers and municipal datasets are promising discovery routes. They do not yet establish national completeness or a uniform definition of a public picnic area.

**Assessment:** protected-area boundaries and nature trails are promising. Licensed camping and caravan establishments have a national RNET source, while motorhome stopovers, picnic facilities, shelters and refuges still require fragmented municipal and regional research. Do not mark an outdoor facility as open, staffed, maintained or accessible from a point record alone.

### 18.3 Required nature and recreation attributes

For each protected area, trail or visitor facility, distinguish:
- Legal designation, managing authority, effective dates and applicable restrictions.
- Public access, permit requirements, seasonal restrictions and temporary closures.
- Trail geometry, direction, surface, distance, gradient, elevation gain, difficulty and accessibility.
- Facility type, capacity where public, opening season, booking method and services.
- Fire restrictions, water availability, weather exposure and emergency access.
- Source, licence, geometry date, retrieval date, verification date and confidence.

Do not expose sensitive species locations, vulnerable habitats or restricted conservation infrastructure where disclosure could cause harm. Do not route users through closed, private or ecologically restricted paths.


## 19. Inland navigation, religious heritage and electricity distribution

Research checked on 29 December 2026.

### 19.1 Inland navigation and river facilities

- **Douro Inland Waterway:** APDL identifies the Portuguese Douro waterway as 208 km long, from the river mouth to Barca d'Alva/Vega Terrón. It is Portugal's only inland waterway included in the Trans-European Transport Network. APDL describes commercial, maritime-tourism, freight, fishing and recreational navigation. https://douro.apdl.pt/via-navegavel-douro/
- **Locks and navigation constraints:** APDL documents five navigation locks, the navigation channel, vessel-dimension limits, marked navigation routes, river quays and depth restrictions. The information is operationally important but must be versioned and checked against current navigation notices and APDL instructions. https://douro.apdl.pt/via-navegavel-douro/canal-de-navegacao/
- **River Information Services (RIS):** APDL operates the RIS Douro portal for navigation-related services. Recreational lock passage requires prior booking through the APDL virtual service desk. Commercial and maritime-tourism requests use the relevant port systems. Some portal functions require registration and access credentials. CMR must not assume that a public webpage grants access to restricted operational data or authorises automated extraction. https://ris.apdl.pt/ and https://douro.apdl.pt/via-navegavel-douro/canal-de-navegacao/navegacao-recreio/
- **Hydrographic charts:** the Portuguese Hydrographic Institute describes the Douro inland-waterway charting project, based on a hydrographic survey, navigation-channel definition, buoyage design and river nautical charts. The page lists chart update dates, including an estuary chart updated in July 2026 and several reservoir charts last updated in 2019 or 2023. It explicitly states that chart cells are copyright protected and reproduction or adaptation requires express permission. CMR must not copy or republish chart cells without permission. https://www.hidrografico.pt/paginas-genericas/dt/dhi/cartografia/via-navegavel-do-douro/
- **Other rivers and water bodies:** DGT's EuroGlobalMap dataset covers the mainland, Azores and Madeira at 1:1,000,000 and includes hydrography, lakes, reservoirs and major dams under CC BY 4.0. It is national overview data, not a navigable-channel or safe-navigation dataset. https://dados.gov.pt/pt/datasets/euroglobalmap-de-portugal-1-1-000-000
- **Public-water lakes and lagoons:** APA provides a mainland dataset for delimitation of public-water lagoons and lakes, with ZIP, WMS and WFS distributions listed as updated on 27 September 2026. Confirm the licence and the exact geographic/legal meaning of each polygon before reuse. https://dados.gov.pt/datasets/lagoas-e-lagos-de-aguas-publicas-de-portugal-continental

**Assessment:** the Douro has a mature institutional navigation-information ecosystem, including APDL operational services and Hydrographic Institute charts. It is the strongest initial inland-navigation case. No equivalent national open operational navigation dataset for all Portuguese rivers was established. Keep navigable waterways, recreational access, legal navigation rights, charted depths, temporary restrictions and live navigation notices separate. Never derive safe passage from general hydrography.

### 19.2 Religious heritage and pilgrimage routes

- **Cultural Heritage Geoportal:** the national platform maps legally protected cultural heritage in mainland Portugal, with links to official inventory records in Ulisses, Endovélico and MatrizPCI. Its layers include classified and pending immovable heritage, protection zones, terrestrial and maritime/submarine archaeology and intangible heritage. The platform is updated continuously, with the November 2026 launch announcement describing daily updates. https://www.patrimoniocultural.gov.pt/geoportal-do-patrimonio-cultural/ and https://www.patrimoniocultural.gov.pt/2026/11/disponibilizado-novo-geoportal-do-patrimonio-cultural/
- **Coverage distinction:** the geoportal's protected immovable and archaeological layers are described as mainland Portugal. Its intangible-heritage information also includes the autonomous regions. Do not assume complete coverage of every church, chapel, monastery, convent, shrine, cemetery, pilgrimage site or active place of worship.
- **Tourism route layers:** Turismo de Portugal's SIGTUR service directory lists Caminhos de Fátima, Caminhos de Santiago, Marian altars, Jewish heritage and Islamic legacy themes. These are useful discovery layers, but their listing does not establish licence, completeness, route access or current signposting. https://geo.turismodeportugal.pt/server/rest/services/TDP
- **Reuse:** the reviewed Cultural Heritage Geoportal pages establish public consultation and record links, not a blanket open-data licence or bulk-reuse permission. Obtain layer-specific terms before extracting or republishing geometry, descriptions, photographs or archival material.

**Assessment:** the Cultural Heritage Geoportal is a strong authority for legally protected heritage, while SIGTUR provides additional cultural and pilgrimage-route discovery layers. A comprehensive religious-site directory still requires diocesan, municipal, parish, tourism and heritage-source checks. Distinguish a protected monument from an active place of worship, a privately managed site and a visitor attraction. Record visitor access and service times only from current authoritative sources.

### 19.3 Electricity distribution infrastructure

- **E-REDES Open Data Portal:** E-REDES provides open datasets under CC BY 4.0. Its portal covers energy consumption, renewable production, electric mobility, distribution-network characterisation, operations and service quality in mainland Portugal. https://e-redes.huwise.com/pages/homepage/
- **Secondary substations (PTD):** the dataset maps medium-voltage/low-voltage distribution transformer substations and includes coordinates, installed capacity, utilisation bands, construction type, contracted capacity, customer counts and generation information. The dataset is available in CSV, JSON, GeoJSON, Shapefile, KML and other formats. The catalogue reports quarterly updates and a latest modification on 26 November 2026. https://e-redes.opendatasoft.com/explore/dataset/postos-transformacao-distribuicao/information/
- **Limitations and security:** E-REDES says some utilisation values are withheld for security, protection or missing-data reasons. It warns that locations and values are approximate, can be omitted or inaccurate, and may change. The dataset is not a contractual network-capacity offer. CMR should use it only for appropriate high-level public information and must not infer exact network topology, protection systems, vulnerabilities or operational dependencies.
- **Network characteristics:** E-REDES publishes a separate network-characteristics dataset with approximate available-capacity information. Its disclaimer says the data does not bind a connection to a specific asset or point and must be confirmed directly with E-REDES for connection decisions. Do not use it to advise on specific connection feasibility. https://e-redes.opendatasoft.com/explore/dataset/caracteristicas-da-rede/
- **DGEG geographic information:** DGEG provides geographic information and download services for energy and geology infrastructure, installations, resources and activities. The service is aligned with INSPIRE metadata and data-service principles. Check the licence and disclosure conditions for each layer individually. https://www.dgeg.gov.pt/pt/servicos-online/informacao-geografica/
- **Generation licensing:** DGEG is responsible for prior control, registration and licensing processes for electricity generation, self-consumption and storage. Its licensing records may help identify authorised generation facilities, but a licence or planned project does not prove that a plant is built, connected or operating. https://www.dgeg.gov.pt/pt/areas-setoriais/energia/energia-eletrica/producao-de-energia-eletrica/

**Assessment:** E-REDES provides a valuable openly licensed view of distribution substations and selected network indicators. It does not provide a complete public engineering model of the electricity grid. CMR should prioritise public-facing energy facilities and high-level infrastructure context, not detailed sensitive network mapping. DGEG remains a source lead for generation and energy installations, subject to per-layer licence and status checks.

### 19.4 Updated readiness decisions

- **Accepted candidate, subject to layer-level validation:** ICNF RNAP boundaries, CC BY 4.0.
- **Promising open catalogue:** ICNF geoCATALOGO layers, with mandatory attribution and positional-accuracy caveats.
- **Accepted candidate, subject to update monitoring:** E-REDES secondary substations, CC BY 4.0, quarterly catalogue cadence.
- **Strong institutional source, restricted reuse:** Douro operational navigation information and Hydrographic Institute charts. Charts require permission for reproduction or adaptation.
- **High-value discovery source:** Cultural Heritage Geoportal. Public consultation is confirmed; bulk reuse permission is not.
- **Unresolved:** complete national inventory of motorhome service/overnight areas, picnic sites and mountain shelters; national public river-navigation datasets beyond the Douro; complete religious-site inventory; per-layer DGEG energy-data licensing.
- **Not suitable for unrestricted publication:** sensitive grid topology, security-relevant electricity assets and restricted navigation data.

### 19.5 Next verification tasks

1. Download the RNAP, Natura 2000, Ramsar and other relevant ICNF layers. Compare geometry coverage with DGT SRUP, autonomous-region portals and the legal designation records.
2. Inspect ICNF nature-trail attributes and compare trail geometry with Turismo de Portugal route layers. Identify duplicate routes, stale routes and missing access restrictions.
3. Use RNET as the national baseline for licensed camping/caravan establishments. Search municipal and regional registers specifically for motorhome service and overnight areas, picnic sites and mountain shelters. Record source and coverage municipality by municipality.
4. Ask APDL which RIS information is publicly reusable, whether any public API or feed exists, and what operational restrictions and update guarantees apply. Do not request restricted credentials.
5. Check the Hydrographic Institute chart metadata and licence for each chart product. Seek written permission before reproducing chart geometry, symbols or derived material.
6. Identify any additional navigable river sections and competent authorities. Do not classify a river as navigable solely because it is mapped as a watercourse.
7. Test Cultural Heritage Geoportal layer exports, service endpoints, geographic scope, attribution and reuse terms. Ask Património Cultural, I.P. for bulk access and licensing clarification if the data is valuable to CMR.
8. Build a religious-site source matrix covering dioceses, municipalities, protected-heritage records, pilgrimage-route managers and regional tourism entities.
9. Inspect E-REDES dataset field definitions, geographic coverage and record dates. Confirm that the intended CMR display is consistent with the portal's security and accuracy caveats.
10. Review DGEG energy layers one by one. Record exact licence, facility status, date, geometry precision and disclosure restrictions before accepting any layer.

## 20. National tourism register, camping facilities and tourism geodata

Research checked on 29 December 2026.

### 20.1 National Register of Tourism Establishments (RNET)

- **RNET public register:** Turismo de Portugal's National Register of Tourism provides public records for tourist enterprises with valid opening titles. Its RNET category includes camping and caravan parks, as well as other categories of tourist accommodation. Individual records can include registration number, establishment name, typology, address, region, contacts, classification status, capacity, operating periods, facilities and operator details. https://rnt.turismodeportugal.pt/RNT/
- **Camping examples:** individual RNET records confirm that camping and caravan parks are represented as a distinct establishment typology. Records can expose useful attributes such as capacity, site area, operator, classification state and closure periods. These are register examples, not evidence that every field is complete for every establishment. https://rnt.turismodeportugal.pt/RNT/RNET.aspx?nr=3000 and https://rnt.turismodeportugal.pt/RNT/RNET.aspx?nr=9147
- **Georeferenced open dataset:** Turismo de Portugal's "Empreendimentos Turísticos – Registo Nacional" dataset is published by Turismo de Portugal in Lisbon's open-data portal under CC0. The portal describes a JSON resource, daily update frequency and a latest update on 26 November 2026. Its metadata says RNET records include name, classification, capacity, location, coordinates, address, operating periods and operator. The dataset's actual resource schema and current update timestamp must be tested directly. https://dados.cm-lisboa.pt/dataset/empreendimentos-turisticos-registo-nacional
- **SIGTUR tourism accommodation layer:** Turismo de Portugal's ArcGIS services expose existing tourist accommodation and registered tourist establishments. One inspected feature for a camping park included capacity, coordinate reliability, municipality, parish, protected-area relationships, contact details, opening year and RNET identifier. This demonstrates that camping facilities can be queried as part of the geospatial register. https://geo.turismodeportugal.pt/server/rest/services/TDP/SIGTur_Internet_Search/MapServer
- **Daily synchronisation and geocoding quality:** Turismo de Portugal says SIGTUR's RNT alphanumeric information is synchronised daily at 04:00 with RNET, RNAL, RNAAT and RNAVT. It also warns that georeferencing for much of RNAL and for RNAAT/RNAVT is automatically derived from addresses and is indicative; the reliability is shown in each establishment's detail. Do not treat all points as surveyed entrances or exact building coordinates. https://business.turismodeportugal.pt/pt/Planear_Iniciar/Ordenamento_Turistico/Sistema_Informacao_Geografica/Paginas/default.aspx
- **New SIGTUR platform:** Turismo de Portugal announced a renewed SIGTUR on 19 November 2026, launched on 16 November. It combines previous applications, adds improved map themes including nature and religious tourism, and provides richer metadata with the open-data area. Recheck service URLs and dataset identifiers against the new platform before building an integration. https://www.turismodeportugal.pt/pt/Noticias/Paginas/sigtur-simplifica-navegacao-reforca-ferramentas-analise-geografica.aspx

**Assessment:** RNET/SIGTUR is now the strongest national starting point for licensed camping and caravan establishments. The earlier conclusion that no national camping register had been identified is superseded. CC0 is explicitly stated for the georeferenced RNET dataset in the Lisbon open-data catalogue; verify that the downloaded resource is the same dataset and that all fields are included in the stated licence. RNET does not establish a complete register of informal overnight parking, motorhome service areas, municipal stopovers or unlicensed/unauthorised facilities.

### 20.2 Tourism data boundaries

Keep these categories separate:
- RNET tourist enterprises, including licensed camping and caravan parks.
- RNAL local accommodation.
- RNAT tourist-entertainment operators and activities.
- RNAVT travel agencies.
- Municipal motorhome service and overnight-stop areas.
- Public picnic areas, mountain shelters and refuges.
- Informal or private overnight parking.

A valid tourism opening title does not guarantee that a site is open today, has vacancies, accepts every vehicle type or permits overnight stays outside its designated areas. Store registration status, classification status, actual operating period, source update time and independent operational verification separately.

### 20.3 Additional energy and water infrastructure context

- **DGEG electricity statistics:** DGEG publishes annual electricity production, availability and installed capacity by technology and NUTS I, including mainland Portugal and the autonomous regions. Its installed-capacity series extends through 2025, and it also publishes installed capacity by municipality. These are statistical tables, not a georeferenced plant inventory. https://dgeg.gov.pt/en/statistics/energy-statistics/electricity/annual-production-and-installed-capacity/
- **APA hydraulic concessions:** APA identifies 295 hydraulic developments associated with 211 concession contracts and provides geographic context, purpose and contract validity, including public supply, hydroelectric generation and irrigation. The page reports that nearly 60% of the identified developments have hydroelectric generation as their main use. This is a valuable national discovery source, but the reviewed page does not itself establish a downloadable open-data licence or an API. https://apambiente.pt/agua/aproveitamentos-hidraulicos-concessoes
- **DGEG geographic data:** DGEG provides an open-data download area and geographic visualiser for energy and geology infrastructure, installations, resources and activities. The service is aligned with INSPIRE metadata principles. The licence and permitted reuse must still be checked for each layer. https://www.dgeg.gov.pt/pt/servicos-online/informacao-geografica/

**Assessment:** national energy statistics and APA's hydraulic-concession inventory improve coverage of energy and water infrastructure context. They do not replace a validated, point-level inventory of operating power stations. Distinguish licensed, under-construction, commissioned, operating, decommissioned and proposed facilities. Do not infer generation from a concession or planning approval.

### 20.4 Verification tasks

1. Download the RNET CC0 JSON resource and inspect schema, record count, coordinate reference, update timestamp, typology values, operating-period fields and closure fields.
2. Compare the RNET dataset against the live public RNET search and SIGTUR feature service. Quantify missing records, duplicate registration IDs and coordinate-reliability categories.
3. Confirm whether the CC0 licence covers the full resource, including operator and contact fields, and retain required source attribution if the provider's terms require it.
4. Identify RNET records specifically typed as camping/caravan parks, including private establishments. Do not treat all RNET establishments as campsites.
5. Search municipal and regional registers for motorhome service areas, authorised overnight parking, picnic sites and mountain shelters. These remain outside the scope of the RNET camping category unless separately registered.
6. Recheck SIGTUR service endpoints and data terms following the November 2026 platform renewal.
7. Inspect APA's 295 hydraulic-development records and concession information. Determine whether downloadable geometry, machine access and reuse terms exist.
8. Compare DGEG installed-capacity statistics with DGEG geographic layers and APA hydraulic developments. Record the different spatial resolution and reference periods; do not force aggregate figures into individual plant records.

## 21. Motorhome service areas, religious directories, DGEG facility layers and public river access

Research checked on 29 December 2026.

### 21.1 Motorhome service areas and overnight facilities

- **CampingCar Portugal database:** the public database separates six POI types: motorhome service areas (ASA), motorhome parks (PA), reserved motorhome parking (PP), general car parks (P), motorhome service stations (ESA) and motorway service areas (ASE). It exposes location, GPS coordinates, service information, photos and user comments. Its downloadable POI files are packaged for navigation devices. A page indexed with an update timestamp of 8 December 2026 reports 540 records across the six categories, with user-submitted comments and photographs. Counts vary between page snapshots, so treat them as volatile catalogue statistics, not a verified national census. https://www.campingcarportugal.com/areasac/areasnv.php?language=PT
- **Data rights and quality:** the database is a community-maintained directory. The reviewed public pages do not establish an open-data licence, an API contract or permission for CMR to bulk copy, cache or redistribute its coordinates, photos, comments or service descriptions. Use it as a discovery and validation lead only until written reuse terms are established. User comments and photographs are evidence submissions, not authoritative confirmation of current services or access.
- **National association link:** the Associação Nacional de Autocaravanismo states that its service-area and informal parking information is provided through a partnership with CampingCar Portugal. This corroborates the database's role in the community ecosystem, but does not grant CMR reuse rights. https://www.ana-autocaravanismo.pt/bd-ccp/
- **Outdoor Routes:** Turismo de Portugal's good-practice guide describes a partnership with the Federação de Campismo e Montanhismo de Portugal to promote the national offer of registered ASA facilities through Outdoor Routes. The platform provides location and service information, occupancy monitoring and online reservations; registration is recommended. The current public page is a JavaScript application. No open licence, public bulk export or documented public API was confirmed. Treat it as an official discovery and potential future permission-contact route, not an accepted machine-readable source. https://business.turismodeportugal.pt/SiteCollectionDocuments/sustentabilidade/guia-boas-praticas-autocaravanismo.pdf and https://outdoor-routes.pt/service-areas/
- **ASA facility model:** Turismo de Portugal's guide describes the core purpose of an ASA as overnight parking and service facilities for water supply and disposal of wastewater and chemical toilets, with other services optional. It also describes requirements such as public-road access, 24-hour reception, service stations, potable water, waste disposal, electricity and internal safety arrangements. CMR should record each service independently and verify actual availability; do not assume every ASA provides every optional facility. https://business.turismodeportugal.pt/SiteCollectionDocuments/sustentabilidade/guia-boas-praticas-autocaravanismo.pdf
- **Legal operating context:** Law 66/2021 amended the Portuguese Highway Code. Article 50-A restricts overnight stays and parking of motorhomes in Natura 2000 areas, protected areas and coastal-plan zones except at expressly authorised locations. Elsewhere, in the absence of a municipal regulation, overnight stays by IMT-homologated motorhomes are permitted for up to 48 hours in the same municipality, subject to the statutory conditions. Article 48 also prohibits camping activities in public space, waste/wastewater disposal outside appropriate systems and occupation beyond the vehicle perimeter. Municipal rules and local signs remain material. CMR must model legal permission, parking, overnight stay and camping activity as separate concepts and must not infer permission from a mapped parking point. https://diariodarepublica.pt/dr/detalhe/lei/66-2021-170083315
- **Classification:** RNET remains the national register for licensed camping and caravan establishments, as documented in section 20. Community ASA directories and Outdoor Routes add a different class of facilities and do not replace RNET. Municipal regulations, protected-area restrictions and current site authorisations determine whether a location may be used for parking, overnight stays or camping.

**Assessment:** there is a substantial national discovery ecosystem for motorhome service areas, but no open, reusable and independently verified national geospatial register was confirmed. RNET, Outdoor Routes and community POI databases cover different facility classes and have different access and reuse conditions. Do not merge them into one undifferentiated "motorhome parking" category.

### 21.2 Religious organisations, parishes and worship sites

- **Conferência Episcopal Portuguesa:** its diocesan directory identifies 20 dioceses grouped into three ecclesiastical provinces, including the dioceses of Angra and Funchal, plus the Military Ordinariate. This gives CMR a national institutional hierarchy and contact-discovery starting point. https://www.conferenciaepiscopal.pt/v1/dioceses/
- **Anuário Católico:** the Catholic directory provides searchable records and lists for dioceses, diocesan offices, parishes, deaneries/archpriesthoods, religious institutes, seminaries, schools, cultural institutions and other Catholic organisations. It states that corrections can be sent to the Episcopal Conference secretariat. The parish listing for Torres Vedras, for example, identifies 20 parishes in that archpriesthood. This demonstrates structured administrative coverage, but does not prove that every parish has one church building or that each listed organisation is a geocoded public visitor destination. https://www.anuariocatolicoportugal.net/ and https://www.anuariocatolicoportugal.net/ficha_arciprestados.asp?arciprestadoid=52
- **Coverage and reuse:** the directory is an institutional source for Catholic administrative entities. The reviewed pages do not establish an open-data licence, bulk export or API. No equivalent verified all-faith national register was identified. Do not generalise Catholic directory coverage to other religious communities.
- **Protected heritage:** use the Cultural Heritage Geoportal and Ulisses records for legally protected buildings and sites, as described in section 19. These cover a different question from whether a building is an active place of worship, open to visitors or used for regular services. The protected immovable-heritage layers are mainland-focused; do not infer equivalent geospatial coverage in the autonomous regions.
- **Entity distinctions:** model religious organisation, diocese, parish, congregation, individual worship building, monastery/convent, shrine, pilgrimage destination, protected monument and visitor attraction as separate entities linked by explicit relationships. A parish name is not a building coordinate. A heritage classification does not establish active worship or public access. Opening hours and service times require current confirmation from the responsible organisation.

**Assessment:** a useful national Catholic directory exists and provides a route to structured parish and institution records. It is not a complete geospatial inventory of worship buildings and does not cover all faith communities. Treat it as a high-priority institutional lead for permission and data-structure discussions, not an openly reusable dataset.

### 21.3 DGEG energy-facility geodata

- **DGEG GIS remit:** DGEG states that it maintains a geographic database and cadastral information for geological, hydrogeological and energy resources, including solar power plants and wind turbines. It also maintains open datasets and provides metadata, visualisation and download services aligned with INSPIRE requirements. https://www.dgeg.gov.pt/pt/areas-transversais/sig-e-ordenamento-do-territorio/sig/
- **Access routes:** DGEG links a geographic information viewer and a dedicated DGEGSIG open-data portal. The public page confirms that vector information can be viewed and downloaded through web services. The portal itself was not inspectable through the current research interface, so no individual layer, schema, endpoint, licence or update cadence is accepted yet. https://www.dgeg.gov.pt/pt/servicos-online/informacao-geografica/
- **Candidate facility classes:** the stated DGEG remit makes solar plants, wind turbines and other energy-resource installations relevant candidates. Each layer needs inspection for whether it represents applications, concessions, licensed projects, constructed facilities or operating installations. Do not treat the existence of a cadastral record as proof of commissioning or generation.
- **Reuse:** the general DGEG page describes open-data services but does not prove that every layer is under the same licence or that all attributes may be redistributed. Record exact per-layer terms, attribution, scale, update date, status definitions and any security-related omissions before acceptance.

**Assessment:** DGEG's GIS database is a stronger source lead than a generic web search for individual renewable-energy facilities. It remains at technical-test status until actual layer metadata, data and licences are inspected. Keep facility status and operational evidence separate.

### 21.4 Public river access and ramps

- **Douro ramp access:** APDL's public FAQ states that the river ramps it discusses are freely accessible, but must remain unoccupied during rescue or emergency operations. Ramps with access control require use of the intercom or contact with the control centre. This is a useful operational rule for the Douro, not proof that every riverbank ramp in Portugal is public or freely usable. https://douro.apdl.pt/en/faq-s-contactos/
- **Detailed facility evidence:** an Autoridade Marítima Nacional search-and-rescue plan for the Douro includes facility records such as Cais de Covelinhas, with coordinates, ownership, structure type, road access, nearby emergency services and a description of its use for small fishing/recreational craft and rescue launching. This is a valuable example of the attributes required for a river-access record. The PDF's date, licence, current condition and permission for reuse must be checked before copying its geometry or content. https://www.amn.pt/DGAM/Capitanias/Douro/Lists/Documentos_AMN/Plano%20de%20Salvamento%20Mar%C3%ADtimo%20-%20Capitania%20do%20Porto%20do%20Douro.pdf
- **Access classes:** distinguish public ramp, public quay, emergency-only ramp, operator-controlled ramp, private marina/club access, fishing access, bathing access and informal bank access. Record owner/manager, legal access, vehicle access, launch type, vessel limits, opening restrictions, fees, emergency reservation, maintenance and verification date.
- **Navigation boundary:** a public launch ramp does not establish that the waterway is navigable, safe, open to a particular craft or available for passage through locks. APDL's current navigation rules and notices remain authoritative for the Douro. General river geometry is not a navigation clearance.

**Assessment:** the Douro provides a useful pilot for linking waterway sections to specific public-access facilities and operational constraints. No national open register of public boat ramps, canoe/kayak launches or river access points was confirmed. Other river basins need separate authority and municipal research.

### 21.5 Updated readiness decisions

- **Discovery only, no reuse permission established:** CampingCar Portugal motorhome POI database.
- **Institutional discovery and potential partnership lead:** Outdoor Routes national ASA platform.
- **Legal source:** Law 66/2021 and the consolidated Highway Code, subject to checking current amendments and municipal regulations.
- **Institutional directory lead:** Conferência Episcopal Portuguesa and Anuário Católico. No open bulk-reuse terms confirmed.
- **Technical-test lead:** DGEG GIS and DGEGSIG open-data portal. Individual layer metadata and licences not yet inspected.
- **Douro-specific operational source:** APDL public FAQ for ramp access and emergency constraints.
- **Facility-level discovery lead:** AMN Douro rescue-plan records. Confirm date, licence and current condition before reuse.
- **Unresolved:** all-faith national worship-site register; national open geospatial register of motorhome service areas; nationwide public river-launch inventory; exact DGEG renewable-generation layer licences and operational-status semantics.

### 21.6 Next verification tasks

1. Ask Turismo de Portugal and the Federação de Campismo e Montanhismo de Portugal whether Outdoor Routes exposes an authorised API, bulk export, update schedule, licence and redistribution permission for ASA locations and service attributes.
2. Ask CampingCar Portugal for its data licence, bulk-use terms, API availability, source provenance, update process, correction workflow and permission for public display and redistribution. Do not copy its photos, comments or POI files before permission is established.
3. Build a municipal legal-rule matrix for motorhome parking and overnight stays. Link regulations to their effective dates, mapped zones and competent authorities. Do not encode the national 48-hour default without checking municipal rules and protected/coastal-area restrictions.
4. Inspect the DGEGSIG portal directly, record each relevant layer's exact name, metadata identifier, geometry, attributes, service endpoint, download formats, licence and update date. Prioritise solar, wind and hydroelectric facilities.
5. Compare DGEG facility layers with DGEG licensing records and public operator information. Establish status semantics before considering any plant operational.
6. Ask the Episcopal Conference whether the Anuário Católico has an authorised structured export or data-sharing route, and clarify update frequency, coverage and reuse conditions.
7. Identify equivalent public directories for other religious communities through their own representative bodies. Keep faith affiliation data limited to public institutional sites and avoid profiling individuals.
8. Build a Douro public-access facility list from APDL and competent maritime-authority records. Confirm current public access, emergency restrictions, ownership and craft compatibility for each point.
9. Search APA, regional hydrographic authorities, municipalities, marinas, canoeing federations and river-basin organisations for public ramps and launch sites beyond the Douro.
10. Keep every unlicensed or unverified source at discovery status. Do not ingest or republish it until permission and data quality are documented.

## 22. Environmental exposure, roadside assets and specialist mobility

This section records research leads for the ten reviewed capability extensions. Source discovery is not blanket permission to ingest, cache, transform or redistribute data. Verify each exact resource, licence, update cadence, geographic coverage and technical access before use. Preserve publisher, resource URL, publication or update date, retrieval date, effective period, format, licence evidence, coverage, limitations and readiness decision.

### 22.1 Street-level air quality

- **APA QualAr:** https://qualar.apambiente.pt/downloads
- **APA air-quality information:** https://apambiente.pt/ar-e-ruido/qualidade-do-ar-0
- **EEA verified air-quality data service:** https://www.eea.europa.eu/en/datahub/datahubitem-view/778ef9f5-6293-4846-badd-56a29c70880d

QualAr provides Portuguese monitoring-station information, pollutants, measurements and related statistics. EEA provides machine-readable historical and current verified measurement data, including Parquet and API access. Assess the exact resource licence and API terms. Retain station type and distinguish roadside from background observations. Station measurements are not street-by-street measurements. Modelled and interpolated values require explicit labels and uncertainty.

### 22.2 Environmental noise

- **APA strategic road-noise maps:** https://apambiente.pt/ar-e-ruido/mapas-estrategicos-de-ruido-git-rodoviario
- **APA agglomeration strategic noise maps:** https://apambiente.pt/ar-e-ruido/mapas-estrategicos-de-ruido-aglomeracoes
- **APA municipal noise maps:** https://apambiente.pt/ar-e-ruido/mapas-municipais-de-ruido-0
- **APA noise-map spatial service:** https://sniambgeoogc.apambiente.pt/getogc/rest/services/Visualizador/END_visualizador/MapServer

Noise sources include road, rail, airport and agglomeration layers. Preserve indicator (including Lden and Ln), reference year, map edition, calculation method, resolution and authority. These are strategic/modelled maps for a defined reference period, not live sound measurements. Coverage and formats vary by authority and resource.

### 22.3 Pedestrian thermal comfort and urban shade

- **Copernicus Land Monitoring Service urban products:** https://land.copernicus.eu/en/use-cases/a-method-to-combat-the-urban-heat-island-effect/a-method-to-combat-the-urban-heat-island-effect
- **Lisbon Metropolitan Area heat-island research dataset:** https://data.mendeley.com/datasets/ypff9pyb6z/1
- **IPMA API:** https://api.ipma.pt/
- **IPMA surface observations:** https://www.ipma.pt/pt/otempo/obs.superficie/index-map-hora-chart.jsp

Potential inputs include tree-cover density, land cover, imperviousness, weather observations and forecasts, and research datasets. Check spatial resolution, time period, validation and licence for each product. Distinguish air temperature, land-surface temperature, shade and derived thermal comfort. IPMA public observations may be provisional and not finally validated. Coarse regional data cannot establish shade at a specific pavement location.

### 22.4 Stormwater drainage and road flooding

- **APA mainland flood-risk dataset:** https://dados.gov.pt/en/datasets/carta-de-risco-de-inundacao-portugal-continental-risco-de-inundacao
- **Flood extent dataset:** https://dados.gov.pt/pt/datasets/carta-de-zonas-inundaveis-portugal-continental-limite-da-area-de-inundacao
- **Flood depth dataset:** https://dados.gov.pt/pt/datasets/carta-de-zonas-inundaveis-portugal-continental-profundidade-da-inundacao
- **APA potentially significant flood-risk areas service:** https://sniambgeoogc.apambiente.pt/getogc/rest/services/SNIAmb/Risco_Inundacao_Potencialmente_Significativas/MapServer
- **Infraestruturas de Portugal conservation context:** https://infraestruturasdeportugal.pt/pt-pt/conservacao

The identified national flood datasets cover mainland Portugal. Confirm resource-level licence, format, update frequency and service availability. Flood-risk and historical extent layers do not establish current road flooding. Detailed drainage asset inventories and maintenance records may require agreements with municipalities and road operators. Research Azores and Madeira separately.

### 22.5 Roadside vegetation and visibility management

- **Infraestruturas de Portugal conservation:** https://infraestruturasdeportugal.pt/pt-pt/conservacao
- **Portuguese Road Network Statute:** https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2015-105652086
- **Porto public tree inventory:** https://dadosabertos.cm-porto.pt/dataset/identificacao-e-caracterizacao-do-arvoredo-do-municipio-do-porto
- **Porto classified tree inventory:** https://dadosabertos.cm-porto.pt/dataset/identificacao-e-caracterizacao-das-arvores-classificadas-no-municipio-do-porto
- **Porto pruning and removal information:** https://ambiente.cm-porto.pt/arvoredo/podas-e-abates

Porto provides local examples, including georeferenced tree records and open formats. The cited tree inventory is not national coverage. A mapped tree does not prove a sight-line obstruction. Obtain road-operator inspection and maintenance records where needed, and retain the responsible authority and survey date.

### 22.6 School streets and school travel environments

- **Lisbon school-street programme:** https://www.lisboa.pt/temas/mobilidade/escolar/mexe-te-pela-tua-cidade
- **Lisbon school surroundings improvements:** https://www.lisboa.pt/temas/mobilidade/escolar/envolvente-das-escolas
- **Braga school mobility interventions:** https://www.cm-braga.pt/pt/0201/home/noticias/item/item-1-20171
- **Braga School Bus programme:** https://www.cm-braga.pt/pt/0201/comunicacao/noticias/item/item-1-8412

These sources establish municipal examples, not a national register. For each school street, verify geometry, operating dates, days, time windows, permitted modes, exemptions, signage, responsible authority and temporary changes. Do not infer active restrictions from school opening hours or expose student travel information.

### 22.7 Cycling network quality and traffic stress

- **EMEL cycling lanes dataset:** https://dados.gov.pt/pt/datasets/cyclinglanes
- **EMEL open-data portal:** https://dados.emel.pt/en_GB/dataset/cyclinglanes
- **EU cycling data overview:** https://op.europa.eu/en/publication-detail/-/publication/789760e5-5e2a-11f1-aa6d-01aa75ed71a1/language-en
- **U-Shift transport research data:** https://ushift.tecnico.ulisboa.pt/data/
- **biclaR planning tool:** https://u-shift.github.io/biclar/

The EMEL dataset includes attributes such as location, width, length, infrastructure type and surface condition; verify the current resource and its attribution/share-alike terms before reuse. National coverage and classification remain incomplete and may rely on OpenStreetMap. A mapped cycleway does not establish safety, comfort or continuity. Any traffic-stress score needs a published methodology, relevant traffic and junction inputs, coverage disclosure and validation.

### 22.8 Shared micromobility

- **GBFS documentation and FAQ:** https://gbfs.org/documentation/faq/
- **GBFS getting started:** https://gbfs.org/get-started/
- **Bird Lisbon feed catalogue entry:** https://mobilitydatabase.org/feeds/gbfs/gbfs-bikr-lisbon
- **Bird Porto feed catalogue entry:** https://mobilitydatabase.org/feeds/gbfs/gbfs-bird-porto
- **Mobility Data Specification:** https://data.transportationops.org/shared-mobility-data

GBFS supports current shared-mobility availability, vehicles, stations, service areas and pricing. It is not a historical trip or maintenance database. MDS is intended for operator/authority data exchange and is not a public trip-history feed. Verify operator terms, feed ownership, licence, polling limits, freshness and permitted retention. Public endpoint accessibility is not blanket reuse permission.

### 22.9 Urban freight consolidation and last-mile logistics

- **SOLFI project:** https://www.opt.pt/en/solfi_eng/

SOLFI provides a Portuguese research and collaboration example involving integrated last-mile logistics. It does not establish that a consolidation centre or service remains operational. No complete national open operational inventory was identified in this research. Verify each facility's current status, operator, location, access conditions, capacity, operating hours and data rights directly with the responsible entity.

### 22.10 Ferry and maritime passenger reliability

- **Transtejo Soflusa GTFS feed catalogue:** https://mobilitydatabase.org/feeds/gtfs/mdb-2921
- **Transtejo Soflusa GTFS feed URL:** https://api.transtejo.pt/files/GTFS.zip
- **TML data coverage:** https://go.tmlmobilidade.pt/hub/docs/coverage
- **GTFS assessment:** https://gtfsscorecard.org/agency/transtejo-soflusa/
- **Historical GTFS research record:** https://zenodo.org/records/18830856

The official feed provides scheduled service data. The reviewed coverage documentation marked GTFS-Realtime service alerts as TBD, and the assessment did not establish a current real-time vessel feed. Recheck the operator's current feed and service status before integration. Distinguish scheduled, predicted, observed and confirmed sailing states. Research mainland, Azores and Madeira operators separately.

### 22.11 Cross-domain readiness rules

- Preserve exact resource-level licence and attribution evidence. Do not infer reuse rights from a portal's general open-data status.
- Record publisher, resource identifier, URL, format, geographic coverage, temporal coverage, publication date, retrieval date, update cadence, licence, permitted use, technical limits and readiness state.
- Keep measured, scheduled, modelled, predicted, reported and historical information distinct.
- Missing data means unknown, not confirmed absence.
- Preserve source editions and historical snapshots where legally permitted.
- Verify coverage separately for mainland Portugal, the Azores, Madeira and Porto Santo.
- Obtain project-owner approval before automated collection, paid services, partner agreements, personal-data processing or production integration.
## 23. Portuguese toll exemptions, reductions and temporary suspensions

This section is the source register for Portuguese toll benefits that depend on territory, vehicle category, professional activity, time or legal status. Toll rules must be mapped to exact motorway sections and effective periods. A motorway name alone is not sufficient to establish the geometry of an exemption.

### 23.1 Alentejo residence and registered-office exemption

- **Law 73-A/2025, Article 203:** https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096
- **Ordinance 131/2026/1:** https://diariodarepublica.pt/dr/detalhe/portaria/131-2026-1078137066

The exemption applies to natural persons residing and legal persons headquartered in the relevant areas:
- A6, from the A2/A6/A13 junction to Caia, for Alto Alentejo and Alentejo Central (NUTS III).
- A2, from the A2/A6/A13 junction to Almodôvar, for Baixo Alentejo and Alentejo Litoral (NUTS III).

The legal condition is residence or registered office. Employment in the region alone is not sufficient. Applicants need an electronic toll-service contract and must request association of the on-board device with the exemption. The application requires vehicle registration evidence or the prescribed leasing documentation. Approval takes effect from the application date and lasts one year. Supporting documents must be resubmitted annually before expiry. Vehicles must use electronic toll lanes on the affected sections.

The statutory area definitions must be represented as versioned territorial boundaries. Do not assume that a municipality's practical travel patterns override the published NUTS III eligibility criteria. If legislation later changes the eligible municipalities or boundaries, preserve both versions and their effective dates.

### 23.2 General toll abolition

- **Law 37/2024, consolidated version:** https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2024-875716621
- **Law 73-A/2025, Article 258:** https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096

Tolls were abolished on legally designated sections of A4 (Transmontana and Marão Tunnel), A13 and A13-1 (Pinhal Interior), A22 (Algarve), A23 (Beira Interior), A24 (Interior Norte), A25 and A28 (selected Litoral Norte sections). From 1 January 2026, the A25 is explicitly toll-free across its entire length. On the A28, the identified sections are Esposende–Antas and Neiva–Darque. For the other motorways, validate the exact legally covered sections against the current consolidated law and concession/road-authority records before publishing route-level claims.

### 23.3 Temporary heavy-vehicle suspensions on A19 and A8

- **Law 73-A/2025, Article 204:** https://diariodarepublica.pt/dr/detalhe/lei/73-a-2025-993270096
- **Law 6/2026:** https://diariodarepublica.pt/dr/detalhe/lei/6-2026-1058701611

Toll collection is suspended for heavy vehicles in toll classes 3 and 4 on:
- A19, São Jorge–Leiria Sul.
- A8, Leiria Sul–Pousos.

The suspension remains conditional on completion of the study concerning traffic effects around the Batalha Monastery. It is not a general exemption for light vehicles or all sections of the A8 and A19. Retain the statutory vehicle classes, exact geometry, study status and conditional end event.

### 23.4 A41/CREP heavy-vehicle toll exemption

- **Decree-Law 155-A/2026:** https://diariodarepublica.pt/dr/detalhe/decreto-lei/155-a-2026-1153967375

From 15 September 2026, all heavy vehicles with at least three axles and a height measured vertically at the first axle of at least 1.1 metres are exempt from tolls on all sub-sections of the A41/IC24 CREP in:
- Freixieiro (A28/A41)–Ermida (A41/A42).
- Ermida (A41/A42)–Picoto (IC2).

This regime replaced the temporary A41 toll suspension established by Article 204 of Law 73-A/2025. The earlier suspension ceased when Decree-Law 155-A/2026 entered into force. Preserve the historical rule and its end date. Do not treat the current A41 exemption as a general exemption for light vehicles or all heavy vehicles on other roads.

### 23.5 Professional goods and passenger transport reductions

### 23.4 Professional goods and passenger transport reductions

- **Ordinance 418/2023:** https://diariodarepublica.pt/dr/detalhe/portaria/418-2023-229857694

The Ordinance defines reductions for eligible class 2, 3 and 4 vehicles assigned to qualifying professional goods transport or public/contracted passenger transport on its specified motorway sections. The underlying reduction is 65% on the sections identified in the Ordinance. An additional 40% discount applies to the resulting toll amount on weekdays from 20:00 to 07:59, Saturdays, Sundays and national public holidays. No additional 40% discount applies on weekdays from 08:00 to 19:59. An electronic toll device and prescribed proof of the qualifying transport activity are required.

This was a route- and time-limited professional regime, not a general discount for every company vehicle or motorway. The sections listed in the Ordinance were subsequently covered by toll abolition measures under Law 37/2024 and its 2026 amendment. Do not treat the 65% and 40% reductions as current savings on toll-free sections. Retain the Ordinance for historical legal reconstruction and recheck its scope if toll collection is reintroduced or the regulation changes.

### 23.5 Motorcycle toll discount

- **Via Verde motorcycle discount:** https://www.viaverde.pt/particulares/apoio-ao-cliente/perguntas-frequentes/perguntas-frequentes?faqId=111&themeId=224
- **Manual-lane exclusion:** https://www.viaverde.pt/particulares/apoio-ao-cliente/perguntas-frequentes/perguntas-frequentes?faqId=305&themeId=224
- **Lusoponte 25 de Abril vehicle classes:** https://www.lusoponte.pt/25-de-abril/informacoes-gerais

Via Verde class 5 motorcycles receive a 30% discount against the class 1 tariff on toll concessions across Portugal, except the Vasco da Gama Bridge. The discount requires a Via Verde identifier and is valid only in automatic toll lanes. Lusoponte confirms the 30% class 5 discount on automatic lanes at the 25 de Abril Bridge. Do not apply it to manual lanes or the Vasco da Gama Bridge.

### 23.6 Lusoponte bridge frequency and payment discounts

- **25 de Abril Bridge:** https://www.lusoponte.pt/25-de-abril/informacoes-gerais
- **Vasco da Gama Bridge:** https://www.lusoponte.pt/vasco-da-gama/informacoes-gerais
- **ViaCard product:** https://www.lusoponte.pt/viacard

Lusoponte offers payment-product discounts that depend on bridge, payment method, vehicle class, crossing count and time band. At the time of this review, the 25 de Abril Bridge schedule included ViaCard discounts of 10% for crossings 1–12, 70% for crossings 13–70 and 100% from crossing 71 in the same calendar month. ViaCard ECO offered 15%, 80% and 100%. Via Verde offered 0%, 70% and 100% for the same crossing bands.

At the time of this review, the Vasco da Gama Bridge ViaCard schedule offered 5% on weekdays from 07:00 to 10:00, 10% on weekdays from 10:00 to 07:00, and 10% at weekends and on public holidays. ViaCard ECO offered 10%, 20% and 20% respectively. These are account/payment-product discounts, not resident or employer-area exemptions. Recheck the concession's current tariff and terms before calculation.

### 23.7 Data and legal-maintenance requirements

For every toll rule, retain the legal act and article, consolidated version, publication and effective dates, exact segment geometry, direction where relevant, vehicle and user eligibility, evidence requirements, time/calendar conditions, calculation order, renewal and termination conditions, source authority and last verification.

Maintain separate states for:
- General toll abolition.
- Individual or company territorial exemption.
- Professional transport reduction.
- Temporary vehicle-category suspension.
- Other concession, subscription or account discount.

Do not confuse a lower tariff, a conditional suspension, an exemption requiring enrolment and a toll-free road. Do not infer entitlement from a user's workplace, employer location, vehicle registration location or electronic toll device alone.

No complete nationwide register of all individual toll benefits should be assumed to exist. Coverage must be established from current legislation, official concession data and toll-provider procedures. Monitor annual budget laws and amendments because territorial boundaries, road sections and benefit periods can change.
### 23.8 Scheduled territorial correction for Moura and Barrancos from 2027

- **Approved OE2027 amendment 2140C, Article 135-A:** https://app.parlamento.pt/webutils/docs/doc.pdf?Fich=92029537-54fd-48b9-8e5a-67e61385dcfe.pdf&Inline=true&path=6148523063484d364c793942556b356c6443397a6158526c63793959566b6c4a544556484c3039464c7a49774d6a63794d4449324d5441774f433951515338354d6a41794f54557a4e7930314e475a6c4c545134596a6b744f475531595330324e3255324d544d344e57526a5a6d55756347526d
- **Presidential promulgation of OE2027, 23 December 2026:** https://www.presidencia.pt/atualidade/toda-a-atualidade/2026/12/presidente-da-republica-promulga-lei-do-orcamento-do-estado-para-2027-e-requer-a-fiscalizacao-sucessiva-de-normas-ao-tribunal-constitucional/

The approved budget amendment moves the municipalities of Moura and Barrancos into the A6 eligibility area and excludes them from the A2 eligibility area. The change is scheduled to take effect with OE2027 on 1 January 2027. Until the final law and consolidated Article 203 are available in the Diário da República, retain this as an approved, scheduled legal change and do not activate it in a live eligibility decision. Preserve the pre-2027 boundary version for historical journeys.

### 23.9 Rejected proposal for a broader Leiria toll exemption

- **Official parliamentary proposal 1013C, Article 134-A:** https://app.parlamento.pt/webutils/docs/doc.pdf?Inline=true&fich=Dossier+de+Acompanhamento+Plen%C3%A1rio+-+24-11-2026.pdf&path=vMiDfZKMCzHBmnLlKHWoNQuCmIDwIK2SAIOXbmOPjtrCmLxErDgmUbEjxbL6PiQzeF4kqZFdxoc%2F9GgdfB9aHRMU4EC0VSaVgjUl0bqH%2FqKkmyB8gK637BaR2ofc3mppUOZvaebSGxdZMWW%2BeuNPSLbmTH9p5TQQpSpzbz1f26ZwxA0we3tLIhp%2BnGwlhdpYTE7qUe3MXux9KThLaPbkr8XpGV7VeeCmHHpzay1Q%2BdB4gqoW9h1BJSf52xzZ2AgYQlTqyL%2BxgmoI43ED%2Fh%2FnKzdi8VKVSYeS0lQyPPBOyX6eKZ%2BgaPrttU9fxvxWKnfDyyJ564PkcP9q8XzIxWOLt13Q9e%2BHfPaTBVxlM7HEXDEe0txaR2qHkdig9pm03FD%2FhvevAUIPqsR6tb%2Bu59ZnY6it9TgnCTFNfKIZw9AZBw4wRfFVi8LCIVporSVAVJ9z#page=63

A proposal to exempt light and heavy vehicles on the A19 and IC36, and on the A8 between Marinha Grande Sul and Leiria Sul, from 1 January 2027 was rejected in plenary on 24 November 2026. It is not an active exemption. The existing temporary heavy-vehicle suspension on the A19 São Jorge–Leiria Sul and A8 Leiria Sul–Pousos remains a separate legal regime under Article 204 of Law 73-A/2025. Do not treat the rejected proposal as a planned or approved change.



## 24. Entertainment, cultural events and audio sources

### 24.1 National Inventory of Festivals, Fairs and Pilgrimages

- Publisher: Direção-Geral da Economia (DGE), with municipal participation.
- Purpose: national georeferenced discovery of festivals, fairs and pilgrimages, with municipalities maintaining event information through a back office.
- Source announcement: https://areadocomerciante.dgae.gov.pt/noticias/a-direcao-geral-da-economia-dge-apresenta-aos-municipios-a-nova-plataforma-do-inventario-nacional-de-festas-feiras-e-romarias.aspx
- Validation required: public data access, export/API availability, resource-level licence, municipal participation, update frequency, historical retention and geographic completeness.
- Do not infer that the inventory contains every cultural or entertainment event in Portugal.

### 24.2 Lisboa Aberta Cultural Agenda

- Dataset: https://dados.cm-lisboa.pt/dataset/agenda-cultural-de-lisboa
- Potential content: structured cultural event records for Lisbon.
- Published format: JSON dataset.
- Published licence: Creative Commons Attribution, subject to confirmation against the current resource metadata and applicable attribution terms.
- Reported update pattern: real-time. Verify the actual resource timestamp and delivery behaviour before operational use.
- Geographic scope: Lisbon dataset, not national coverage.

### 24.3 Lisboa Aberta temporary public-space occupation

- Dataset: https://dados.cm-lisboa.pt/dataset/ocupacoes-temporarias-de-espaco-publico
- Potential content: licensed temporary use of public space for cultural and sports events, filming, shows, demonstrations and other activities.
- Format: GeoJSON.
- Published licence: CC0, subject to current resource metadata.
- Reported update pattern: weekly.
- Use: event geography and potential mobility impacts. This is not a complete event agenda and a permit record does not prove that an event is currently taking place.

### 24.4 Viral Agenda API

- Provider: Viral Agenda.
- API: https://www.viralagenda.com/pt/info/viral-api
- Potential content: event dates, categories, descriptions, places, organisers, artists and locations.
- Access, pricing, commercial use, caching, attribution, geographic coverage and redistribution conditions require direct verification with the provider.
- Do not assume free or unrestricted API access.

### 24.5 vadi.agem

- Provider: vadi.agem.
- Information: https://vadi.agem.pt/en/sobre
- Provider claims broad Portuguese event coverage, including 308 cities and mainland, Azores and Madeira, and advertises API access.
- These are provider claims, not independently established coverage metrics.
- Verify API access, terms, source provenance, event freshness, geographic completeness and redistribution rights before use.

### 24.6 Official venue, municipality and organiser sources

- Candidate sources: municipal cultural agendas, venue programmes, festival organisers, museums, theatres, cinemas, sports organisers and official tourism bodies.
- Record each source separately with resource URL, publisher, format, licence, access method, coverage, update frequency, last successful retrieval and known gaps.
- Do not scrape sites or reuse images, descriptions, audio or event data without confirming the applicable terms.

### 24.7 Music, podcasts, audiobooks and radio provider references

- Apple MusicKit: https://developer.apple.com/musickit/ and https://developer.apple.com/documentation/musickit
- Spotify Developer Policy: https://developer.spotify.com/policy
- Spotify playback reference: https://developer.spotify.com/documentation/web-api/reference/start-a-users-playback
- SPA 2026 Public Performance Minimum Fees: https://www.spautores.pt/wp-content/uploads/2026/01/SPAPublicPerformanceMinimumFees_2026.pdf

These are provider or rights references, not approved data feeds. Review current developer terms, territory, subscription requirements, public-performance permissions, caching, offline and commercial-use conditions before any integration. The Spotify policy page displayed a future effective date of 7 January 2027 during the 29 December 2026 research pass. Recheck the policy after that date; do not treat the future version as already effective.

### 24.8 Shared source requirements

Every event, station, recording, guide or media-provider record must retain source identity, content ownership, licence or provider terms, permitted territories, permitted display and reuse, offline rights, attribution, publication and retrieval times, last verification, update frequency and coverage. Unknown rights or unknown status must remain unknown. Public accessibility does not imply permission to reuse or redistribute.
