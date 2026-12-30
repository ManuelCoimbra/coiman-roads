# AML Play and Recreation Category Audit

**Checked:** 30 December 2026  
**Scope:** All 18 municipalities in the Área Metropolitana de Lisboa.  
**Status:** Public-source research and review of existing municipal GIS metadata only. No datasets were downloaded, imported, cached, transformed or tested in a CMR application.

## 1. Purpose and category boundaries

This audit compares public play and recreation facilities across the same 18 municipalities. It covers:
- Children's playgrounds and other spaces of play and recreation.
- Outdoor fitness and exercise equipment.
- Public sports courts, pitches and specialised outdoor sports facilities.
- Skateparks, BMX facilities, bike parks and other active-recreation installations.
- Multi-use recreation parks where the individual facility types can be distinguished.

Keep these classes separate. A park polygon does not identify every facility inside it. A sports-facility dataset does not establish a playground inventory. A playground listing does not establish accessibility, safety certification, current condition, free entry or opening status. School facilities, private venues and ticketed attractions must not be treated as unrestricted public assets.

The evidence codes follow the [AML Municipal Category Coverage Matrix](aml-municipal-category-coverage-matrix.md):
- **R:** exact dataset record identified.
- **S:** public GIS service or relevant map layer identified or inspected.
- **P:** official portal or municipal source describes the category, without an exact reusable dataset/layer.
- **H:** historical, planning or secondary evidence.
- **—:** no category-specific evidence recorded. This does not prove absence.

## 2. Regional comparison

