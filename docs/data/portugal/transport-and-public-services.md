# Portugal Territorial Inventory: transport and public services

## 12. Transport networks, public transport and maritime facilities

Research checked on 30 December 2026.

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
- **Academic emergency-infrastructure dataset:** a 2023 Mendeley Data release contains city-level counts and OpenStreetMap-derived geometry for hospitals, fire stations, police offices and railway stations. It is CC BY 4.0, but its age, OSM provenance and research purpose mean it is a secondary comparative dataset, not an official or current point register. Inspect its methodology and underlying OSM snapshot before using it for gap analysis. https://data.mendeley.com/datasets/jg7xxd524s/4
- Emergency service locations and operational readiness must be separate. A mapped fire station, police station, hospital or ambulance base does not prove that a crew or unit is currently available. Sensitive facilities, protected response sites and operational resource positions require disclosure review.

### 13.4 Data readiness decisions

- **Proceed to technical testing:** IP national road geometry, IP national rail geometry, DGT 1:200 000 transport network, EuroGlobalMap national overview, TML GTFS-derived stops/routes/shapes, ERSAR Dados+ public indicators.
- **Discovery only pending terms or validation:** Turismo de Portugal marina/port GIS layers, APA urban-waste management zones, APA ETAR datasets, DGEG natural-water capture points.
- **Dated/local examples only:** Cascais fire-brigade stations and Oeiras CP stations.
- **Do not treat as live:** ProCiv open-occurrences catalogue record last updated in 2021.
- **Still missing:** a verified nationwide, reusable register of fire, police and ambulance facilities; national current waste-bin and recycling-point locations; current passenger and freight port service inventory; detailed national public transport stop/route/timetable feeds outside the operators that publish them. GEO.ANACOM provides postal-facility discovery, but its bulk-reuse terms remain unverified.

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

Research checked on 30 December 2026.

### 14.1 Postal network and parcel services

- **CTT geographic services:** CTT offers licensed address and geospatial databases, including postal codes, streets, door numbers, dwellings and coordinates associated with mailboxes. Delivery is by secure file transfer, usually quarterly, with alternative frequencies negotiable. This is a commercial licensing route, not an open-data source. Coordinates identify the mailbox associated with an address and may not precisely identify a building entrance, especially in rural areas. https://www.ctt.pt/empresas/marketing-publicidade/servicos-geograficos/
- **Postal establishments:** CTT's 2025 integrated report describes a national dataset of postal establishments with type, name, address, municipality, parish, services, opening hours and coordinates. It reports 97.4% of the population within 6 km of the nearest postal establishment. The report confirms the existence of structured records, not an open licence for reuse. https://www.ctt.pt/dA/9bbe13cb6c79c812f194fe28b278797b/ficheiro/Relat%C3%83%C2%B3rio_Integrado_2025_20260318_VF.pdf
- **GEO.ANACOM postal-services layer:** ANACOM's public geospatial portal includes mapped universal-service postal establishments, including post offices, postal agencies and letterboxes. ANACOM's 2024 regulatory report describes around 30 public-portal layers and specifically identifies the postal network and letterboxes, with services and opening hours for post offices and agencies. The public portal is a strong national discovery and verification source. The reviewed evidence does not establish a downloadable bulk dataset, API terms or a reuse licence for these postal layers. https://geo.anacom.pt/publico/home and https://anacom.pt/render.jsp?contentId=1825412
- **Letter-box disclosure:** ANACOM's 2017 decision requires CTT to publish and maintain the location, last collection time by weekday and accepted postal-service types for public letterboxes. ANACOM recommended a downloadable complete listing, but that recommendation must not be described as a binding bulk-download requirement. Inspect the current CTT publication and its terms before automated extraction or redistribution. https://anacom.pt/render.jsp?contentId=1409003

**Assessment:** GEO.ANACOM closes the discovery gap for postal establishments and public letterboxes. Machine-readable bulk access, licence, caching and redistribution rights remain unverified. CTT's commercial geospatial address service remains a separate paid route for detailed address and mailbox-associated coordinates.

### 14.2 Public toilets, drinking fountains and street amenities

- **WiFi4EU access points:** ANACOM's WiFi4EU information pages publish selected municipal examples of funded public access points, including Montijo, Praia da Vitória and Santa Cruz das Flores. These examples show that public Wi-Fi locations can be researched through programme and municipal records, but the page is not a complete national hotspot register and does not establish that each access point remains active. Verify exact location, operator, SSID/service status, opening/access conditions and current operation with the responsible municipality. https://www.anacom.pt/render.jsp?categoryId=420063&tab=420064


