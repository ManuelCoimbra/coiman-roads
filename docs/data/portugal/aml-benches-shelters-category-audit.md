# AML Benches and Shelters Category Audit

**Status:** Balanced source comparison across all 18 AML municipalities. **Research date:** 30 December 2026. **Scope:** Public seating and public waiting shelters, including park and street benches, integrated seating, covered rest areas and public-transport shelters. This is source discovery, not a complete asset inventory or condition survey.

## 1. Regional result

Official evidence of benches, seating or public waiting shelters was identified in all **18 municipalities**. Evidence quality is uneven. Most sources describe individual parks, streets, refurbishment projects, maintenance responsibilities or procurement rather than a reusable geospatial inventory.

| Evidence | Municipalities | Meaning |
|---|---|---|
| P | Alcochete, Almada, Amadora, Barreiro, Cascais, Lisboa, Loures, Mafra, Moita, Montijo, Odivelas, Palmela, Seixal, Sesimbra, Setúbal, Sintra, Vila Franca de Xira | Official municipal or parish sources identify existing assets, maintenance, installation or public-space projects. |
| H | Oeiras | Historical municipal-related evidence identifies benches at a named public park; no current asset inventory was established. |

These codes describe evidence strength, not the number, condition, distribution or accessibility of assets. No municipality yielded an exact, openly licensed, reusable general-purpose inventory of public benches and shelters in this research pass.

## 2. Municipality-by-municipality findings

- [Priority A findings](aml-benches-shelters-priority-a-findings.md): Lisboa, Cascais, Almada, Loures and Seixal.
- [Priority B findings](aml-benches-shelters-priority-b-findings.md): Odivelas, Palmela, Mafra, Sintra, Barreiro, Montijo and Alcochete.
- [Priority C findings](aml-benches-shelters-priority-c-findings.md): Oeiras, Amadora, Vila Franca de Xira, Sesimbra, Setúbal and Moita.

## 3. Regional public-transport source: TML IDE

Transportes Metropolitanos de Lisboa (TML) publishes a public geographic data infrastructure with a Geoportal and an OGC API Features service. The API landing page declares a CC BY 4.0 licence.

The collection **Intervenções amL** describes the geographic record of completed, ongoing or planned physical interventions at Carris Metropolitana stop infrastructure across AML. Its description includes refurbishment, relocation, installation of new equipment, accessibility improvements and structural maintenance. The published schema/queryables expose geometry, id, type, name, location, dataProvider and address. The storage CRS is EPSG:4326.

This is a valuable regional discovery and change-tracking source for public-transport stop infrastructure. It is **not yet a verified inventory of existing benches or shelters**:
- The exposed schema does not identify a dedicated shelter, bench, seat or shelter-component field.
- The collection represents interventions, not necessarily the complete current asset state.
- The inspected metadata does not establish feature dates, intervention status values, completeness, update cadence or municipal distribution.
- No feature records were queried or downloaded in this audit.

TML also publishes Carris Metropolitana stop locations derived from GTFS for all 18 AML municipalities. A stop point does not prove that a shelter, seat, accessible waiting area or weather protection exists at that stop.

