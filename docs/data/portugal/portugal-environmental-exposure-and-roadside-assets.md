# Portugal Specialist Mobility and Environmental Exposure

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


