# Portugal Transport and Public Services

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

**Approval boundary:** The actions below are research proposals, not authorisations. Dataset downloads, feature queries, local storage, transformations and provider contact require separate, explicit project-owner approval for the exact scope before they begin. Use metadata-only checks until that approval exists.

1. Download and inspect the IP road and rail Shapefiles, record schema, topology, geometry quality, network status attributes and version dates.
2. Compare the DGT regional transport layer and EuroGlobalMap island coverage with IP geometry without treating small-scale lines as navigation-grade.
3. Inspect the full TML GTFS feed, including agency, routes, trips, stop_times, calendar, calendar_dates, shapes and feed validity. Check whether real-time feeds are separately available and licensed.
4. Inspect the Turismo de Portugal marina and port layers, query their attributes and metadata, and identify the applicable reuse policy.
5. Resolve the APA ETAR licence conflict against the actual authoritative resource and establish whether the 2021 data has been superseded.
6. Ask APA only if the urban-waste management-zone dataset remains valuable after a technical inspection and the licence is still unclear.
7. Identify current official emergency-facility directories and operational alert feeds. Treat emergency incidents as a separate live-data workstream with explicit freshness and source status.
8. Build a national port and maritime-service source matrix covering mainland, Azores and Madeira.



