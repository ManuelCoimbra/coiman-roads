# AML Municipal Category Coverage Matrix

**Status:** Initial evidence-based comparison. Updated 30 December 2026. This is a research index, not a complete facility inventory, dataset-quality certification or permission to acquire or reuse data.

## 1. Purpose

Compare the same public-amenity and municipal-service categories across all 18 AML municipalities. Use this matrix to identify geographic research gaps and select the next resource-level audits.

The matrix deliberately separates evidence strength from data quality. A municipality with a mature open-data portal must not receive more regional representation merely because its records are easier to discover. Strong evidence in one municipality does not establish equivalent coverage elsewhere.

## 2. Evidence codes

| Code | Meaning | What it does not prove |
|---|---|---|
| **R** | Exact dataset record identified in the research. | A usable resource endpoint, current features, complete coverage or production readiness. |
| **S** | A public GIS service or relevant map layer was identified or inspected. | Open licence, bulk access, freshness or permission to reuse. |
| **P** | An official portal, catalogue or municipal source describes the category, but no exact reusable dataset/layer was established. | That the underlying information is machine-readable or publicly reusable. |
| **H** | Historical report, planning document, older inventory or secondary evidence. | Current availability, current operational state or current completeness. |
| **—** | No category-specific evidence recorded in the reviewed municipal audits. | That the facility or dataset does not exist. It means research remains outstanding. |

A cell can contain more than one code where evidence types differ. An asterisk marks a material qualification explained below the table.

## 3. Initial 18-municipality comparison

| Municipality | Toilets | Water points | Waste / recycling | Public Wi-Fi | Benches / shelters | Play / recreation | Public services | Trees / green | Pedestrian | Parking / mobility | Emergency / safety |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Alcochete | P | — | P | — | P | P | P | P | P | H | — |
| Almada | P | — | R | H | P | P | P | S | P | R/H | — |
| Amadora | P | — | P | P | P | P | P | P | P | H | — |
| Barreiro | H | — | P | P | P | P | P | P | P | H | — |
| Cascais | P | R | P | P | P | R* | R | P | P | R/H | R/P |
| Lisboa | R | R* | R | P | P | R | P | R | P | R/H | R/P/H |
| Loures | P* | P | P | H | P | S | S | S | P | H | S |
| Mafra | P | — | P | H | P | P | P | H | P | H | — |
| Moita | P | — | P/H | H | P | P | P | H | P | H | — |
| Montijo | H | — | P | — | P | P | P | S | P | S/H | — |
| Odivelas | P | P | P | H | P | P | S | S | P | S/H | — |
| Oeiras | P | — | R | — | H | R | R | R | P | R/H | P/H |
| Palmela | P | H | P | H | P | S | P | P | P | S/H | — |
| Seixal | P | P* | S | P | P | S | S | P/H | P | H | — |
| Sesimbra | P | — | P | H | P | P | P | — | P | H | H |
| Setúbal | P | P | P | H | P | P | P | H | P | H | — |
| Sintra | P | H | P | — | P | P | P | S | P | S/H | — |
| Vila Franca de Xira | H | P | P/H | P | P | H | P | S | P | H | — |

### Qualifications

- **Trees and green infrastructure:** see the [AML Trees and Green Infrastructure Category Audit](aml-trees-green-infrastructure-category-audit.md). Lisboa and Oeiras have exact dataset records; municipal GIS/service leads exist in Almada, Loures, Montijo, Odivelas, Sintra and Vila Franca de Xira. Other municipalities have official programme, park, planning or historical evidence. Sesimbra remains unassessed. Dataset rights, feature freshness and public access vary by source.

