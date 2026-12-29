# Research and Data Sources

**Status: Research framework. Each source requires a current licence and suitability check.**

## Source categories
1. Official geographic and road-network datasets.
2. Aerial imagery, orthophotos, LiDAR and terrain models.
3. Street-level observations and user-provided photographs or videos.
4. Official infrastructure documents, plans and technical standards.
5. Community contributions with traceable provenance and rights.

## Portugal research starting points

## Cross-sector territorial source inventory

Use `docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md` as the working register for Portuguese datasets covering administrative geography, addresses, buildings, land use, population, housing, healthcare, education, social support, protected areas, flood risk, water, forests, weather, utilities, telecommunications, economy, agriculture, tourism, culture, public spaces and planning. It records source-level limitations and current evidence, including datasets that are only statistical aggregates, geographically limited, outdated or published with unclear licences. Do not treat portal presence as reuse permission.

Investigate Infraestruturas de Portugal road-network datasets and infrastructure information; DGT LiDAR, terrain/surface models and orthophotos; the SNIG catalogue; official municipal and parish datasets; regional and island authorities; OpenStreetMap subject to ODbL compliance and independent validation; municipal parking datasets and operator feeds, including EMEL where applicable.

These are research leads, not blanket approval to import every dataset. Confirm current coverage, version, licence, attribution and permitted derivative uses before adoption.

## Administrative, settlement and statistical sources
Investigate official DGT, INE, CAOP, regional and municipal sources for administrative boundaries, settlement names, population, area and historical boundary changes. Record the statistical unit and reference year for every population figure. Keep settlement footprints distinct from administrative polygons.

## Public transport sources
Investigate official operator and authority feeds first, including CP, Fertagus, TML/Carris Metropolitana, Carris, Metropolitano de Lisboa, Metro do Porto, STCP, UNIR, Transtejo Soflusa and regional or island operators. Check the Portuguese National Access Point (NAP), STePP, official GTFS Schedule feeds, GTFS Realtime, NeTEx, SIRI, APIs and operator live-information pages. Verify current URLs, coverage, update cadence, licence, service validity and permitted use. A published timetable does not prove real-time availability.

## Journey cost and vehicle data sources

Initial Portugal research leads:
- **Fuel:** DGEG fuel-price publications and authorised station-level data. Keep national averages separate from individual station prices and record the publication date.
- **Electric charging:** Mobi.E explains that the charging total can include the CEME energy tariff, charging-point operator tariff, network access tariff, taxes and service-provider fees. Charging prices can vary by kWh, minute and session. Verify the actual tariff at each charging point and its effective time. See https://www.mobie.pt/utilizadores-de-veiculos-eletricos.
- **Public transport fares:** use current official operator tariff tables and validity rules. Examples include CARRIS 2026 fares and CP Lisboa urban fare tables. See https://www.carris.pt/en/discover/prices-table-2026/ and https://www.cp.pt/info/documents/d/cp/precos-comboios-urbanos-lisboa-2.
- **Parking:** investigate municipal datasets such as the regulated on-street parking zones dataset on dados.gov.pt, which includes tariff areas, parking types and charged hours. See https://dados.gov.pt/pt/datasets/parkingzone.
- **Tolls:** use official concessionaire tariffs/calculators and confirm vehicle class, entry/exit, payment method and effective date.
- **Taxi/TVDE:** use authorised provider APIs or published tariff structures, where available and permitted. Treat dynamic quotes as time-sensitive estimates.

These are research leads, not a guarantee of API availability or reuse rights. Verify licence, update cadence, geographic coverage and terms before integration.

## Live road and public transport disruption sources

Research official operational sources for current and planned incidents, not only static infrastructure data. Initial Portugal leads include Infraestruturas de Portugal traffic-control and road-alert services, motorway concessionaires, GNR, PSP, ANEPC, municipal authorities, CP service warnings and real-time information, Fertagus notices and authorised live-information services, TML/Carris Metropolitana open data and alerts, Carris, Metropolitano de Lisboa, Metro do Porto, STCP, Transtejo Soflusa and other regional operators.

Evaluate official GTFS Realtime, NeTEx, SIRI, APIs, RSS/Atom feeds, open-data portals and National Access Point datasets. Check the actual availability of Trip Updates, Vehicle Positions and Service Alerts separately. Static timetables do not establish live status. Research relevant news sources only where feeds, licences or terms permit automated monitoring and retention.