- **Lisbon public toilets:** the municipal open-data catalogue provides GeoJSON under CC0. Its catalogue was updated on 18 November 2026 and states a bimonthly update cadence. Verify the source layer's actual last data update, opening status, access restrictions, fees and accessibility before display. https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias
- **Lisbon water points:** the municipal catalogue provides a CC0 dataset identifying water points by type, updated 18 November 2026, with a stated bimonthly cadence. A mapped water point is not proof that water is potable, currently flowing or publicly accessible. Store drinking-water confirmation separately. https://dados.cm-lisboa.pt/dataset/elementos-de-agua
- **Coimbra public-space facilities:** the catalogue includes buildings, public toilets and kiosks in CSV and Shapefile formats, but the licence is unspecified and the dataset was last updated 22 October 2024. Treat it as a discovery lead until reuse permission and currentness are confirmed. https://dados.gov.pt/pt/datasets/edificacoes-em-espaco-publico/
- **Lisbon street equipment:** a municipal ArcGIS FeatureServer exposes street lamps, automatic public toilets and kiosks. Technical query access is visible, but this alone does not establish a reuse licence or permission to redistribute. https://services.arcgis.com/1dSrzEWVQn5kHHyK/ArcGIS/rest/services/Equipamentos_EspacoPublico/FeatureServer

**Assessment:** municipal data can support useful amenity mapping, but national coverage requires a municipality-by-municipality source audit. Potability, opening hours, accessibility and maintenance status need their own verification.

### 14.3 Libraries and mobile library services

- **DGLAB / Rede Nacional de Bibliotecas Públicas (RNBP):** the official RNBP page provides a searchable directory, map and Excel/PDF lists. A current indexed version reports 207 municipal libraries in the network, while a separate DGLAB page updated 29 July 2024 reported 494 municipal public libraries across 266 municipalities and 70 mobile libraries. These figures use different or insufficiently explained counting scopes and must not be combined or treated as a verified current total. Reconcile the downloadable lists, their definitions and their update dates before publishing national counts. https://bibliotecas.dglab.gov.pt/pt/Bibliotecas/Paginas/default.aspx
- **RNBP search service:** the government service allows search by name, type, municipality and district and returns location and contact information. Its service page was updated 19 October 2026. https://www.gov.pt/servicos/consultar-a-rede-nacional-de-bibliotecas-publicas
- **Open statistical data:** DGLAB published RNBP statistical datasets for 2019–2024 on dados.gov.pt in April 2026. These are useful for service context but do not replace geocoded branch and mobile-stop locations. https://bibliotecas.dglab.gov.pt/pt/noticias/Paginas/RNBP-na-Plataforma-Dados-Abertos-Administracao-Publica.aspx

**Assessment:** national directory and statistical sources exist, but their counting units and dates need reconciliation. Confirm whether each downloadable list includes coordinates, individual branches, mobile-library vehicles, stops, routes and schedules. The existence of a mobile-library service does not establish a current stop or timetable.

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
- **GNR territorial units:** the official GNR address directory lists commands, detachments and territorial posts, including unit names and addresses. It is a useful national discovery source, but the reviewed page does not establish a bulk export, API, open licence or a stable geospatial dataset. Confirm which listed units provide public-facing services and exclude closed or operationally sensitive locations. https://www.gnr.pt/MVC_GNR/UnEnderecos
- **Fire-brigade organisations:** ANEPC publishes public directories and lists of fire-brigade associations/corps. The 2025 National Operational Directive also contains a corps-of-firefighters table, but it is an operational planning document rather than a reusable geospatial register. These sources can support entity discovery and cross-checking, not a claim of current station coordinates or crew availability. https://prociv.gov.pt/pt/bombeiros/associacoes-humanitarias/estatutos/ and https://prociv.gov.pt/media/d3rjmgs3/don_02_2025.pdf
- **Justice equipment map:** the Ministry of Justice's DGPJ map provides location discovery for courts, arbitration centres, prisons, justices of the peace, forensic medicine facilities and registry/notary services. It says location/contact information is updated regularly. Public visibility does not establish an open bulk-reuse licence. https://justicanomapa.justica.gov.pt/
- **Ambulance and INEM bases:** no current, openly licensed national point register of ambulance bases or deployable emergency medical resources was confirmed. A facility, ambulance station, contracted provider and temporary operational deployment are different entities. Do not infer ambulance availability from a hospital or fire-station point.

