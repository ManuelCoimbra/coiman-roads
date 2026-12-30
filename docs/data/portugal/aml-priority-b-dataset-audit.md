# AML Priority B: Municipal Source Audit

**Checked:** 30 December 2026  
**Scope:** Odivelas, Palmela, Mafra, Sintra, Barreiro, Montijo and Alcochete.  
**Status:** Public portal, service-directory and service-metadata inspection only. No datasets were downloaded, bulk queried, imported, cached or tested in a CMR application.

This audit covers all seven Priority B municipalities under the [AML municipal source inventory](aml-municipal-source-inventory.md). A visible map layer is evidence of a municipal GIS category, not proof of a reuse licence, completeness or operational validity. The research distinguishes public discovery services from internal editing environments, planning layers and operational datasets.

## 1. Assessment summary

| Municipality | Exact evidence inspected | Useful categories | Licence position | Readiness |
|---|---|---|---|---|
| Odivelas | Geocortex public map-service directory; CartaBaseCor2025 service details and layer catalogue | Roads, parking/utilities, pedestrian space, public-use equipment, environmental-management facilities, rail and hydrography | Copyright attribution shown as DGOU/DPU/SIG for the inspected base-map service; no general data-reuse licence established | Service inspected; thematic-layer rights unresolved |
| Palmela | ArcGIS REST service directories, layer catalogues and municipal 2025 smart-territory action plan | Taxi ranks, shelters, rail stations, pedestrian crossings, traffic calming, roads, emergency routes, public equipment, associations, water/sanitation and municipal Wi-Fi initiatives | No resource-level licence established for inspected services | Service inspected; rights and freshness unresolved |
| Mafra | GeoMafra, SMOT-MM and municipal open-data catalogue | Equipment, environment, mobility, cartography, culture, sport, education, heritage and territorial planning | Individual resource licences not inspected; open-data catalogue marked in development | Portal identified; datasets not assessed |
| Sintra | Public GeoSintra service directory, base cartography, biodiversity and planning layers | Roads, paths, trees, parking, rail, parks, hydrography, toponymy, habitats and recreation | Exact municipal layer licences unresolved; DGT imagery has separate terms | Service inspected; base cartography dated December 2014 |
| Barreiro | New municipal Geoportal and official geographic-information page | Education, health, social services, culture, recreation, sport, cartography, orthophotos and urban works | No exact layer licence or export terms established | Portal identified; individual layers not assessed |
| Montijo | Municipal ArcGIS REST cartography and PDM services | 1:2,000 cartography, roads, parking, green/leisure areas, rail, equipment and planning | SIG/CMM attribution; no resource-level open licence established | Service inspected; technical metadata inspected |
| Alcochete | Municipal Geocortex location-plan and territorial-planning viewers | Topographic cartography, orthophotos, cadastral information, water, waste, beaches, sports and public services | Free viewer access; reuse licence and resource export rights unresolved | Portal identified; individual layers not assessed |

## 2. Odivelas

### 2.1 Municipal Geoportal and service directory
### 2.2 Relevant visible layer groups
### 2.3 Rights, freshness and limitations

**Full section:** [aml-priority-b-odivelas.md](aml-priority-b-odivelas.md)

## 3. Palmela

### 3.1 Municipal Geoportal and source services
### 3.2 Road and public mobility layers
### 3.3 Public facilities and associations
### 3.4 Water, sanitation and utility layers
### 3.5 Municipal trees, Wi-Fi and smart-territory plan
### 3.6 Rights, freshness and limitations

**Full section:** [aml-priority-b-palmela.md](aml-priority-b-palmela.md)

## 4. Mafra

### 4.1 Official discovery routes
### 4.2 Candidate CMR coverage
### 4.3 Rights, freshness and readiness

**Full section:** [aml-priority-b-mafra.md](aml-priority-b-mafra.md)

## 5. Sintra

### 5.1 Public GeoSintra service
### 5.2 Other municipal GIS themes
### 5.3 Candidate CMR coverage
### 5.4 Rights, freshness and readiness

**Full section:** [aml-priority-b-sintra.md](aml-priority-b-sintra.md)

## 6. Barreiro

### 6.1 Official Geoportal
### 6.2 Candidate CMR coverage
### 6.3 Rights, freshness and readiness

**Full section:** [aml-priority-b-barreiro.md](aml-priority-b-barreiro.md)

## 7. Montijo

### 7.1 Municipal ArcGIS REST services
### 7.2 Detailed cartographic layers
### 7.3 Planning and equipment layers
### 7.4 Rights, freshness and readiness