For every source, record authority, coverage, format, licence, permitted collection and reuse, publication and retrieval timestamps, update cadence, freshness limits, known gaps, reliability and last verification date. Prefer official current information. Preserve conflicting evidence and never silently promote an AI inference or single unverified user report to a confirmed incident.

User reports are a supplementary source. Define consent, moderation, provenance, corroboration, abuse prevention and retention before accepting them at scale. Personal recurring-journey alerts require a separate privacy and security assessment.
 
## Dataset assessment
For each source record publisher and title, URL or identifier, geographic and temporal coverage, coordinate reference system, scale/resolution, update frequency, publication date, licence, attribution, redistribution and derivative-work permissions, known gaps, accuracy, intended CMR use and approval status.

## Imagery and third-party services
Public visibility does not grant reuse rights. Do not trace, digitise or derive CMR geometry from Google Maps or Street View imagery unless the applicable terms explicitly permit it. Do not use third-party imagery to create derivative map data in breach of its terms.

User-provided photos and videos can support visual analysis when rights and provenance are clear. They do not automatically establish precise geometry, dimensions or connectivity.

## Road dossiers
Research one road or bounded road section at a time. A dossier may cover geometry, junctions, lanes, structures, signage, toll systems, service areas, sources, dates, confidence and unresolved issues.

## Evidence discipline
Do not fill gaps by guessing. Preserve conflicting sources, record why a source was selected and distinguish verified facts from inference. Recheck time-sensitive datasets before use.

## Aviation and aerodrome sources

Portugal research starting points:
- ANAC: aerodrome and heliport certification, approvals, ultralight strips, regulated operators and aeronautical restrictions. https://www.anac.pt/
- NAV Portugal AIS: eAIP, AIP amendments and supplements, AIC, eVFR, aeronautical charts, aerodrome information and briefing services. https://ais.nav.pt/
- ANA Aeroportos de Portugal and regional/local airport operators: passenger terminals, facilities, ground access, parking and airport services. https://www.ana.pt/
- EASA: European aerodrome regulatory requirements. https://www.easa.europa.eu/
- EUROCONTROL European AIS Database: aeronautical information framework and access subject to service terms. https://www.eurocontrol.int/service/european-ais-database

Do not assume public availability grants redistribution rights. Record the licence, terms, update cycle, effective date, API availability, attribution requirements and permitted use for every aviation dataset. Separate passenger information from operational aeronautical information. See section 38 of the Additional Mobility Services specification.

## Territorial and essential-service research

Build a Portugal source register beyond transport. Investigate DGT, CAOP, SNIG and municipal GIS for boundaries, land use and planning; INE and Eurostat for population, housing and economic statistics; APA and SNIRH for water and environmental information; IPMA for weather and climate; ICNF and civil-protection authorities for forests, protected areas and hazards; ERSAR and water operators for public water and sanitation information; ERSE, DGEG, REN and E-REDES for energy context; ANACOM for public telecommunications coverage; SNS, education authorities and municipalities for essential destinations; Turismo de Portugal and heritage authorities for tourism and culture. Check each dataset's licence, resolution, update cadence, geographic coverage, API terms and personal-data restrictions. These are research leads, not blanket permission to reuse. See `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Whole-network mobility research

Research each transport mode through its competent authorities and operators. In addition to road and public transport sources, assess official aviation, maritime, port, ferry, rail, walking, cycling, freight and accessibility datasets. For each dataset record geographic and temporal coverage, entity types, identifiers, update cadence, licence, attribution, permitted derivative use, API terms, data gaps and responsible publisher. Do not assume that a national portal contains complete regional or island coverage.

The Portuguese aviation facility baseline is documented in `docs/AVIATION_COVERAGE_PLAN.md`. Its aerodrome and heliport index is a research starting point and must be reconciled with current ANAC, NAV Portugal AIS and operator records before user-facing publication.

NAV Portugal's eAIP and eVFR publications are authoritative aeronautical information sources, but they are copyrighted publications. The current eAIP download page identifies AIRAC 008-2026 as effective 26 November 2026 and states that copying or redistribution requires prior agreement. Do not copy AIP facility tables, aeronautical charts, airport plans or detailed entries into CMR's public repository without written permission or an applicable licence. Use the publications for controlled research and validation, and obtain independently reusable facility data from ANAC, DGT/SNIT or operators where available. See `docs/AVIATION_COVERAGE_PLAN.md` for the inventory workflow.