| Municipality | Evidence | Main finding | Principal limitation |
|---|---|---|---|
| Alcochete | P | The municipal directory describes Parque Desportivo e de Lazer do Valbom, with tennis courts, bate-bolas, acceleration tracks and youth facilities. | Named-site directory only. No complete reusable geospatial inventory identified. |
| Almada | P | Municipal pages describe playgrounds, outdoor fitness, beach-volleyball and football courts, skate facilities and adventure recreation at several parks. | Strong named-site evidence, but no complete municipal play/recreation inventory established in this review. |
| Amadora | P | Municipal park pages document playgrounds, inclusive play equipment, sports courts, skate/cycle facilities and outdoor fitness. | Individual park pages do not form a complete geospatial inventory. Some pages describe works from earlier years; current condition needs confirmation. |
| Barreiro | P | Parque da Cidade includes a playground, four tennis courts, skate and BMX tracks, a climbing wall and other recreation facilities. | One major park description, not a municipality-wide asset register. |
| Cascais | R | Exact GeoCascais **Equipamentos Desportivos** record declares WGS84 and CC BY 4.0 through its linked licence entry. GeoJSON resource updated 23 December 2026 (184 KiB); datastore inactive. | Resource update is not a feature survey date. Sports facilities do not establish playground completeness or public access. Dataset-specific attribution wording remains to confirm. |
| Lisboa | R | Exact **Parques Infantis** dataset record declares CC0 and lists GeoJSON. The catalogue also lists a separate outdoor-fitness dataset. | The playground record labels its CRS “WGS84 (WKID:3857)”. WKID 3857 identifies WGS 84 / Pseudo-Mercator, a projected CRS distinct from EPSG:4326. The label is imprecise, not inherently contradictory. The separate [GeoJSON resource record](https://dados.cm-lisboa.pt/dataset/parques-infantis/resource/74208cbf-873b-492b-81e6-b373b63db1b3) reports data last updated unknown, metadata last updated 6 June 2016, datastore inactive and source-file completeness unconfirmed. Feature dates, completeness and exact layer metadata still require inspection. |
| Loures | S | The earlier Priority A service audit identified sport and recreation/green-space layers in the municipal public-equipment GIS service. Municipal park pages also describe playgrounds, polidesportivos and outdoor exercise equipment. | The exact play-layer IDs and feature dates were not rechecked in this category pass. Reuse rights remain unknown. |
| Mafra | P | The municipal sports directory describes the 22 ha Parque Desportivo Municipal, a playground, skatepark, sports facilities and outdoor recreation. Parque de Santa Marta adds play, padel, tennis, mini-golf and outdoor fitness. | Facility-directory evidence, not a complete geospatial inventory. Access and booking conditions vary by facility. |
| Moita | P | The municipal guide to Parque Municipal identifies a playground and fitness equipment. A 2021 municipal report records playground maintenance and safety-surface replacement. | The maintenance report is dated and does not establish current status. No complete municipal asset inventory identified. |
| Montijo | P | Municipal Assembly minutes list multiple named playgrounds in the municipality. | Minutes provide a document-based list, not a current geospatial layer. Current condition and public access require confirmation. |
| Odivelas | P | The municipal sports-equipment charter and municipal material document playgrounds, parks, sports facilities, outdoor exercise circuits and bike facilities. | The charter is a planning/inventory document, not a verified current downloadable dataset. |
| Oeiras | R | Two exact catalogue records were identified: **Equipamentos de Utilização Coletiva: Espaços Verdes e Recreio** and **Equipamentos de Jogo e Recreio**. Both display CC BY 4.0. | The records have missing resource distributions, temporal coverage and update frequency. Metadata quality is 56% and 44%, respectively. Exact data files and feature dates remain unverified. |
| Palmela | S | The municipal InfoBase GIS legend includes sport-equipment feature classes. Municipal records also document public play areas and sports spaces. | The inspected legend does not establish a dedicated playground layer, populated features, current dates or reuse terms. |
| Seixal | S | The municipal ArcGIS service has identified play-area, urban-park/garden and allotment layers (786, 787 and 839). The municipal parks directory lists playgrounds, outdoor fitness and sports courts at named sites. | Layer-level feature dates, completeness and reuse rights remain unresolved. The service is not permission for bulk extraction or redistribution. |
| Sesimbra | P | Parque Augusto Pólvora includes a playground, skatepark, fitness station, EcoParque and outdoor recreation facilities. | This confirms one major public recreation site, not a complete municipal inventory. |
| Setúbal | P | The municipal sports directory lists parks, outdoor fitness, sports courts, BMX, skate and other recreation facilities. | Category directory rather than a verified complete geospatial inventory. |
| Sintra | P | Municipal sources document playgrounds and recreation facilities in Rinchoa-Fitares, São João das Lampas, Chão de Meninos, São Marcos and Magoito. | Project and park pages are not a current municipality-wide inventory. |
| Vila Franca de Xira | H | The earlier Priority C audit records municipal playground inventories integrated into ArcGIS Online. Public park pages independently confirm individual playgrounds. | The inventory appears to be internal or access-controlled. Public sharing, exact layer IDs, machine-readable access and reuse licence were not established. |

## 3. Dataset and service observations

### 3.1 Exact catalogue records

**Lisboa:** [Parques Infantis](https://dados.cm-lisboa.pt/pt_PT/dataset/parques-infantis) is an exact municipal dataset record. It declares CC0 and lists a GeoJSON resource. The catalogue says the metadata is updated bimonthly and records a metadata update on 18 November 2026. That date is not a feature-survey date. Its CRS label, “WGS84 (WKID:3857)”, identifies the WGS84 datum with the Web Mercator projection. The separate GeoJSON resource metadata reports data last updated unknown, metadata last updated 6 June 2016, datastore inactive and source-file completeness unconfirmed. The service-layer CRS and GeoJSON export behaviour should be recorded separately; do not treat EPSG:3857 and EPSG:4326 as interchangeable. The [municipal tourism and leisure catalogue](https://dados.cm-lisboa.pt/dataset/?groups=turismo&organization=municipio-de-lisboa) separately lists **Equipamentos de Fitness ao Ar Livre** as GeoJSON.

**Cascais:** [Equipamentos Desportivos](https://dadosabertos.cascais.pt/pt_BR/dataset/geocascais-equipamentodesportivo) is an exact sports-facility dataset record. It lists multiple formats and declares WGS84 and Creative Commons Attribution. The GeoJSON resource reports a 23 December 2026 update and inactive datastore. The linked licence entry identifies CC BY 4.0 for data. This timestamp is not a feature survey date. It should not be used as evidence of playground completeness.

**Oeiras:** [Espaços Verdes e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-de-utilizacao-coletiva-espacos-verdes-e-recreio) and [Equipamentos de Jogo e Recreio](https://dados.gov.pt/pt/datasets/equipamentos-jogo-recreio) are exact catalogue records. Both declare CC BY 4.0. The first describes public play/recreation areas, other green-space facilities, parks and gardens. The second describes fitness, play and recreation equipment. Their resource distributions, temporal coverage and update frequency are missing. Catalogue presence is not proof that a downloadable resource is currently available.

### 3.2 Municipal GIS services

**Loures:** the [Priority A dataset audit](aml-priority-a-dataset-audit.md) records a municipal public-equipment ArcGIS service with sport and green-space/recreation layers. The service uses EPSG:3763 and supports JSON, GeoJSON and PBF query formats. The exact play-layer identifiers, current feature dates and reuse terms remain unresolved.

**Seixal:** the [SERV_GEST_MUNI_INTER layer directory](https://sig.cm-seixal.pt/arcgis/rest/services/SERV_GEST_MUNI_INTER/MapServer/layers) identifies layers 786, 787 and 839 for play areas, urban parks/gardens and allotments. The earlier service inspection records EPSG:3763 and query formats. No reuse licence or complete current feature date was established. The municipality's [Espaços Verdes directory](https://www.cm-seixal.pt/espacos-verdes) independently describes facilities at named parks.

**Palmela:** the [InfoBase map legend](https://geoportal.cm-palmela.pt/arcgis/rest/services/InfoBase/MapServer/legend) includes sport-equipment feature classes. A legend entry alone does not establish that a dedicated playground layer exists or that the records are publicly reusable.

**Vila Franca de Xira:** the earlier Priority C audit records municipal playground inventories integrated into ArcGIS Online. Treat these as internal-data leads until public sharing, layer metadata and reuse rights are demonstrated.

### 3.3 Municipal directory and project evidence

- **Alcochete:** [Espaços Verdes e Desporto ao Ar Livre](https://www.cm-alcochete.pt/Detalhe/espacos-verdes) describes Valbom and municipal outdoor sports facilities.
- **Almada:** [Desporto e Aventura](https://www.cm-almada.pt/visitar/experimentar/desporto-e-aventura) describes multiple recreation sites. The [Parque Urbano da Costa da Caparica](https://www.cm-almada.pt/parque-urbano-costa-caparica) has children's play areas and sports courts; [Parque da Juventude](https://www.cm-almada.pt/parque-da-juventude-de-almada) includes a skatepark and sports courts.
- **Amadora:** [Parque das Artes e do Desporto](https://www.cm-amadora.pt/pt/desporto-lazer/parques-e-jardins/914-parque-das-artes-e-do-desporto.html) lists sports courts, disc golf, walking circuits and outdoor fitness. Other municipal pages document inclusive play equipment at Parque da BD and playgrounds at Parque Central and Parque do Neudel.
- **Barreiro:** [Parque da Cidade](https://www.cm-barreiro.pt/locais/parque-da-cidade/) documents multiple sports and recreation facilities.
- **Loures:** the municipal [Parques e equipamentos de lazer](https://cm-loures.pt/AreaConteudo.aspx?DisplayId=1930) directory describes playgrounds, polidesportivos and maintenance circuits at named parks.
- **Mafra:** the [Parque Desportivo Municipal](https://www.cm-mafra.pt/pages/972?poi_id=23) and [Parque de Santa Marta](https://www.cm-mafra.pt/pages/2359?poi_id=33) directories describe a range of play and sports facilities.
- **Moita:** the [2021 playground requalification report](https://www.portaldaeducacao.cm-moita.pt/noticias/51149/requalificacao-de-parque-infantis) records maintenance work; the [Parque Municipal guide](https://www.cm-moita.pt/cmmoita/uploads/writer_file/document/9807/guia_do_explorador_cmmoita_parq_mun_alt2.pdf) identifies playground and fitness equipment.
- **Montijo:** [municipal Assembly minutes](https://www.mun-montijo.pt/cmmontijo/uploads/document/file/18941/ata_6_de_25_de_junho___3a_ordinaria.pdf) list multiple named playgrounds. The list is documentary evidence, not a live asset register.
- **Odivelas:** the [Carta dos Equipamentos Desportivos](https://www.cm-odivelas.pt/cmodivelas/uploads/writer_file/document/331/carta_desportiva.pdf) documents playgrounds, sports facilities and outdoor exercise routes.
- **Sesimbra:** [Parque Augusto Pólvora](https://www.sesimbra.pt/viver/espacos-verdes/parque-augusto-polvora) combines playground, skate, fitness and nature-play facilities.
- **Setúbal:** the [municipal sports directory](https://www.mun-setubal.pt/equipamentos_desport/) lists parks and sports facilities. The [Jardim de Vanicelos playground](https://noticias.mun-setubal.pt/obras/camara-conclui-beneficiacao-do-parque-infantil-do-jardim-de-vanicelos/) was re-opened after maintenance in July 2026; this is a dated site-specific status report.
- **Sintra:** municipal project records document the [São João das Lampas playground](https://arquivo2026.cm-sintra.pt/territorial/intervencoes-no-espaco-publico/camara-de-sintra-inicia-construcao-do-parque-infantil-de-s-joao-das-lampas), [Rinchoa-Fitares](https://arquivo2026.cm-sintra.pt/institucional/camara-municipal/codigos-de-conduta-da-camara-municipal-de-sintra?catid=181&id=4061%3Aparque-urbano-de-rinchoa-fitares-outubro-2016&view=article) and the [Chão de Meninos requalification](https://arquivo2026.cm-sintra.pt/territorial/intervencoes-no-espaco-publico/requalificacao-do-parque-infantil-de-chao-de-meninos-sintra).
- **Vila Franca de Xira:** the [Espaços Verdes de Recreio e Lazer](https://www.cm-vfxira.pt/viver/ambiente/planos-e-gestao-municipal/espacos-verdes-de-recreio-e-lazer) pages list public spaces; individual entries such as [Jardim Municipal José Álvaro Vidal](https://www.cm-vfxira.pt/viver/ambiente/planos-e-gestao-municipal/espacos-verdes-de-recreio-e-lazer/poi-78/jardim-municipal-jose-alvaro-vidal) describe playground and outdoor-gym facilities.

## 4. Coverage and data-readiness findings

- All 18 municipalities have at least one official source or previously identified GIS lead for play/recreation.
- Exact catalogue dataset records were identified for Lisboa, Cascais and Oeiras. These records have different scope and metadata quality; they do not represent equivalent inventories.
- GIS service leads exist for Loures, Palmela and Seixal. Layer-level details and reuse rights remain unresolved.
- Vila Franca de Xira has an internal-inventory lead, but public sharing and reuse permission are not established.
- The other municipalities are supported mainly by named-site directories, project records, sports charters or meeting minutes.
- No common denominator exists for the number of playgrounds, courts or other recreation assets across the 18 municipalities.
- The audit does not compare the quality, safety, accessibility or provision level of municipal recreation services.

## 5. Product interpretation

Sports and recreation facilities can be useful destination/context information for CMR Wiki and CMR Maps after identity, geometry, access, source rights and freshness checks. Navigation must not treat a facility point as proof of a public entrance, opening hours, free admission or an accessible route. What If? may use validated facility coverage for non-operational service-distribution scenarios. Each product requires its own data acceptance decision.

## 6. Next research actions

1. **Lisboa:** inspect the source ArcGIS layer metadata and reconcile it with the old GeoJSON resource metadata. Identify feature dates, fields and completeness without opening the Transferir link.
2. **Oeiras:** inspect the two catalogue records' resource distributions and source metadata. Confirm whether the declared CC BY 4.0 licence applies to the actual files.
3. **Cascais:** inspect the sports dataset's exact attribution wording, resource timestamps, schema and facility classifications.
4. **Loures, Palmela and Seixal:** identify exact play/recreation layer IDs, feature dates, fields, sharing status and licence terms from public metadata only.
5. **Vila Franca de Xira:** establish which playground layers are publicly shared without requesting access or contacting the provider.
6. Continue municipal research where only project-specific or historical evidence exists, especially Montijo, Moita, Palmela and the smaller municipalities.

## 7. Approval boundary

This audit covers public portals, published catalogue records, public service descriptions, municipal reports and existing documented GIS metadata. It does not authorise bulk queries, downloads, scraping, automated harvesting, dataset imports, local storage, caching, transformations, provider contact, credentials, API integration, redistribution, publication, paid services or production use.

A public map or catalogue record does not establish permission to reuse the data. A listed facility does not establish that it is currently open, safe, accessible or maintained. Follow the [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md) before any separately approved data operation or implementation.
