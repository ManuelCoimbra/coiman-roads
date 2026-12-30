# Portugal Territorial Data Inventory: Territorial services and economy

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

**Approval boundary:** The actions below are research proposals, not authorisations. Dataset downloads, feature queries, local storage, transformations and provider contact require separate, explicit project-owner approval for the exact scope before they begin. Use metadata-only checks until that approval exists.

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

**Approval boundary:** The actions below are research proposals, not authorisations. Dataset downloads, feature queries, local storage, transformations and provider contact require separate, explicit project-owner approval for the exact scope before they begin. Use metadata-only checks until that approval exists.

No contact is required merely to continue this research. If later technical tests confirm a blocking gap:
- Ask INE about CE-SIG underlying datasets, machine-readable access, export completeness and resource-level reuse.
- Ask regional authorities for island address, building, hazard and bathing-water datasets not available through reusable catalogues.
- Ask APA and regional environment authorities for current beach identifiers, bathing-water status and flood/water datasets with explicit reuse terms.
- Ask DGADR only if an operational update or clarification is needed beyond the published irrigation mapping.
- Ask IPDJ or municipalities if a national sports-facility register cannot be assembled from reusable local sources.
- Ask utility regulators/operators only for safe public service coverage and confirmed public notices, never sensitive network plans.

The project owner will send any required messages. Prepare exact questions and a ready-to-send draft only when the technical gap is demonstrated.