Additional Portuguese cross-checks:
- **DGT, Transport Networks of Mainland Portugal 1:200,000:** includes road, railway, airport and maritime transport layers. Published under CC BY 4.0 and updated 3 December 2026. Use for regional discovery and context, not detailed aerodrome mapping. Metadata does not state temporal coverage or update frequency. https://dados.gov.pt/pt/datasets/redes-de-transporte-de-portugal-continental-1-200-000
- **DGT/SNIT, SRUP Airports and Aerodromes:** aeronautical easements and public-law restrictions for mainland Portugal. Published under CC BY 4.0, metadata updated 6 March 2026. Resource links, documentation, temporal coverage and update frequency are missing from the metadata record. Confirm the actual service and current legal geometry before use. https://dados.gov.pt/pt/datasets/srup-aeroportos-e-aerodromos/
- **ANA airport portfolio:** ANA states that it manages ten airports in Portugal, including the Beja civil terminal and airports in mainland Portugal, the Azores and Madeira. Use the operator's current airport pages to verify services and access. https://www.ana.pt/pt/institucional/a-ana/sobre-a-ana
- **ANAC certified aerodrome flight-information service providers:** use the current ANAC list to cross-check the operators and status of aerodromes offering AFIS. https://www.anac.pt/vPT/OrganizacoeseEmpresas/PrestadoresServicosNavegacaoAerea/CertificacaoPrestadorServicosInformacaoVooAerodromo/Paginas/CertificacaodePrestadordeServicosdeInformacaodeVoodeAerodromo.aspx


## Verified territorial source discoveries, 29 December 2026

The Portugal territorial inventory now records the following specific research findings. These remain subject to exact resource-level licence and technical checks.

- **INE CE-SIG:** national interactive geospatial discovery for public and private facilities and services of general interest, including point-based facilities, service areas and accessibility/demand analysis. It is not yet confirmed as a bulk-reuse dataset. https://www.ine.pt/ine_novidades/CE_SIG/ManualAjuda/
- **INE Base Nacional de Moradas:** vector address data for mainland Portugal, catalogue licence CC BY 4.0; resource links and temporal metadata are incomplete. No island coverage is established by this record. https://dados.gov.pt/en/datasets/base-nacional-de-moradas
- **INE Base Geográfica de Edifícios:** High-Value Dataset record, but licence unspecified and resources/coverage metadata incomplete. Do not ingest until clarified. https://dados.gov.pt/pt/datasets/base-geografica-de-edificios/
- **GEO.ANACOM:** fixed, mobile and satellite internet coverage datasets published in July 2026, OGC WMS/open formats, quarterly updates stated by ANACOM. Check each resource licence and resolution. https://anacom.pt/render.jsp?contentId=1852442
- **MOBI.Data:** national public charging network reported to the National Access Point, with live availability specifically for the Mobi.E-connected subset. Verify API and reuse terms. https://data.mobie.pt/
- **DGEG DGEGSIG:** geographic viewer and open-data download route for energy and geology datasets. Assess each resource and exclude sensitive infrastructure details. https://www.dgeg.gov.pt/pt/servicos-online/informacao-geografica/
- **IPMA API:** forecasts, warnings and seismic-event information; generally two forecast runs daily. Its published guidance asks users to read terms and notify IPMA by email about intended use. The project owner must send any required notification. https://api.ipma.pt/
- **ICNF:** annual burned-area cartography and annual conjunctural fire-hazard maps, including 2025 burned-area and 2026 hazard products. These are historical/risk layers, not live incident feeds. https://www.icnf.pt/florestas/gfr/gfrgestaoinformacao/dfciinformacaocartografica
- **Azores territorial-planning portal:** geospatial information for plans, natural risks, land occupation and landscape management across all nine islands. Check individual dataset terms. https://ot.azores.gov.pt/Informacao-Geografica.aspx
- **Madeira geoportal:** discovery route for regional vector and raster data, but its portal description still refers to a demonstration/test application and authenticated services. Do not assume open bulk access. https://geoportal-irig.madeira.gov.pt/
- **SIGTUR / TravelBI:** renewed SIGTUR launched 16 November 2026, with geographic search, open-data themes and downloads such as CSV and GeoJSON for accommodation, activities and tourism planning. Verify each theme's licence. https://www.turismodeportugal.pt/pt/Noticias/Paginas/sigtur-simplifica-navegacao-reforca-ferramentas-analise-geografica.aspx
- **Cultural Heritage Geoportal:** launched November 2026, daily-updated georeferenced protected heritage and archaeology information. Public viewing does not itself establish bulk-reuse rights. https://www.patrimoniocultural.gov.pt/geoportal-do-patrimonio-cultural/
- **eBUPi GeoPortal:** launched March 2026, with a separate open-data channel. Check exact dataset terms and protect personal cadastral information. https://bupi.gov.pt/pt/publicacoes/ebupi-lana-geoportal-a-soluo-integrada-para-quem-procura-informao-geogrfica-e-estatstica-sobre-o-territrio-portugus