- **Public toilets:** see the [AML Public Toilets Category Audit](aml-public-toilets-category-audit.md) for municipality-by-municipality source evidence, dates and limitations.
- **Parking and mobility infrastructure:** see the [AML Parking and Mobility Infrastructure Category Audit](aml-parking-and-mobility-infrastructure-category-audit.md). TML's 2026 tender plans 57 secure bicycle lockers across all 18 municipalities; these are planned quantities, not confirmed operational assets. Exact municipal datasets are identified for Cascais, Lisboa and Oeiras, with further GIS discovery leads in Almada, Montijo, Odivelas and Palmela.
- **Pedestrian accessibility:** see the [AML Pedestrian Accessibility Category Audit](aml-pedestrian-accessibility-category-audit.md). TML's February 2025 metropolitan study provides comparable evidence for all 18 municipalities around selected public-transport stops and interchanges. It is not a current, complete municipal footway or accessible-route inventory. Lisboa also has a city-wide potential-network diagnosis and detailed work in six pilot areas.
- **Benches and shelters:** see the [AML Benches and Shelters Category Audit](aml-benches-shelters-category-audit.md). Official evidence exists in all 18 municipalities, but it is mostly project, park, maintenance or procurement evidence rather than a complete reusable geospatial inventory. The TML *Intervenções amL* OGC API layer records stop-infrastructure interventions, not the complete current bench/shelter asset state.
- **Loures, toilets (P*):** the identified facilities are inside a cafeteria/concession building in Parque Urbano do Infantado. Unrestricted public access is not established.
- **Odivelas, toilets (P):** the 2025–2030 municipal health strategy identifies a need to increase access to sanitary facilities. It does not confirm existing locations or provide an inventory.
- **Barreiro, toilets (H):** public facilities at Coina are identified in an older municipal source. Current operation is unverified.
- **Vila Franca de Xira, toilets (H):** the municipal garden listing is dated 2017. Current operation is unverified.
- **Montijo, toilets (H):** 2024 municipal Assembly minutes describe toilets in Parque Municipal, including a unit beside the sports court and a portable unit at Praça da República. The minutes also report poor condition, vandalism and possible key-controlled access. Current operation is unverified.
- **Oeiras, toilets (P):** a 2026 municipal procurement specification covers fixed facilities at Praia da Torre, Praia de Santo Amaro and Praia de Paço de Arcos, with accessible cubicles and seasonal cleaning/opening requirements. It is not a live availability feed or a public dataset.
- **Water points:** see the [AML Drinking-Water Points Category Audit](aml-drinking-water-points-category-audit.md) for municipality-by-municipality evidence, source dates and limitations.
- **Waste and recycling:** see the [AML Waste and Recycling Category Audit](aml-waste-and-recycling-category-audit.md). Lisboa, Almada and Oeiras have exact dataset records; Seixal has a public GIS service with dedicated waste layers. Other municipalities have official service, operator, facility or dated planning evidence, but no exact reusable municipal point dataset was verified in this pass.
- **Public Wi-Fi:** see the [AML Public Wi-Fi Category Audit](aml-public-wifi-category-audit.md). Official evidence was identified in 14 municipalities: six with municipal/operator sources describing a public service and eight with historical or dated evidence. No openly reusable hotspot dataset was identified.
- **Public services:** see the [AML Public Services Category Audit](aml-public-services-category-audit.md). The AML public-library network covers all 18 municipalities and provides an integrated catalogue. Official citizen-service counters are listed in 17 municipalities; Alcochete has municipal library and service contacts, but a dedicated citizen-service point was not confirmed on its canonical website. Exact health-facility datasets were identified for Cascais and Oeiras; municipal GIS service leads exist in Loures, Odivelas and Seixal. These are discovery findings, not a complete service inventory.
- **Cross-category source readiness:** see the [AML Cross-Category Source Readiness and Validation Backlog](aml-cross-category-source-readiness-backlog.md). It prioritises exact resource metadata checks across all 11 categories without treating declared licences, public GIS access or catalogue update dates as proof of technical or operational readiness.
- **Lisboa, water points (R*):** the municipal water-feature dataset and public evidence of georeferenced drinking fountains overlap, but the exact potable-feature classification, operational status and feature freshness remain unresolved.
- **Barreiro, water points (P*):** four Mata Nacional da Machada fountains are explicitly classified by the municipality as uncontrolled and non-potable. Exclude them from drinking-water mapping.
- **Seixal, water points (P*):** the identified fountain is in Parque Canino de Amora. It is an animal-park facility; general public drinking use is not established.
- **Almada, water points (P):** existing fountains are mentioned in parks and gardens, but specific locations and potable status are not established. The 2026 warning about uncontrolled wells, mines and traditional fontanários must remain explicit.
- **Palmela and Sintra, water points (H):** the sources concern historic fountains and water structures. Current potability and operation are unverified.
- **Vila Franca de Xira, water points (P):** the official georeferenced water-structures inventory includes drinking fountains and historic/non-potable features. Each record requires classification and water-quality verification.
- **Setúbal, water points (P):** the first inclusive public drinking fountain was inaugurated at Praça do Bocage in March 2026; ten were planned for the first phase, not all confirmed installed.
- **Loures, water points (P):** a 2019 municipal announcement reported about 300 fountains across schools, gardens and parks. The figure is historical and not a current verified count.
- **Amadora, water points (P):** the municipality lists dual-use fountains at named parks and streets. Some later installations are planned or dog-park specific.
- **Odivelas, water points (P):** municipal technical guidance covers drinking-fountain maintenance and water quality, but does not identify public locations or counts.
- **Cascais, play/recreation (R*):** the record covers sports facilities. It does not establish a complete playground inventory.
- **Oeiras, benches/shelters (R*):** the record concerns taxi ranks and shelter/bay attributes, not a general inventory of public benches or waiting shelters.
- **Emergency and safety:** see the [AML Emergency and Safety Facilities Category Audit](aml-emergency-and-safety-category-audit.md). The exact Cascais DAE record is CC BY 4.0 and declares EPSG:4326, but its temporal coverage and update frequency are missing. Lisboa's CC0 fire-station dataset exposes GeoJSON, but its declared CRS is contradictory and feature freshness is unknown. The Lisboa emergency-terminal project remains a proposal marked in execution, not proof of installed DAE points.
- **Oeiras, emergency/safety (P/H):** the previously recorded R* was based on a publisher-index lead. The exact record and a reusable resource were not independently verified, so it is retained as portal/history evidence rather than a confirmed dataset record.
- **Vila Franca de Xira, public Wi-Fi (P):** municipal information links to access points on Google Maps and requires user registration. This is not an open hotspot dataset.
- **Vila Franca de Xira, trees/green (S):** the official public tree-inventory viewer exposes tree information. Explicit reuse rights and a verified machine-readable export remain unresolved.
- **Vila Franca de Xira, play/recreation (H):** municipal reporting documents playgrounds, sports spaces and outdoor gyms. Public dataset access and reuse rights remain unverified.
- **Oeiras, roadworks:** not represented as a separate amenity category. It remains a distinct Navigation research candidate and must not be conflated with static parking or mobility amenities.

