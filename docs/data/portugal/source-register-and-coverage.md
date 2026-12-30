# Portugal Territorial Data Inventory: Source register, coverage and governance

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
| Sports and natural recreation | Sistema Nacional de Informação Desportiva / Carta Desportiva Nacional (SNID/CDN) | The public portal claims nationwide mapped information on sports facilities and natural recreation/sports spaces, including condition, activities and opening hours. Public visibility does not establish an open licence, API, bulk export or redistribution permission. | National facility discovery and completeness checks after access and reuse review. |
| Public libraries and mobile services | DGLAB / Rede Nacional de Bibliotecas Públicas (RNBP) | Official searchable directory and Excel/PDF lists exist. Current indexed totals conflict with a separate 2024 summary, so counting units and list scope need reconciliation. Statistical datasets for 2019–2024 do not replace geocoded branches or mobile stops. | Validate library entities, branch coordinates, mobile routes/stops and current operation. |
| Emergency facilities | GNR territorial-unit directory; ANEPC fire-brigade directories; INEM | Public-facing directories support facility discovery, but a common open geospatial register, bulk export and reuse licence were not established. Do not infer operational readiness or ambulance availability. | Verify public-facing locations and separate static facilities from operational deployments. |
| Postal facilities | ANACOM GEO.ANACOM postal-services theme; CTT geospatial services | GEO.ANACOM maps universal-service postal establishments, including post offices, postal agencies and letterboxes. ANACOM's regulatory report describes services and opening hours for post offices and agencies. Bulk export and reuse terms remain unverified. CTT offers commercial address/mailbox data. | National postal-facility discovery, subject to licence and machine-access verification. |
| Public Wi-Fi | ANACOM WiFi4EU information; municipal and EU programme records | ANACOM publishes examples of WiFi4EU access points in selected municipalities, including examples in the Azores. No complete national open hotspot register or reusable national feed was established. | Discovery leads only; validate current operation and location with municipalities/operators. |
| Azores regional geography and environment | IDEA; OT Açores WMS/WFS; SRIA; PGRIA 2022–2027 | Regional services include coastal-flood risk, planning, water monitoring, water supply and wastewater themes. Layer coverage, licence and exportability need per-resource checks. | Island-specific environmental, water and planning context. |
| Madeira regional geography and environment | IRIG open-data CKAN; PGRI RAM; regional geospatial portal | Catalogue includes geosites and roads, but road records have different licence states. PGRI RAM provides flood-risk map products. Inspect each resource's licence, version and spatial coverage. | Island-specific roads, geosites, flood-risk and territorial context after validation. |
| National island overview | DGT EuroGlobalMap 1:1 000 000 | CC BY 4.0 transport and hydrographic context covers mainland, Azores and Madeira. Scale is too small for detailed navigation. | National overview and island-coverage cross-check, not route geometry. |
| Protected areas | DGT/SNIT SRUP Protected Areas; ICNF datasets | The SRUP record covers mainland Portugal and states that legal geometry may be updated frequently. Some ICNF datasets have unspecified licences. | Legal protection and land-use restrictions after exact licence and legal-status checks. |
| Flood risk | APA/SNIAmb flood-risk and hazard services | Public records identify national flood-risk products and map services, but some metadata records show unspecified licences and incomplete metadata. | Historical/planning hazard context, never a live flood warning. |
| Water environment and geoscience | APA, SNIRH, SNIAMB and LNEG Open Data / OGC API | Monitoring data and water-quality information are discoverable through official portals. LNEG lists CC BY 4.0 geological and hydrogeological datasets, with collection-specific geographic coverage and scale. Verify exact resource metadata, date and intended-use conditions. | Water bodies, geological context, hydrogeological resources and environmental observations. |
| Forests and wildfire context | ICNF REFLOA, protected-area and forest datasets; ANEPC public information | Some ICNF records have unspecified licences. Coverage and update cadence vary by dataset. | Public forest/land-management context and verified hazard information. |
| Weather and climate | IPMA | Official observations, forecasts and warnings are relevant, but each product has its own access, reuse, attribution and freshness terms. | Weather context and operational alerts through authorised feeds. |
| Energy and charging | DGEG, ERSE, REN, E-REDES, Mobi.E and charging operators | Public reports and coverage data must be separated from sensitive network topology and operator-only telemetry. Charging-point availability and tariffs need current operator evidence. | Public energy context, charging locations, service availability and confirmed disruptions. |
| Water and sanitation utilities | ERSAR and local water/sanitation operators | Regulatory indicators, operator territories and public service notices may be available at different levels. Do not infer a property connection from a service-area polygon. | Service territories, public indicators and confirmed interruptions. |
| Telecommunications | ANACOM GEO.ANACOM and operator coverage publications | ANACOM published fixed, mobile and satellite geographic coverage datasets on dados.gov.pt in July 2026 and states quarterly updates. Its 14 December 2026 update covers Q3 2026. Verify exact resource licence, resolution, schema and service terms. GEO.ANACOM separately includes postal-service layers. Network coverage surfaces are not public Wi-Fi hotspot locations. | General connectivity context, never individual subscription or precise network infrastructure. |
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
- DGT EuroGlobalMap 1:1 000 000: https://dados.gov.pt/pt/datasets/euroglobalmap-de-portugal-1-1-000-000
- Azores IDEA: https://idea.ambiente.azores.gov.pt/
- Azores territorial planning WMS/WFS: https://ot.azores.gov.pt/Informacao-Geografica-WMS.aspx
- Madeira IRIG open data: https://irig-opendata.madeira.gov.pt/
- Madeira PGRI RAM: https://pgri-ram.madeira.gov.pt/
- ANACOM GEO.ANACOM: https://geo.anacom.pt/publico/home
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