Use the Portugal Territorial Data Inventory, sections 10 and 11, for the detailed source assessment, readiness table and next verification tasks. These sources improve discovery but do not establish national completeness or blanket permission to reuse.


## Additional verified domains, 29 December 2026

- **Employment and enterprises:** INE annual enterprise, establishment and employee statistics by economic activity and NUTS geography are published under CC BY 4.0 in the reviewed catalogue records. They are aggregate data, not a geocoded workplace register. https://dados.gov.pt/pt/datasets/empresas-n-o-4 and https://dados.gov.pt/pt/datasets/pessoal-ao-servico-n-o-das-empresas-11
- **Agriculture and irrigation:** DGADR publishes geographic information and mapping for traditional irrigation and operating irrigation schemes. Its attribution requirement must be retained. Some related statistics are historical. https://www.dgadr.gov.pt/pt/dgadr/dados-abertos
- **Bathing waters:** INE's annual APA bathing-water and quality-class indicators are CC BY 4.0 in the reviewed records, but they are counts by statistical geography, not beach coordinates. https://dados.gov.pt/pt/datasets/aguas-balneares-n-o-6
- **Sport and recreation:** Lisbon, Oeiras and Águeda publish useful local facility examples. INE/IPDJ sports participation and municipal expenditure datasets provide aggregate context. No complete nationwide georeferenced sports-facility dataset with confirmed open reuse was established in this research pass. https://dados.gov.pt/pt/datasets/desporto-equipamentosfitness and https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio

See sections 10 and 11 of the Portugal Territorial Data Inventory for limitations, readiness decisions and contact triggers.


## Additional transport, maritime, utilities and emergency datasets, 29 December 2026

- **IP national road network:** Shapefile, PT-TM06/ETRS89, CC BY 4.0, updated 15 April 2026; includes IP-managed and concessioned national roads. https://dados.gov.pt/pt/datasets/rede-rodoviaria-nacional/
- **IP national railway network:** operational railway geometry, Shapefile, PT-TM06/ETRS89, CC BY 4.0, updated 15 April 2026. Not a timetable or live service feed. https://dados.gov.pt/pt/datasets/rede-ferroviaria-nacional/
- **DGT transport network 1:200 000:** mainland road, rail, airport and maritime transport, CC BY 4.0, updated 3 December 2026. Regional-scale context only. https://dados.gov.pt/pt/datasets/redes-de-transporte-de-portugal-continental-1-200-000
- **EuroGlobalMap Portugal 1:1 000 000:** transport and hydrography across mainland Portugal, Azores and Madeira, CC BY 4.0. National overview only. https://dados.gov.pt/pt/datasets/euroglobalmap-de-portugal-1-1-000-000
- **TML Carris Metropolitana GTFS-derived data:** stop locations, route network and route shapes for AML, with CC BY 4.0 catalogue records and November 2026 updates. https://dados.gov.pt/pt/datasets/stops and https://dados.gov.pt/pt/datasets/rede-de-servicos-da-carris-metropolitana/
- **Turismo de Portugal marinas and recreational ports:** GIS services expose existing marinas, ports and recreational docks, plus a Blue Flag layer. Service availability does not establish reuse rights. https://geo.turismodeportugal.pt/server/rest/services/TDP/OpenData_MarinasPortosDocas/MapServer
- **APA urban-waste management zones:** high-value geospatial dataset updated March 2026, but licence unspecified. Do not ingest until resolved. https://dados.gov.pt/pt/datasets/residuos-urbanos-zonas-de-gestao-1
- **APA ETAR dataset:** plant locations, capacity, treated load and treatment type. Catalogue licence records conflict and source data is old; verify the authoritative resource before use. https://dados.gov.pt/pt/datasets/etars-da-diretiva-das-aguas-residuais-urbanas-conjunto-de-dados-geografico-inspire
- **ERSAR Dados+:** launched 15 September 2026, with service-quality indicators and infrastructure-management indicators; IQS data announced for 2024. This is performance context, not detailed public network geometry. https://www.ersar.pt/pt_site-comunicacao_site-noticias_Pagin_ERSAR_DadosMais_explora_informacao_setor.html
- **Cascais fire brigade locations:** georeferenced local dataset, CC0, but its source period is 2019–2021 and it is not a national current register. https://dados.gov.pt/pt/datasets/bombeiros-1/
- **ProCiv open occurrences:** catalogue record last updated June 2021. Do not treat it as a current live incident feed. https://dados.gov.pt/pt/datasets/prociv-ocorrencias-em-aberto/

