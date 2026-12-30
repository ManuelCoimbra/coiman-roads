# Portugal Territorial Inventory: specialist mobility and environmental exposure

## 21. Motorhome service areas, religious directories, DGEG facility layers and public river access

Research checked on 30 December 2026.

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

### 21.5 Autonomous-region geospatial and environmental sources

- **Azores Spatial Data Infrastructure (IDEA):** the regional portal provides WMS/WFS services and map viewers for territorial planning, coastal inundation risk and vulnerability, protected-area plans and other geographic themes. Its published service catalogue marks land-cover and landscape sections as still in development. Treat each island, layer and service separately; a working map service does not establish a licence for downloading, caching or redistributing its source data. https://idea.ambiente.azores.gov.pt/ and https://ot.azores.gov.pt/Informacao-Geografica-WMS.aspx
- **Azores flood-risk planning:** the Regional Flood Risk Management Plan 2022–2027 is approved under Regional Legislative Decree 1/2025/A. Its published risk-area summary identifies locations across Flores, Terceira, Pico and São Miguel. Use the underlying official layers and current plan documents for geometry and legal meaning; the summary is not a complete list of all hazard areas or a live warning feed. https://idea.ambiente.azores.gov.pt/publicacoes/visualizadores/plano-de-gestao-de-riscos-de-inundacoes-dos-acores-2022-2027/
- **Azores water information:** the Sistema Regional de Informação sobre a Água (SRIA) describes reference information for water resources, quantity and quality monitoring networks, water-use titles, bathing waters, projects, municipal supply systems and wastewater drainage/treatment. This is a high-priority regional discovery route. Exact service endpoints, resource licences, update dates and downloadable geometry still require inspection. https://idea.ambiente.azores.gov.pt/
- **Madeira Regional Geographic Information Infrastructure (IRIG):** the regional open-data portal exposes CKAN catalogue records and resources. A geosite GeoJSON record is labelled public domain and was last updated 16 February 2026. A road dataset labelled “Estradas Madeira” displays a Creative Commons Attribution licence but does not state the version in the visible record; another roads record has no specified licence. The records demonstrate available regional data, not a blanket licence for all IRIG layers. https://irig-opendata.madeira.gov.pt/dataset/teste_geositios, https://irig-opendata.madeira.gov.pt/dataset/estradas and https://irig-opendata.madeira.gov.pt/dataset/estradas1
- **Madeira flood-risk information:** the PGRI RAM viewer provides regional flood-extent and risk maps, including fluvial and coastal scenarios, downloadable map products and risk-analysis layers. Verify the source edition, geospatial download format, licence and current planning cycle before use. This is planning-risk information, not a live flood warning. https://pgri-ram.madeira.gov.pt/
- **DGT national overview:** EuroGlobalMap 1:1,000,000 provides transport and hydrographic context for mainland Portugal, the Azores and Madeira under CC BY 4.0. It is suitable for national-scale overview and cross-checking only. DGT's OGC API collections and several detailed transport datasets are mainland-only, so they cannot be assumed to provide island coverage. https://dados.gov.pt/pt/datasets/euroglobalmap-de-portugal-1-1-000-000 and https://www.dgterritorio.gov.pt/dados-abertos

**Assessment:** island coverage has identifiable official regional data infrastructures and flood/water sources. Reusable, detailed and current coverage is still uneven. The Azores and Madeira require independent layer-level inventories, not extrapolation from mainland national datasets.

### 21.6 Updated readiness decisions

