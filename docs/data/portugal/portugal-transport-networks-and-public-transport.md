# Portugal Transport and Public Services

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