Detailed limitations and next checks are in sections 12 and 13 of the Portugal Territorial Data Inventory.


## Postal, amenity, culture, trails and public-institution sources, 29 December 2026

- **CTT:** offers licensed geospatial address data, with coordinates, streets and postal codes. Its 2025 report confirms structured postal-establishment records with services, opening hours and coordinates. ANACOM requires public letter-box location, last collection time and accepted service information to be disclosed and kept updated. This is not an open-data licence; inspect CTT's current publication and terms. https://www.ctt.pt/empresas/marketing-publicidade/servicos-geograficos/ and https://anacom.pt/render.jsp?contentId=1409003
- **Lisbon public toilets:** GeoJSON, CC0, catalogue updated November 2026. https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias
- **Lisbon water points:** GeoJSON, CC0, catalogue updated November 2026. Presence does not prove potable water or current operation. https://dados.cm-lisboa.pt/dataset/elementos-de-agua
- **Coimbra public-space facilities:** buildings, public toilets and kiosks in CSV/SHP; licence unspecified, data last updated October 2024. https://dados.gov.pt/pt/datasets/edificacoes-em-espaco-publico/
- **DGLAB RNBP:** official directory reports 494 municipal public libraries across 266 municipalities and 70 mobile libraries; its network page was updated July 2024. Government search service updated October 2026. Statistical data for 2019–2024 was published in April 2026. https://bibliotecas.dglab.gov.pt/pt/Bibliotecas/Paginas/default.aspx and https://www.gov.pt/servicos/consultar-a-rede-nacional-de-bibliotecas-publicas
- **SIGTUR nature routes:** GIS service exposes walking, ecopista, cycling, EuroVelo and BTT layers with JSON/GeoJSON/PBF queries. Technical access does not prove reuse permission or route status. https://geo.turismodeportugal.pt/server/rest/services/TDP/SIGTUR_TurismoNatureza/MapServer
- **Lisbon museums:** municipal GeoJSON, CC0, local coverage only. https://dados.cm-lisboa.pt/dataset/museus
- **Cultural Heritage Geoportal:** georeferenced protected heritage and links to inventory records, with layer-specific territorial scope. Public access does not imply bulk reuse. https://www.patrimoniocultural.gov.pt/geoportal-do-patrimonio-cultural/
- **PSP:** public-facing directory with unit names, addresses and contact details. Exclude sensitive specialist/operational facilities from public mapping. https://www.psp.pt/Pages/onde-estamos.aspx?lang=en
- **Justice equipment map:** location discovery for courts, arbitration centres, prisons, justices of the peace, forensic medicine and registry/notary services. Bulk reuse terms remain unconfirmed. https://justicanomapa.justica.gov.pt/

See section 14 of the Portugal Territorial Data Inventory for detailed limitations and next checks.


## Data-provider correspondence workflow

CMR may prepare written requests to authorities, operators, municipalities and rights holders during the long research and development period. The project owner will review and send messages unless they explicitly authorise another sender. No message is sent automatically.

Before contact, document the exact source gap and test existing public access. Ask separately about machine-readable access, geographic coverage, update frequency, licence, attribution, caching, transformation, public display, redistribution, fees and technical onboarding. Record provider responses, conditions, expiry and evidence in a correspondence register. Keep confidential agreements out of the public repository.

Contact planning is part of research and can start early where approval lead times may be long. Actual messages should be prepared when a concrete technical or licensing question exists, then submitted to the owner for approval. Approval to send a message does not approve data ingestion or production integration.

See section 15 of the Portugal Territorial Data Inventory for priorities, candidate providers and status vocabulary.