**Assessment:** PSP, GNR, ANEPC and justice directories improve national facility discovery. Their publication does not establish a common data schema, geospatial completeness, open reuse rights or current operational status. INEM base coverage remains unresolved. Treat public-facing facility mapping separately from operational response data.

### Additional national sports-facility source

- **Sistema Nacional de Informação Desportiva / Carta Desportiva Nacional (SNID/CDN):** the public portal describes nationwide information on sports facilities and natural recreation/sports spaces, including descriptions, mapped locations, condition, activities and opening hours. It is a strong national discovery and validation source. The public portal description does not establish an open-data licence, bulk export, documented API, caching rights or redistribution permission. Treat it as discovery only until the actual data-access and reuse conditions are verified. https://www.snid.pt/sobre-o-portal

**Assessment:** SNID materially improves the source landscape for sports and natural recreation facilities. Its national public-facing coverage claim is not equivalent to an independently validated, openly reusable geospatial dataset.

### 14.7 Updated readiness decisions

- **National discovery sources, reuse/access still to verify:** DGLAB RNBP directory and lists; SNID/CDN sports-facility portal; GNR territorial-unit directory; ANEPC fire-brigade directories; Turismo de Portugal walking/cycling GIS service; PSP public directory; Justice equipment map.
- **Open-data route identified:** ANACOM GEO.ANACOM fixed, mobile and satellite coverage datasets published on dados.gov.pt in July 2026. ANACOM states that geographic coverage information is updated quarterly; the 14 December 2026 update covers Q3 2026. Verify each dataset's licence, resolution, schema and actual service terms before reuse. This is network coverage, not a public Wi-Fi hotspot register. https://anacom.pt/render.jsp?contentId=1852442 and https://anacom.pt/render.jsp?contentId=1864439
- **Public disclosure or commercial route, not open data:** CTT postal establishment and mailbox data; CTT geospatial address services.
- **Local discovery only pending terms or validation:** Coimbra public-space facilities; Lisbon ArcGIS street-equipment service; municipal route and amenity datasets.
- **Do not assume operational status:** mobile libraries, walking/cycling trails, toilets, drinking fountains, museums, police units, fire-brigade facilities and public buildings.
- **Still unresolved:** reusable national postal points, public toilets, drinking fountains, mobile-library stops and schedules, museums and cultural venues, public Wi-Fi hotspots, current INEM/ambulance bases and independently verified national amenity coverage.

### 14.8 Next verification tasks

1. Inspect CTT's current public letter-box search/listing and determine whether a complete downloadable dataset is available under explicit reuse terms. If not, prepare a narrow request for a machine-readable feed and reuse conditions.
2. Obtain the current DGLAB RNBP Excel lists, compare their coverage with the 494-library/70-mobile-library summary, and identify whether coordinates and mobile routes/stops are supplied.
3. Inspect the SIGTUR walking/cycling layers, fields, coverage and metadata; compare with EuroVelo and municipal/regionally maintained route registers.
4. Test the Lisbon CC0 toilets, water-points and museum datasets. Record feature IDs, source timestamps, opening/access status and accessibility attributes. Do not equate water-point presence with potable water.
5. Resolve Coimbra's public-space dataset licence before reuse and inspect its data age.
6. Determine whether PSP and Justice map records can be exported or queried in a permitted machine-readable format. Restrict CMR records to public-facing services.
7. Reconcile the current RNBP directory and downloadable lists, resolve the conflicting library counts, and establish whether branch coordinates and mobile-library stops/routes are included.
8. Inspect SNID/CDN for export/API options, dataset-level licence, update cadence, geographic coverage and sports-facility attributes. Do not treat portal visibility as reuse permission.
9. Inspect ANACOM's GEO.ANACOM open datasets and OGC services, record the exact resource licences, resolution, schema and Q3 2026 reference period, and distinguish coverage surfaces from public Wi-Fi access points.
10. Cross-check GNR and ANEPC public directories against current municipality and operator sources. Determine whether INEM can provide a public-facing facility register without exposing operational deployment data.
11. Build a reusable municipal amenity checklist covering toilets, fountains, benches, shelters, playgrounds, lighting, public Wi-Fi, recycling points, kiosks and public buildings.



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

