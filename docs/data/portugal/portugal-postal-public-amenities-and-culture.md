# Portugal Transport and Public Services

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

**Approval boundary:** The actions below are research proposals, not authorisations. Dataset downloads, feature queries, local storage, transformations and provider contact require separate, explicit project-owner approval for the exact scope before they begin. Use metadata-only checks until that approval exists.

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