## 4. Evidence ownership

Detailed evidence and source qualifications remain in the municipal audit files. This matrix is a navigation and comparison layer; it must not duplicate complete resource records.

- [Priority A audit](aml-priority-a-dataset-audit.md): Lisboa, Cascais, Almada, Loures and Seixal.
- [Priority B audit](aml-priority-b-dataset-audit.md): Odivelas, Palmela, Mafra, Sintra, Barreiro, Montijo and Alcochete.
- [Priority C audit](aml-priority-c-dataset-audit.md): Oeiras, Amadora, Vila Franca de Xira, Sesimbra, Setúbal and Moita.
- [Municipal source inventory and assessment method](aml-municipal-source-inventory.md): official discovery portals, category definitions, reusable-resource assessment template and readiness rules.

## 5. Balanced research method

### 5.1 Equal category coverage

Use the same category definitions and evidence codes for every municipality. Do not mark a category as absent because a portal search returned no result. Record the search scope, date, terms, official sources checked and unresolved access limitations.

### 5.2 Rotate municipal focus

After this baseline, do not continue a long sequence of Oeiras-only investigations. Select the next municipality using the following order:

1. Address categories with no evidence across most or all municipalities.
2. Prioritise municipalities with weak discovery coverage or stale/uncertain sources.
3. Compare equivalent categories across multiple municipalities before deep-diving one municipality.
4. Return to a municipality with strong portal infrastructure only when it answers a cross-municipality question or resolves a specific technical blocker.
5. Keep research effort distributed across all 18 municipalities. A deeper audit in one municipality must not replace baseline checks elsewhere.