Sources: [TML IDE overview](https://www.tmlmobilidade.pt/0/ide-infraestrutura-de-dd/), [TML OGC API landing page and licence](https://geoportal.tmlmobilidade.pt/ogc-api), [Intervenções amL collection](https://geoportal.tmlmobilidade.pt/ogc-api/collections/dados_harmonizados_intervencoes), [collection queryables](https://geoportal.tmlmobilidade.pt/ogc-api/collections/dados_harmonizados_intervencoes/queryables).

## 4. Metropolitan accessibility evidence

TML's *Plano de Acessibilidades e Transportes de Pessoas com Deficiência na área metropolitana de Lisboa*, February 2025, analyses public-transport stops and interfaces. It reports that **60.7% of stops are accessible to wheelchair users** under the study's criteria. It identifies obstacles on pedestrian access routes, shelter configurations that restrict access, insufficient clearance from the pavement edge and other street furniture obstructing access.

The study also notes that many shelters are modular and that removing one or more side panels may improve access without replacing the complete shelter. The report is a metropolitan diagnostic, not a current stop-by-stop inventory or a legal certification of individual sites.

Sources: [TML accessibility plan, shelter design discussion](https://www.tmlmobilidade.pt/wp-content/uploads/2025/04/PETPCD_REL_A3_v04-1.pdf#page=143), [TML accessibility plan, stop accessibility assessment](https://www.tmlmobilidade.pt/wp-content/uploads/2025/04/PETPCD_REL_A3_v04-1.pdf#page=197).

## 5. Important municipal patterns

### Lisboa

The municipality's 2024 response about the public-space advertising concession described **2,000 planned public-transport shelters**, of which 1,700 had been approved at that point, including 40 with support bars instead of conventional seats. This is a dated programme snapshot, not proof that all units were installed or remain in place. The explanation also raises a key CMR distinction: a support/leaning bar is not a seat.

Lisboa's public map-service directory contains a *Mobiliário Urbano* group, but the inspected layer list identifies fitness equipment, kiosks, stalls, automatic public toilets, playgrounds and water points. It does not expose a clear general bench or bus-shelter layer. The open-data catalogue also did not establish a general bench/shelter dataset in this pass.

Sources: [2024 reporting on the municipal shelter concession](https://observador.pt/2024/11/23/grupo-de-cidadaos-exige-reposicao-de-todos-os-bancos-das-paragens-de-autocarro/), [Lisboa municipal map-layer directory](https://websig.cm-lisboa.pt/MuniSIG/REST/sites/LxInterativa/map/layerlist), [Lisboa open-data catalogue](https://dados.cm-lisboa.pt/pt_PT/dataset?license_id=cc-by&organization=municipio-de-lisboa).

### Amadora

The municipality's park and garden directory describes benches and integrated table/bench seating at several public spaces, including Parque Fonte das Avencas, Jardim da Mina, Jardim Central de São Brás and Jardim 25 de Abril. These pages are useful place-level evidence, not a point inventory of each seat.

Sources: [Parque Fonte das Avencas](https://www.cm-amadora.pt/pt/territorio/informacao-geografica/99-conteudos/desporto-lazer/parques-e-jardins/1972-parque-fonte-das-avencas.html), [Jardim da Mina](https://www.cm-amadora.pt/pt/desporto-lazer/parques-e-jardins/698-jardim-da-mina.html), [Jardim Central de São Brás](https://www.cm-amadora.pt/pt/desporto-lazer/parques-e-jardins/875-jardim-central-de-sao-bras.html), [Jardim 25 de Abril](https://www.cm-amadora.pt/pt/territorio/informacao-geografica/99-conteudos/desporto-lazer/parques-e-jardins/699-jardim-25-de-abril.html).

### Mafra

Mafra's official municipal pages record 17 newly installed urban benches at Parque Desportivo Municipal in October 2025 and replacement of damaged benches and planters on Avenida 25 de Abril in December 2025. Its municipal page titled *Mobiliário urbano* also lists located street furniture sites, including several Ericeira and Mafra bus-stop locations, but the page does not clearly define the asset type or establish that every listed point has a shelter or seat. Treat it as a lead requiring classification, not a shelter inventory.

Sources: [17 ODS benches at Parque Desportivo](https://www.cm-mafra.pt/pages/1129?news_id=8238), [Avenida 25 de Abril bench replacement](https://www.cm-mafra.pt/pages/1144?news_id=8576), [Mobiliário urbano location list](https://www.cm-mafra.pt/pages/3861).

### Vila Franca de Xira

The 2025 Alverca–Sobralinho riverside route includes benches with solar-powered charging points. Earlier municipal project records describe benches in Parque Urbano da Quinta da Flamenga and other public spaces. The examples demonstrate that furniture can include powered features and must be modelled as a bench plus optional equipment, not as a generic charging station.

Sources: [Alverca–Sobralinho riverside project](https://www.cm-vfxira.pt/municipio/camara-municipal/comunicacao/noticias/noticia/novo-caminho-ribeirinho-com-infraestruturas-inteligentes-e-sustentaveis), [Quinta da Flamenga park project](https://www.cm-vfxira.pt/frontoffice/pages/50?news_id=3280).

## 6. Public-transport shelter responsibility and data semantics

The municipal/operator relationship must be recorded per network and contract. In an Almada case reported in 2023, Carris Metropolitana stated that public-space furniture such as shelters was the municipality's responsibility, while stop locations were agreed with the 18 municipalities. Do not generalise this specific statement into a universal ownership rule for every operator, concession or stop.

The Alentejo Central concession contract is outside AML, but illustrates why contract-specific responsibility matters: it assigns shelters at equipped stops to municipalities, while the operator is responsible for stop posts and public information at stops without shelters. Do not apply that contract's terms to AML.

Sources: [Almada shelter responsibility report](https://almadense.pt/mobilidade/carris-metropolitana-utentes-pedem-abrigos-nas-paragens-a-camara-de-almada/), [Alentejo Central contract example, not applicable to AML](https://www.cimac.pt/wp-content/uploads/2022/08/Contrato_Concessao_VF.assinado.pdf#page=29).

## 7. Data model and category boundaries

Keep these asset classes distinct:
- **Public bench:** fixed seat in a street, square, park, waterfront, trail or other public space.
- **Integrated seating:** seating incorporated into planters, retaining walls, landscape structures or tables.
- **Table with benches:** picnic or social table set, with separate seat geometry only if the source provides it.
- **Support/leaning rail:** allows a person to lean or rest briefly; it is not a seat.
- **Bus-stop shelter:** roof and supporting structure at a public-transport stop.
- **Shelter component:** side panel, rear panel, roof, wind screen, lighting, advertising panel or other replaceable component.
- **Bus-stop post:** identifies a stop but is not a shelter.
- **Covered public waiting/rest area:** pavilion, pergola, canopy or other public structure, not necessarily associated with transport.
- **Commercial/private furniture:** café or restaurant seating and licensed private occupation; exclude from public municipal asset coverage unless a public-use agreement is explicitly documented.

A CMR asset record should include:
- Stable asset ID, asset class, geometry, municipality, parish and exact source.
- Owner, operator, maintenance authority and concession/contract where known.
- Installation, inspection, maintenance, refurbishment and removal dates as separate events.
- Operational/condition state and evidence date.
- Seat count, seat type, backrest, armrests, approximate seat height and transfer/companion space where sourced.
- Shelter roof, side/rear panels, weather protection, lighting, real-time information, advertising panels and support rails.
- Step-free approach, clear pedestrian width, boarding-area relationship, wheelchair waiting space and obstruction/accessibility assessment.
- Shade source, surface condition, nearby crossings and proximity to public transport only where evidenced.
- Public access restrictions, opening hours and seasonal validity where relevant.
- Licence, attribution, source update date, feature survey date, retrieval date, CRS, schema and known completeness limits.

Do not infer asset condition, accessibility or current availability from a point or photograph. A shelter's presence does not prove the stop is wheelchair-accessible. A bus-stop location does not prove a shelter or bench exists. A planned intervention does not prove completion.

## 8. Product suitability

- **Wiki:** document named public spaces, documented installations and dated municipal projects. Preserve whether an asset is existing, planned, under construction, removed or historical.
- **Maps:** show individual assets only after exact geometry, source rights, public access and current status are verified. Distinguish seats, leaning rails, shelters and bus-stop posts.
- **Navigation:** accessibility routing must consider the continuous route to the seat or shelter, boarding area, clear width and barriers. Do not promise a rest seat or accessible shelter from a nearby point alone.
- **What If?:** compare distribution and access only with comparable asset definitions, verified condition/accessibility and defensible denominators. For transit shelters, use stop-level denominators and separate shelter presence from wheelchair accessibility.

## 9. Next verification work

1. Inspect the TML intervention collection's actual feature schema, type values, dates, status semantics, source attribution and municipal coverage only after a separately approved bounded technical-access task.
2. Check whether TML or municipalities publish a complete stop-level shelter inventory, including shelter type, seat/support rail, accessibility and maintenance owner.
3. Identify exact municipal resource records and GIS layers for benches and shelters, starting with municipal portals where the category was not exposed in the initial discovery pass.
4. Reconcile TML stop identifiers with municipal furniture identifiers only when provenance and licence allow.
5. Verify the 2024 Lisboa shelter programme's delivered units and current seat/support-rail design; do not treat approved units as installed.
6. Verify current state of older park furniture records and the exact asset types in Mafra's *Mobiliário urbano* list.
7. Record local responsibility transfers to freguesias and concessionaires rather than assuming the municipality maintains every asset.
8. Keep accessibility audits separate from mere asset presence. Use current field or authoritative inspection evidence before asserting a stop or rest point is accessible.

## 10. Approval boundary

This audit authorises documentation and public-source research within applicable access terms. It does not authorise feature queries, bulk extraction, downloads, automated harvesting, authentication, provider contact, credentials, imports, caching, transformations, redistribution, publication, integration or production use. Those activities require separate approval and a bounded technical task. No TML features were queried or downloaded, no provider was contacted and no field inspection was performed during this audit.
