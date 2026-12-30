# AML Priority B Municipal Source Audit

## 5. Sintra

### 5.1 Public GeoSintra service

- Public map-service directory: [GeoSintra, Dados Abertos](https://sig.cm-sintra.pt/MuniSIG/REST/sites/Dados_abertos__GeoSintra/map).
- Municipal SIG viewer: [Visualizador SIG](https://cm-sintra.pt/sintra/espaco-publico/plano-diretor-municipal/visualizador-sig).
- Public Geocortex site directory: [Sintra SIG sites](https://sig.cm-sintra.pt/MuniSIG/REST/sites).

The public GeoSintra service directory exposes:
- A territorial study service for rural land, land suitability, recreation, natural spaces and productive potential.
- Geological-resource study layers, including quarry classifications and geological extraction areas.
- Habitat and biodiversity layers, including flora, fauna, habitat condition and field observation points.
- DGT OrtoSat 2023 imagery through WMS.
- A base cartographic service dated December 2014, with roads and pavements, kerbs and paths, bridges, railways, isolated trees, cemeteries, monuments, natural parks, sports-related green areas, public impermeable areas, parking, hydrography, electricity infrastructure, antennas, street names and locality names.
- Municipal and parish boundary layers.

The public base-map directory declares ETRS 1989 Portugal TM06, WKID 3763. The 2014 cartographic date is a material age limitation and must not be confused with the more recent 2023 orthophoto imagery.

### 5.2 Other municipal GIS themes

The wider municipal site directory lists dedicated sites for:
- Sports.
- Public-lighting maintenance.
- Economic activities.
- Municipal green spaces and trees.
- Municipal property.
- Heritage and culture.
- Support to PSP/GNR.
- Public-space interventions.
- Traffic and transport.
- Education facilities.
- Health and social action.
- Tourism resources.
- Biodiversity and environmental irregularities.
- Municipal emergency operations.

These entries show the breadth of the municipal GIS, but many are explicitly editing or management sites. Their appearance in a site directory does not make their data public or reusable. This audit does not treat internal editing sites, police-support layers, emergency-management records, private-owner records or operational maintenance systems as open-data sources.

### 5.3 Candidate CMR coverage

| Source/layer | Potential CMR categories | Evidence and limitations |
|---|---|---|
| Public base cartography, December 2014 | Roads, paths, kerbs, bridges, rail, trees, cemeteries, monuments, parks, parking, hydrography and toponymy | Layer names and CRS inspected. Data is old; actual last-edit dates and exact licence remain unresolved. |
| OrtoSat 2023 WMS | Imagery and visual cross-check | DGT WMS endpoint identified. Imagery access is not equivalent to permission to download, cache or redistribute. |
| Public rural-land study | Land-use and recreation context | Public directory exposes planning/study layers, not a current public amenity inventory. |
| Habitat and biodiversity studies | Environmental context and nature assets | Candidate for Wiki/Maps context after source, rights, date and sensitivity checks. Not a public facility inventory. |
| Municipal green-space and tree site | Trees and parks | Site title identified in the directory, but its service is not established as public open data in this pass. |

### 5.4 Rights, freshness and readiness

- The public directory exposes ArcGIS REST service links, but exact reuse licences were not established for the inspected municipal layers.
- The base cartography explicitly identifies a December 2014 service. It is not safe to assume current road geometry or amenity status from it.
- DGT OrtoSat 2023 is a separate upstream imagery source; its own licence and service conditions govern use.
- Some site names in the wider directory indicate internal editing, police support, emergency operations or property management. Do not query or ingest those systems under this public-source audit.
- No public, current, individual tree or public-facility dataset with confirmed licence and freshness was established.

**Assessment:** Service inspected. Sintra has a broad public GIS discovery surface and substantial municipal thematic GIS capacity. The public open-data site currently provides planning, environmental and older base-cartographic evidence; a current, reusable amenity catalogue remains unverified.

