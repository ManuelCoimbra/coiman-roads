# AML Trees and Green Infrastructure Category Audit

**Checked:** 30 December 2026  
**Scope:** All 18 municipalities in the Área Metropolitana de Lisboa.  
**Status:** Public-source research and metadata inspection only. No datasets were downloaded, imported, cached, transformed or tested in a CMR application.

## 1. Purpose and category boundaries

This audit compares evidence for:
- Individual urban trees and palms, including inventories, species, location and management attributes.
- Public parks, gardens, urban green spaces and municipal green-space polygons.
- Tree planting, replacement, maintenance and urban-forestry programmes.
- Publicly identified ecological or green corridors where the source clearly describes them.

Keep individual tree assets separate from green-space polygons, forestry/land-cover datasets, protected habitats, planting announcements and maintenance contracts. A park listing does not constitute a tree inventory. A planting count does not establish the current surviving tree population. A public map does not establish an open licence or permission to redistribute its content.

Evidence codes retain the definitions in the [AML Municipal Category Coverage Matrix](aml-municipal-category-coverage-matrix.md):
- **R:** exact dataset record identified.
- **S:** public GIS service or relevant map layer identified or inspected.
- **P:** official portal or municipal source describes the category, without an exact reusable dataset/layer.
- **H:** historical, planning or secondary evidence.
- **—:** no category-specific evidence recorded in this review. This does not prove absence.

## 2. Regional comparison

| Municipality | Evidence | Main finding | Principal limitation |
|---|---|---|---|
| Alcochete | P | Official green-space directory lists parks and gardens. Recent municipal reporting describes tree planting and green-space renewal at Jardim do Rossio. | Site and planting evidence only. No municipality-wide tree register or reusable layer identified. |
| Almada | S | Municipal territorial-information catalogue identifies georeferenced tree, public-garden and urban-park layers, with WFS/WMS service endpoints. | Catalogue dates the information to 2021. Current feature dates, schema, licence and service access conditions remain unverified. |
| Amadora | P | Municipal Atlas includes a green-spaces map linked to the Strategic Arborisation Plan. Historical municipal indicators report tree inventories and green-space coverage. | The Atlas map is not a verified current tree-point dataset. Historical counts must retain their reference years. |
| Barreiro | P | Municipal environmental pages describe urban-tree management and report 907 trees planted over four years. The 2025 Bosquete do Bocage report records more than 1,000 initial trees and shrubs plus 87 additional trees. | Planting totals are project records, not a current georeferenced asset inventory. |
| Cascais | P | Municipal Tree Tag material lists Cascais among seven Portuguese municipalities participating in the initiative. The three trees described in the cited municipal article are in Almada, not Cascais. | The three highlighted trees are not a complete municipal inventory. No open dataset or current GIS service was verified. |
| Lisboa | R | Exact municipal **Arvoredo** dataset record identified. The portal declares CC0, GeoJSON, WGS84 and a bimonthly metadata update cadence; the catalogue record was updated 18 November 2026. | Inspect the actual resource for feature dates, schema, positional accuracy and current completeness. The catalogue metadata date is not a field-survey date. |
| Loures | S | Public equipment GIS service includes green-space layers. The municipality reported on 21 June 2024 that its individual urban-tree inventory was still being prepared, with a future public platform planned. | The 2024 announcement does not prove the inventory is now complete or publicly released. GIS green-space layers need layer-level metadata and rights checks. |
| Mafra | H | The 2024 municipal activity report records a pilot inventory of 694 trees at Jardim do Cerco and work on green-space polygons in the municipal GIS. A 2023/24 tree map is included in the Jardim do Cerco management-plan annexes. | Pilot-area evidence only. It does not establish a municipality-wide inventory or current public data access. |
| Moita | H | The Municipal Climate Action Plan lists principal urban green spaces and describes their environmental and social roles. The municipal urbanisation regulation includes tree-planting requirements. | Planning and policy evidence, not a current tree inventory or geospatial register. |
| Montijo | S | Existing municipal GIS discovery identifies green-area and equipped public-green-space layers. | Layer-level tree attributes, feature dates, schema, licence and public reuse rights remain unverified. |
| Odivelas | S | The municipal green-spaces GIS layer is visible in the municipal GIS service directory. The 2023 regulation requires a maintained georeferenced register of street trees and green spaces, with defined tree attributes. | The regulation says information is supplied to parish councils on request. It does not prove that the register is publicly downloadable or openly licensed. |
| Oeiras | R | Exact **Biodiversidade: Património Arbóreo** and **Espaços Verdes: Parques e Jardins** records identified on dados.gov.pt; both declare CC BY 4.0. | Tree-heritage record metadata quality is 44%; parks/gardens record is 56%. Both lack resource distributions, temporal coverage and update frequency. The parks/gardens description cites PDM 2015 and cartography from 2016, homologated in 2018. |
| Palmela | P | Municipal Regulation 1111/2025 establishes an urban-tree strategy and identifies classified trees and tree groups. Earlier municipal material describes a proposed georeferenced register. | A regulation and proposed register do not prove a public, complete, reusable tree dataset. |
| Seixal | P/H | The municipality reported that a complete tree inventory began in August 2025, with completion expected by the end of the first half of 2026. Municipal pages list parks and gardens. | The reviewed public sources do not confirm completion, publication or a reusable geospatial resource after the stated target date. |
| Sesimbra | — | No category-specific tree inventory, green-space GIS layer or sufficiently specific municipal source was verified in this review. | Research remains outstanding. This is not evidence that the municipality lacks trees, parks or datasets. |
| Setúbal | H | A municipal georeferenced tree and green-space inventory portal was announced in 2019, with the announcement updated in March 2025. It described tree and green-space characteristics and locations. | Current service availability, feature freshness, export, licence and present completeness were not verified. |
| Sintra | S | The municipal GIS directory lists a dedicated editing site named “Espaços Verdes e arvoredo do município”. | The directory establishes a municipal GIS workflow, not public query access, public visibility, completeness or reuse permission. |
| Vila Franca de Xira | S | Public tree-inventory viewer identified. The municipality states that it exposes tree and palm IDs, species, locations and survey dates. The 2024 management report says the georeferenced inventory was completed during 2024. | Public viewing is confirmed, but an underlying machine-readable export, service schema, CRS and explicit reuse licence remain unresolved. The 2024 and 2025 reported totals are separate snapshots. |

