# Portugal Territorial Inventory: energy access and protected areas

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

**Approval boundary:** The actions below are research proposals, not authorisations. Dataset downloads, feature queries, local storage, transformations and provider contact require separate, explicit project-owner approval for the exact scope before they begin. Use metadata-only checks until that approval exists.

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