### 5.3 Cross-municipality source comparison

For each category, compare:
- Exact resource title and responsible data owner.
- Spatial coverage and parish-level gaps.
- Resource endpoint, format, schema, geometry and CRS.
- Exact licence/version and attribution requirements.
- Actual feature date, metadata date and observed update cadence.
- Operational status, validity periods and seasonal restrictions.
- Completeness denominator and independent verification source.
- Suitability for Wiki, Maps, Navigation and What If? separately.

Where a national or AML-wide source exists, compare its coverage and definitions with municipal records. Preserve source provenance and resolve duplicates or conflicts before considering any consolidation.

### 5.4 Research status transitions

Update a cell only when new evidence supports a change:
- **— to P:** official category or portal discovery evidence found.
- **P to S:** a relevant public service/layer is identified and inspected.
- **P/S to R:** an exact dataset record is identified. Keep resource access, rights and freshness limitations explicit.
- **R/S to validated:** only after the separate technical, legal, quality and approval gates are satisfied. This matrix alone cannot confer that state.

Do not downgrade or upgrade a cell based only on a catalogue mirror, search snippet or metadata update date. Keep conflicting snapshots separately dated.

## 6. Next research sequence

The initial source-discovery passes for Priority A, B and C are complete. Category-led comparisons are now complete for public toilets, drinking-water points, waste and recycling, public Wi-Fi, benches and shelters, pedestrian accessibility, parking and mobility infrastructure, emergency and safety facilities, and trees and green infrastructure.

1. Use the existing category audits as the evidence baseline. Do not repeat their discovery passes.
2. **Completed: trees and green infrastructure.** See the dedicated audit for all 18 municipalities. Recheck the matrix after any resource-level follow-up.
3. **Next category: play and recreation.** Compare all 18 municipalities using the same evidence thresholds. Keep parks and general green-space evidence distinct from playgrounds, outdoor gyms, sports courts and recreation equipment.
4. Keep public services as a later category candidate. Reassess the matrix after each category.
5. Compare every category across all 18 municipalities before selecting any municipality for deeper technical inspection. Rotate municipal emphasis and retain equivalent search effort.
6. Reconcile municipal findings with national and AML-wide sources. The AML Região Inteligente partnership covers 14 municipalities; record the four municipalities outside that partnership separately and do not assume its platform provides complete public datasets.
7. Publish dated coverage summaries only when the denominator, evidence threshold, source dates and known gaps are explicit.

A source-rich portal may justify a technical follow-up, but it does not replace the equivalent category check in other municipalities.

## 7. Source and approval boundaries

The national open-data catalogue distinguishes genuinely reusable open data from information that is merely publicly visible. A public viewer or endpoint is not sufficient evidence of an open licence. Check the exact resource licence and access conditions.

This matrix authorises documentation and public-source research within applicable access terms. It does not authorise dataset downloads, bulk extraction, automated harvesting, imports, caching, transformations, provider contact, credentials, API integration, redistribution, publication or production use. Those activities retain separate approval and technical gates.

Relevant methodology references:
- [dados.gov.pt: About open data](https://dados.gov.pt/en/recursos/como-usar-o-portal/sobre-dados-abertos).
- [AML: Região Inteligente](https://www.aml.pt/en/iniciativas/area-metropolitana-de-lisboa-regiao-inteligente/).
- [AML: open data on the national portal](https://www.aml.pt/en/?p=9722).