## 3. Source observations and interpretation

### 3.1 Strongest exact dataset candidates

**Lisboa:** [Arvoredo](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo) identifies the spatial location of Lisbon's trees. The catalogue declares CC0 and a GeoJSON resource, WGS84, and a bimonthly metadata cadence. The catalogue's 18 November 2026 update is a metadata timestamp. The separate [GeoJSON resource metadata](https://dados.cm-lisboa.pt/pt_PT/dataset/arvoredo/resource/268a877d-6d9b-4868-82d5-55e17b324f04) reports data last updated unknown, metadata last updated 14 September 2016, datastore inactive and source-file completeness unconfirmed. The linked ArcGIS tree layer reports a service data last-edit timestamp of 28 December 2026. That service edit timestamp is not an individual tree survey date.

**Oeiras:** [Biodiversidade: Património Arbóreo](https://dados.gov.pt/pt/datasets/biodiversidade-patrimonio-arboreo) describes municipal tree heritage and displays CC BY 4.0. The record was updated on 25 November 2026, but resource distribution, temporal coverage and update frequency are blank; metadata quality is 44%. A separate [Espaços Verdes: Parques e Jardins](https://dados.gov.pt/pt/datasets/espacos-verdes-parques-e-jardins) record also declares CC BY 4.0, was updated on 19 October 2026 and has 56% metadata quality. Its description cites the PDM 2015 green-structure plan and additional boundaries based on current orthophotos and topographic cartography from 2016, homologated in 2018. Resource distribution, temporal coverage and update frequency remain blank. Treat it as park/garden polygon evidence, not an individual tree inventory.

**Almada:** [Informação Territorial](https://www.cm-almada.pt/informacao-territorial?area-info=10305) identifies separate tree, public-garden and urban-park layers and lists WFS/WMS services. The page dates the source information to 2021. It is a useful exact service discovery lead, but no resource-level licence or current feature date was established.

### 3.2 Public GIS and municipal registers

- **Vila Franca de Xira:** the [municipal inventory page](https://www.cm-vfxira.pt/viver/ambiente/planos-e-gestao-municipal/plano-municipal-de-arborizacao-urbana-de-vila-franca-de-xira/inventario-municipal-de-arborizacao) links to a public viewer and describes tree-level attributes. The 2024 management report records 29,960 trees, 1,389 palms, 491 dry trees or palms, 378 empty tree pits and 240 stumps in tree pits in that reporting snapshot. A separate 2025 report gives 32,256 georeferenced elements. These are different snapshots and must not be added together or presented as a current live count.
- **Sintra:** the [municipal GIS site directory](https://sig.cm-sintra.pt/MuniSIG/REST/sites) lists an editing site for green spaces and municipal trees. The directory alone does not establish public access to the underlying layer.
- **Odivelas:** the [2023 Green Spaces, Parks and Gardens Regulation](https://aginvest.cm-odivelas.pt/cmodivelas/uploads/document/file/9736/regulamento_de_espacos_verdes__parques_e_jardins___dre.pdf) requires a georeferenced register of street trees and green spaces. It specifies species, height, perimeter, general condition, interventions, needs, parish, location and photographs for tree records. This is a municipal management obligation, not a public open-data licence.
- **Loures:** the [21 June 2024 inventory announcement](https://www.cm-loures.pt/noticia.aspx?displayid=15972) describes a geographic database for individual trees and a planned public platform. Its current completion and publication status remain unverified.

### 3.3 Historical, policy and project evidence

- **Amadora:** the [Atlas](https://cm-amadora.pt/pt/territorio/informacao-geografica/atlas.html) includes a green-spaces map associated with the Strategic Arborisation Plan. A 2014 territorial report records 26,589 trees in treated public space and 99 km of tree alignments. Those figures are historical.
- **Barreiro:** municipal environmental information reports 907 trees planted over four years. The [Bosquete do Bocage project](https://www.cm-barreiro.pt/bosquete-do-bocage-e-um-novo-espaco-verde-urbano-que-continua-a-crescer/) records more than 1,000 trees and shrubs in its initial phase and 87 additional trees in 2025. These are planting activities, not a surviving-tree inventory.
- **Mafra:** the 2024 municipal activity report records 694 trees in the Jardim do Cerco pilot inventory. The [Jardim do Cerco management-plan annex](https://www.cm-mafra.pt/cmmafra/uploads/writer_file/document/11311/02_anexos.pdf) includes a 2023/24 tree-location map. This is not municipality-wide coverage.
- **Moita:** the [Municipal Climate Action Plan](https://www.cm-moita.pt/cmmoita/uploads/writer_file/document/10350/irradiare_pmac_final_moita.pdf) identifies seven principal urban green spaces. The urbanisation regulation describes tree planting along pedestrian routes and parking areas. Neither source provides a current georeferenced inventory.
- **Palmela:** [Regulation 1111/2025](https://www.cm-palmela.pt/cmpalmela/uploads/writer_file/document/27462/dr_30_09_25.pdf) establishes a municipal urban-tree strategy and provisions for classified trees and tree groups. A proposed register in earlier draft material must not be represented as an operational public dataset.
- **Seixal:** the [municipal tree-management article](https://www.cm-seixal.pt/noticia/importancia-das-arvores-nas-alteracoes-climaticas) says the full inventory began in August 2025 and was expected to finish by the end of the first half of 2026. The reviewed source does not confirm the post-deadline publication status.
- **Setúbal:** the [municipal georeferenced tree-heritage announcement](https://noticias.mun-setubal.pt/ambiente/patrimonio-arboreo-com-georreferenciacao/) describes a public portal for trees and green spaces, originally announced in 2019 and updated in March 2025. Current service status and reuse rights remain unverified.
- **Cascais:** the [Tree Tag initiative](https://www.cm-almada.pt/almada-adere-a-campanha-tree-tag) lists Cascais among seven participating Portuguese municipalities. The three trees described in the cited municipal article are in Almada. This is regional programme evidence, not a Cascais tree register.
- **Alcochete:** municipal pages identify parks and gardens. Recent reporting describes planting at Jardim do Rossio and green-space maintenance actions. No municipality-wide tree register was identified.
- **Sesimbra:** no sufficiently specific source was verified during this review. Retain the category as not evidenced and revisit through the municipal GIS and environment discovery routes.

## 4. National reference layer

The national [ICNF Arvoredo de Interesse Público dataset](https://dados.gov.pt/pt/datasets/arvoredo-de-interesse-publico/) identifies trees and tree groups classified as being of public interest. Its licence is not specified in the catalogue. The separate [DGT SRUP: Árvores de Interesse Público record](https://dados.gov.pt/pt/datasets/srup-arvores-de-interesse-publico) describes the geographic restriction associated with classified trees and displays CC BY 4.0.

These national layers are useful for legally classified heritage and protection context. They are not substitutes for complete municipal street-tree or park inventories. A national classified-tree record must retain its legal classification and source provenance.

## 5. Cross-municipality findings

1. **Two exact dataset records** were identified: Lisboa and Oeiras. Their licence labels differ. Lisboa has a recent ArcGIS service edit timestamp but old/incomplete GeoJSON resource metadata; feature survey dates and completeness remain unknown.
2. **Six municipal GIS/service leads** were identified: Almada, Loures, Montijo, Odivelas, Sintra and Vila Franca de Xira. Public visibility and reuse rights differ; a service directory is not an open-data licence.
3. **Six municipalities have official category or programme evidence** without a verified reusable tree resource: Alcochete, Amadora, Barreiro, Cascais, Palmela and Seixal.
4. **Four municipalities have historical or planning evidence** that requires current verification: Mafra, Moita, Seixal and Setúbal.
5. **Sesimbra remains unassessed** for this category.
6. Tree inventory progress and publication status must be rechecked where a municipality announced a target completion date in 2026.
7. Park and green-space boundaries, individual trees, tree rows, woodlands, protected habitats and classified heritage require distinct feature types and semantics.

The evidence groups overlap for Seixal, which has both programme evidence and an unresolved inventory timeline. The evidence codes are a discovery summary, not a ranking of municipal environmental quality or tree coverage. The 18 municipalities have not been compared using a common tree-count denominator or a consistent definition of urban green space.

## 6. Follow-up priorities

1. Verify the current public status and underlying service of the Vila Franca de Xira tree viewer.
2. Inspect the Lisboa ArcGIS layer's published metadata and Oeiras resource distributions, schemas, CRS, feature dates and attribution/licence details. Do not open catalogue Transferir links.
3. Confirm whether Loures and Seixal completed and published their announced inventories.
4. Inspect the municipal GIS layers for Almada, Odivelas, Sintra, Montijo and the green-space services already identified for the Priority A/B municipalities.
5. Revisit Sesimbra through its official GIS and environmental source directories.
6. Compare the national classified-tree records with municipal records without treating them as complete municipal inventories.

## 7. Data and approval boundaries

This audit records public-source descriptions and catalogue metadata only. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformations, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

A public map or a dataset catalogue entry does not prove completeness, positional accuracy, current tree condition, public access to every green space, legal reuse rights or permission to redistribute imagery. Follow the [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md) and the [AML laptop-first development and storage plan](../../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) before any separately approved data operation.
