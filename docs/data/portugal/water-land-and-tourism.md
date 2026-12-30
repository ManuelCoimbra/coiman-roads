# Portugal Territorial Inventory: water land and tourism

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

**Approval boundary:** The actions below are research proposals, not authorisations. Dataset downloads, feature queries, local storage, transformations and provider contact require separate, explicit project-owner approval for the exact scope before they begin. Use metadata-only checks until that approval exists.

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

**Approval boundary:** The actions below are research proposals, not authorisations. Dataset downloads, feature queries, local storage, transformations and provider contact require separate, explicit project-owner approval for the exact scope before they begin. Use metadata-only checks until that approval exists.

1. Download the RNET CC0 JSON resource and inspect schema, record count, coordinate reference, update timestamp, typology values, operating-period fields and closure fields.
2. Compare the RNET dataset against the live public RNET search and SIGTUR feature service. Quantify missing records, duplicate registration IDs and coordinate-reliability categories.
3. Confirm whether the CC0 licence covers the full resource, including operator and contact fields, and retain required source attribution if the provider's terms require it.
4. Identify RNET records specifically typed as camping/caravan parks, including private establishments. Do not treat all RNET establishments as campsites.
5. Search municipal and regional registers for motorhome service areas, authorised overnight parking, picnic sites and mountain shelters. These remain outside the scope of the RNET camping category unless separately registered.
6. Recheck SIGTUR service endpoints and data terms following the November 2026 platform renewal.
7. Inspect APA's 295 hydraulic-development records and concession information. Determine whether downloadable geometry, machine access and reuse terms exist.
8. Compare DGEG installed-capacity statistics with DGEG geographic layers and APA hydraulic developments. Record the different spatial resolution and reference periods; do not force aggregate figures into individual plant records.