- **Discovery only, no reuse permission established:** CampingCar Portugal motorhome POI database.
- **Institutional discovery and potential partnership lead:** Outdoor Routes national ASA platform.
- **Legal source:** Law 66/2021 and the consolidated Highway Code, subject to checking current amendments and municipal regulations.
- **Institutional directory lead:** Conferência Episcopal Portuguesa and Anuário Católico. No open bulk-reuse terms confirmed.
- **Technical-test lead:** DGEG GIS and DGEGSIG open-data portal. Individual layer metadata and licences not yet inspected.
- **Douro-specific operational source:** APDL public FAQ for ramp access and emergency constraints.
- **Autonomous-region discovery sources:** IDEA/WMS/WFS and SRIA in the Azores; IRIG and PGRI RAM in Madeira. Individual layers remain subject to licence, technical-access and date checks.
- **National overview only:** DGT EuroGlobalMap 1:1,000,000, CC BY 4.0, includes mainland, Azores and Madeira but is not navigation-grade.
- **Facility-level discovery lead:** AMN Douro rescue-plan records. Confirm date, licence and current condition before reuse.
- **Unresolved:** all-faith national worship-site register; national open geospatial register of motorhome service areas; nationwide public river-launch inventory; exact DGEG renewable-generation layer licences and operational-status semantics.

### 21.7 Next verification tasks

1. Ask Turismo de Portugal and the Federação de Campismo e Montanhismo de Portugal whether Outdoor Routes exposes an authorised API, bulk export, update schedule, licence and redistribution permission for ASA locations and service attributes.
2. Ask CampingCar Portugal for its data licence, bulk-use terms, API availability, source provenance, update process, correction workflow and permission for public display and redistribution. Do not copy its photos, comments or POI files before permission is established.
3. Build a municipal legal-rule matrix for motorhome parking and overnight stays. Link regulations to their effective dates, mapped zones and competent authorities. Do not encode the national 48-hour default without checking municipal rules and protected/coastal-area restrictions.
4. Inspect the DGEGSIG portal directly, record each relevant layer's exact name, metadata identifier, geometry, attributes, service endpoint, download formats, licence and update date. Prioritise solar, wind and hydroelectric facilities.
5. Compare DGEG facility layers with DGEG licensing records and public operator information. Establish status semantics before considering any plant operational.
6. Ask the Episcopal Conference whether the Anuário Católico has an authorised structured export or data-sharing route, and clarify update frequency, coverage and reuse conditions.
7. Identify equivalent public directories for other religious communities through their own representative bodies. Keep faith affiliation data limited to public institutional sites and avoid profiling individuals.
8. Build a Douro public-access facility list from APDL and competent maritime-authority records. Confirm current public access, emergency restrictions, ownership and craft compatibility for each point.
9. Search APA, regional hydrographic authorities, municipalities, marinas, canoeing federations and river-basin organisations for public ramps and launch sites beyond the Douro.
10. Inspect IDEA and SRIA layer metadata for the nine Azores islands, including service endpoints, data dates, licences and downloadable formats.
11. Inspect Madeira IRIG CKAN records and resource metadata, resolve the exact Creative Commons licence version for the roads layer, and distinguish it from the separate unlicensed roads record.
12. Inspect PGRI RAM and regional water/environment layers for geospatial download formats, current plan editions, licence and update dates.
13. Keep every unlicensed or unverified source at discovery status. Do not ingest or republish it until permission and data quality are documented.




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

### Supporting geology and hydrogeology sources

- **LNEG Open Data and OGC API:** LNEG identifies specific high-value datasets under CC BY 4.0, including the geological borehole database, Portuguese hydrogeological resources database, hydrogeological map, and selected energy/mineral datasets. Many listed HVD resources are mainland-only. The OGC API exposes selected machine-readable collections. Check each collection's metadata and geographic scope before use. https://geoportal.lneg.pt/en/opendata/hvd/ and https://ogcapi.lneg.pt
- **Island geological maps:** LNEG separately provides geological maps for the Azores and Madeira. The 1:1,000,000 Geological Map of Portugal includes mainland, all Azores and Madeira islands, and continental shelf. The detailed 1:50,000 and 1:200,000 maps are organised by sheets and must be checked for island coverage and edition individually. The LNEG download page lists dedicated autonomous-region map collections. https://geoportal.lneg.pt/pt/dados_abertos/cartografia_geologica/cgp1m/ and https://geoportal.lneg.pt/en/opendata/geological_maps/
- **Use boundary:** these datasets provide geological and hydrogeological context. They do not establish current water availability, potable-water access, groundwater safety, active extraction, flood conditions or operational energy facilities. Preserve scale, reference date, uncertainty and the distinction between observed geology and modelled potential.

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