**Full section:** [aml-priority-b-montijo.md](aml-priority-b-montijo.md)

## 8. Alcochete

### 8.1 Official municipal GIS
### 8.2 Related official amenity and service discovery
### 8.3 Rights, freshness and readiness

**Full section:** [aml-priority-b-alcochete.md](aml-priority-b-alcochete.md)

## 9. Cross-municipality findings

### 9.1 Strongest source leads

- **Odivelas:** pedestrian/public-space, parking/utilities, collective equipment and environmental-management layer groups.
- **Palmela:** taxi ranks, shelters, rail stations, traffic calming, road restrictions, emergency access and collective equipment.
- **Mafra:** an emerging open-data catalogue with explicit equipment, environment, mobility, cartography and service categories.
- **Sintra:** extensive public GIS discovery, biodiversity/habitat studies, public base cartography and DGT 2023 orthophoto access. Base cartography dates to December 2014.
- **Barreiro:** new Geoportal and named PDM equipment categories for education, health, social services, culture, recreation and sport.
- **Montijo:** detailed 1:2,000 cartography and PDM feature layers, including parking, roads, green areas, leisure and public equipped green spaces.
- **Alcochete:** public GIS viewer for topographic cartography, orthophotos and cadastral information, plus separate official pages for water, waste, beaches, sports and public services.

### 9.2 Shared unresolved questions

- Exact resource-level licences and attribution conditions.
- Actual data last-edit dates and update cadence.
- Feature-level public access, operating status and ownership.
- Geometry type, positional quality and attribute completeness.
- Whether query/export is permitted for reuse and any rate/volume restrictions.
- Distinction between existing assets, planned assets, reserved land and historic records.
- Cross-municipality identifiers and duplicate handling.
- Whether displayed layers are current, historical, internal-management or planning-only information.

## 10. CMR product suitability

| Dataset class | Wiki | Maps | Navigation | What If? |
|---|---|---|---|---|
| Public facilities and collective equipment | Candidate after identity, access and service verification | Candidate after rights and schema checks | Only verified public entrances and access conditions | Candidate for service-access analysis |
| Pedestrian/public space | Candidate for place context | Candidate after geometry and rights validation | Requires continuous topology, accessibility attributes and current restrictions | Candidate for pedestrian-access scenarios |
| Taxi ranks, shelters and rail stations | Candidate after operator and service checks | Candidate after rights and current status | Requires verified boarding/access points and service context | Candidate for multimodal-access analysis |
| Road restrictions and traffic calming | Only with authoritative, dated evidence | Candidate after legal/source review | Requires legal meaning, direction, vehicle class, effective dates and topology validation | Candidate for network scenarios after validation |
| Emergency access routes | Context only, with source and date | Requires reviewed operational meaning | No public routing instructions without authority and safety validation | Candidate for resilience analysis with sensitivity review |
| Water and sanitation infrastructure | Not a public drinking-water inventory | Only after sensitivity and rights review | Not a routing input by default | Candidate for infrastructure scenarios after authorisation |
| Trees and green infrastructure | Candidate when individual assets and attributes are verified | Candidate after rights and freshness review | Only verified physical constraints or accessibility effects | Candidate for environmental/service analysis |

Planning layers, historic base cartography, environmental studies and cadastral viewers require their own source-specific interpretation. A planned facility, land-use reservation, internal management record or old map feature must not be presented as an operating public amenity.

## 11. Next research actions

1. Resolve exact resource licences, data dates, schemas and export conditions for the strongest Priority B services.
2. Inspect Mafra's individual open-data records as its catalogue matures; distinguish published resources from category placeholders.
3. Inspect Sintra's public amenity and transport layers individually. Keep internal editing and operational sites excluded unless a separate public access route and permission are established.
4. Enumerate Barreiro's new Geoportal layers and identify exact public service endpoints, resource metadata and terms.
5. Inspect Montijo's feature-layer fields, last-edit metadata and whether mapped equipment/green areas are existing assets or planning reservations.
6. Identify Alcochete's underlying public map services and assess whether any thematic public-service information is published as geospatial data.
7. Update the 18-municipality category coverage matrix only with evidence-backed states. Keep uninspected amenity categories marked “not assessed”.

## 12. Approval boundary

This audit covers public portal, map-service directory, layer-catalogue and published-document inspection only. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformations, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

Before any separately approved data operation, follow the [AML laptop-first development and storage plan](../../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md). Preserve source-specific licence, attribution, provenance, update date, CRS, service limits, sensitivity and product-specific readiness.
