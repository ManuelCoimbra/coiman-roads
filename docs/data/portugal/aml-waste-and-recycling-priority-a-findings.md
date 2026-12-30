# AML Waste and Recycling: Priority A Findings

**Municipalities:** Lisboa, Cascais, Almada, Loures and Seixal.  
**Research date:** 30 December 2026.

## Lisboa

- **Evidence:** R. The municipal [Ecoponto dataset](https://dados.cm-lisboa.pt/dataset/ecoponto) declares CC0 and lists GeoJSON. Metadata updated 18 November 2026; stated bimonthly cadence.
- **Source:** [Lisboa Geodados recycling layer](https://geodados-cml.hub.arcgis.com/datasets/CML::amb-reciclagem-1/explore?layer=2).
- **Limitations:** Catalogue CRS label “WGS84 (WKID:3857)” denotes the WGS84 datum with Web Mercator projection. ArcGIS layer metadata confirms spatial reference 102100 (3857); the GeoJSON export format is listed. The separate GeoJSON resource record has unknown data-update and creation dates and no views. The ArcGIS layer's 28 December 2026 edit timestamp is not a feature survey date. Completeness remains unknown. No complete all-waste container inventory or operational status was established.
- **Next check:** exact GeoJSON metadata, geometry CRS, feature fields, accepted streams, feature dates and source completeness. Acquisition requires separate approval.

## Cascais

- **Evidence:** P. AML identifies EMAC/Cascais as lower-tier collection and Tratolixo as upper-tier treatment. [Tratolixo](https://www.tratolixo.pt/actividade-e-infra-estruturas//recepcao-e-tipologia-de-residuos) confirms Cascais, Mafra, Oeiras and Sintra are in its service area. The municipal [waste regulation](https://www.cm-cascais.pt/sites/default/files/anexos/gerais/regulamentoderesiduossolidosdomunicipiodecascais.pdf) distinguishes containers, ecopoints and ecocentres.
- **Limitations:** no exact reusable municipal point dataset or open geospatial layer was established. Treatment infrastructure is not the same as public drop-off facilities. The regulation is not a current facility inventory.
- **Next check:** current EMAC/municipal facility finder, ecopoint/ecocentre locations, access conditions, data owner and reuse terms.

## Almada

- **Evidence:** R. The municipal [Gestão Territorial catalogue](https://www.cm-almada.pt/taxonomy/term/10010?page=230) identifies three exact records dated 2021: **Centros de receção de resíduos**, **Ecoponto** (paper, glass and batteries) and **Oleões**. WFS and WMS endpoints are listed under the municipal waste GIS service.
- **Operational division:** the municipality says Amarsul manages selective-recycling ecopoints, while the municipality manages undifferentiated and organic-waste containers. See [municipal FAQ](https://www.cm-almada.pt/perguntas-frequentes?page=7).
- **Limitations:** resource-level licence is not stated in the inspected catalogue entry. Endpoint availability, feature freshness, schemas and CRS remain unverified.
- **Next check:** verify each exact WFS/WMS layer and licence, then reconcile municipal records with the Amarsul finder.

## Loures

- **Evidence:** P. AML identifies SIMAR Loures/Odivelas as lower-tier collection and Valorsul as upper-tier treatment. [SIMAR waste information](https://www.cm-loures.pt/AreaConteudo.aspx?DisplayId=1765) describes ordinary collection, bulky waste, green waste and special collections. [Valorsul ecopoint map](https://www.valorsul.pt/pt/area-de-utilizador/ecopontos/) provides locations in its area, including Loures.
- **Limitations:** the municipal page describes service responsibility and collection requests, not a reusable geospatial asset register. The Valorsul interactive map is not a confirmed bulk dataset/API.
- **Next check:** determine whether SIMAR has a public location service or downloadable point data, and whether the Valorsul map exposes documented reuse terms.

## Seixal

- **Evidence:** S. The municipal [ArcGIS service](https://sig.cm-seixal.pt/arcgis/rest/services/SERV_GEST_MUNI_INTER/MapServer/layers) contains the **Resíduos urbanos** group, layer 690, with:
  - 682 conventional containers;
  - 683 semi-underground containers;
  - 684 underground containers;
  - 685 ecopoints;
  - 686 used-oil containers;
  - 687 used-clothing containers;
  - 688 ecoparks;
  - 689 ecocentres;
  - 751 litter bins;
  - 772 municipal hygiene centre.
- **Technical metadata:** JSON, GeoJSON and PBF; EPSG:3763; several feature layers cap responses at 2,000 records. Layer 686 states last update 14 May 2020. Layers 688 and 689 state last update 2020. Other layer freshness is not established by these records.
- **Operational evidence:** [Seixal waste services](https://www.cm-seixal.pt/limpeza-urbana/residuos) distinguishes municipal waste collection, Amarsul ecopoints, door-to-door service, construction waste, oils and other streams. [Ecocentro Vale de Milhaços](https://www.cm-seixal.pt/noticia/ecocentro-de-vale-de-milhacos-ao-servico-dos-municipes) confirms a public facility.
- **Limitations:** no open licence or redistribution permission was confirmed. Query support is not permission to bulk query, cache or republish.
- **Next check:** exact licence and attribution, layer field definitions, last-edit dates and operational semantics. Do not query features before separate approval.
