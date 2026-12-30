# AML Public Toilets: 18-Municipality Category Audit

**Status:** Initial category-led source audit. **Research date:** 30 December 2026. **Scope:** All 18 Área Metropolitana de Lisboa municipalities. This is a source-discovery and evidence comparison, not a complete facility inventory, current availability feed, accessibility certification or permission to acquire or reuse data.

## 1. Scope and classification

This audit covers public toilets and sanitary facilities intended for use by residents and visitors in public spaces, parks, waterfronts, beaches, visitor facilities and public-facing municipal buildings.

Search terminology included *instalações sanitárias públicas*, *sanitários públicos*, *WC públicos*, *casas de banho*, and relevant park, beach, garden and municipal-service terms.

Classify each result separately:

- **Public facility:** an official source explicitly identifies a toilet as public or describes it as available to visitors.
- **Public-facing venue facility:** a toilet exists in a public park, beach, visitor centre or municipal service building, but opening conditions may depend on the venue.
- **Conditional facility:** the source identifies a toilet in a concession, commercial or ticketed venue, but unrestricted public access is not established.
- **Historical evidence:** an older official record identifies a facility, but present operation or continued existence is unverified.
- **Dataset evidence:** an exact dataset record is identified. This does not certify its feature accuracy, freshness, completeness or production readiness.

Do not count toilets reserved for staff, private premises or customers-only facilities as public toilets. Do not infer access from the presence of a toilet in a building. Record opening hours, seasonal operation, charges, accessible provision, access restrictions, maintenance and current operational status independently.

## 2. Regional result

The updated category pass now finds some form of public-toilet evidence in **all 18 municipalities**, with materially different evidence strengths:

- One municipality has exact public-toilet dataset records: Lisboa. Two separate catalogue records were identified, one for general public sanitary facilities and one for automatic public toilets. The automatic-toilet resource has unresolved freshness and datastore limitations.
- Twelve other municipalities have official sources identifying existing public toilets or visitor-facing sanitary facilities.
- Three have historical official facility evidence whose current operational status is unresolved: Barreiro, Montijo and Vila Franca de Xira.
- One has a conditional venue facility whose unrestricted public access is unverified: Loures.
- One has a strategic policy reference calling for improved access, but no existing facility locations: Odivelas.

The twelve other official facility-source municipalities include Oeiras, where a 2026 municipal procurement specification identifies fixed public toilets at three beaches. Lisboa is counted separately because its evidence is recorded as dataset records. The three historical cases are not confirmation of current availability. The Odivelas strategy is policy evidence, not a facility record.

These figures count municipalities with evidence, not facilities. They do not measure facility coverage, completeness or service quality.

## 3. Municipality-by-municipality findings

Detailed records are split by the original municipal source-discovery groups to keep the regional index concise and allow selective context loading.

- [Priority A findings](aml-public-toilets-priority-a-findings.md): Almada, Cascais, Lisboa, Loures and Seixal.
- [Priority B findings](aml-public-toilets-priority-b-findings.md): Alcochete, Barreiro, Mafra, Montijo, Odivelas, Palmela and Sintra.
- [Priority C findings](aml-public-toilets-priority-c-findings.md): Amadora, Moita, Oeiras, Sesimbra, Setúbal and Vila Franca de Xira.

The labels reflect the original discovery batches only. They are not municipal rankings.

## 4. Cross-municipality assessment

### 4.1 Dataset readiness

Lisboa is the only municipality in this pass with exact public-toilet dataset records. Two separate records are now identified:

- **Instalações Sanitárias:** declared CC0, with a GeoJSON resource. The catalogue reports a metadata update on 18 November 2026 and a bimonthly metadata cadence. Its CRS field reports WGS84 with WKID 3857. WKID 3857 is WGS 84 / Pseudo-Mercator, distinct from EPSG:4326. The linked [GeoJSON resource metadata](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias/resource/a84b3919-f139-46d2-a4c9-83909e8ed21b) reports data last updated unknown, metadata last updated 6 June 2016, datastore inactive and source-file completeness unconfirmed, although the resource itself is marked active. The exact service-layer metadata and feature freshness remain unresolved. [Municipal dataset record](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias).
- **Instalações Sanitárias Públicas Automáticas:** declared CC0, with a GeoJSON resource URL. The resource metadata reports an unknown data-update date, metadata last updated on 25 August 2016, `datastore active: false` and `datastore contains all records: false`. Treat it as a stale or incomplete candidate until the source service and current feature set are independently checked. [Municipal dataset record](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias-publicas-automaticas) and [resource metadata](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias-publicas-automaticas/resource/bdada6e1-2862-4bc6-95da-7e704c9f25b6).

Both records are municipal catalogue evidence, not proof of current facility operation or complete city coverage. The declared CC0 status should be retained with its exact record and resource provenance.

No other municipality's reviewed source established a public-toilet dataset or machine-readable service with verified resource-level reuse rights. Municipal web pages, council minutes, contracts and visitor guides are valuable facility-discovery evidence. They are not reusable geospatial datasets by themselves.

### 4.2 Strongest location evidence

- **Sesimbra:** most detailed visitor-facing information in this pass, including multiple named facilities, seasonal operation and accessibility notes.
- **Seixal:** broadest recent municipal statement identifying public toilet provision across several parts of the municipality, with explicit comments on free use and self-cleaning units.
- **Almada:** several named park and municipal locations across separate records, but some evidence is historical.
- **Moita:** unusually strong maintenance evidence for one named location, including contract term, cleaning frequency and module details.
- **Alcochete:** recent refurbishment of a named public toilet with an automatic door and municipal accessibility claim.
- **Palmela:** current cleaning procurement identifies public sanitary facilities at Castelo, while older public toilets at Parque Venâncio Ribeiro da Costa were repurposed.

These are evidence strengths, not rankings of municipal service quality or completeness.

### 4.3 Accessibility and operating conditions

Do not translate generic descriptions such as “accessible” or “adapted” into a certified accessibility attribute. Preserve the exact source wording and verification date.

Seasonal and venue restrictions matter:
- Sesimbra's Praia do Ouro and Praia da Califórnia facilities are stated to operate only during the bathing season.
- Sesimbra's Largo da Marinha access note is asymmetric and must be retained rather than simplified into a generic accessible-WC claim.
- Cascais publishes park opening hours, not an independent toilet schedule.
- Palmela's cleaning schedule is not the public opening schedule.
- Moita's contract cleaning schedule is not a public opening schedule.
- Indoor municipal-service toilets, such as the Loja do Cidadão in Alverca, have building opening hours and should be categorised separately from street-level public toilets.

### 4.4 Missing regional evidence

The reviewed public-source pass did not identify a reusable geospatial facility inventory or public-toilet dataset with verified resource-level reuse rights for Montijo or Oeiras. Official facility evidence does exist in both municipalities: Montijo has a 2024 municipal Assembly record describing facilities in Parque Municipal, while Oeiras has a 2026 procurement specification for fixed beach facilities. These are discovery evidence, not complete inventories or live operational feeds.

For all municipalities, the following remain incomplete:
- Coordinates and unique facility identifiers.
- A consistent definition of unrestricted public access.
- Current open/closed state and temporary closure history.
- Public opening hours and seasonal schedules.
- Fees and payment methods.
- Accessible route, entrance, internal layout and accessible cubicle details.
- Baby-changing facilities.
- Gender-neutral or individual cubicle provision.
- Maintenance responsibility and last inspection.
- Exact dataset/resource licence, schema, CRS, update cadence and export limits.

## 5. CMR product suitability

- **Wiki:** suitable for carefully sourced place descriptions and facility references once the source and date are recorded. Keep historical and unverified locations visibly qualified.
- **Maps:** suitable after location, public access, duplicate handling, coordinate accuracy and source rights are verified. Distinguish standalone public toilets from venue-dependent toilets.
- **Navigation:** do not treat a toilet as an always-available stop until opening hours, access restrictions, accessibility and temporary closure handling are reliable. Seasonal facilities need validity dates.
- **What If?:** potential for service-coverage and accessibility-gap analysis only after the inventory has a defensible denominator and comparable access attributes. The current evidence is too incomplete for regional coverage claims.

## 6. Next verification tasks

1. **Lisboa:** inspect the source-layer metadata without opening the GeoJSON Transferir link. Resolve current service freshness, schema and actual geometry/export CRS. Do not request features or import data without separate approval.
2. **Sesimbra:** confirm current seasonal dates, operating hours and whether the listed accessible toilets are separate facilities or duplicate references.
3. **Seixal:** obtain exact locations for the named waterfront, Quinta de Marialva and Paio Pires facilities from official public records. Preserve the distinction between the municipality's broad statement and independently verified points.
4. **Almada:** reconcile the named facilities in the municipal reports and procurement records; confirm which remain operational and whether the €0.50 automatic-toilet fee applies to specific locations.
5. **Moita:** inspect the contract's technical annexes for public access hours and exact facility attributes; confirm whether Praia do Rosário remains operational.
6. **Alcochete:** confirm public opening conditions and the detailed accessibility specification of the Samouco automatic unit.
7. **Palmela:** establish the visitor access hours and accessibility of the Castelo toilets; keep the former Parque Venâncio Ribeiro da Costa facility excluded unless a new source proves a replacement.
8. **Montijo:** verify whether the facilities discussed in the 2024 Assembly minutes were repaired, reopened or replaced. Treat OSM points as leads and inspect their underlying objects and source history.
9. **Oeiras:** verify the outcome of the 2026 procurement, confirm seasonal operation for the three specified beach facilities and resolve the Caxias installation history. Inspect the metadata catalogue only if an exact toilet resource is found.
10. **All 18 municipalities:** compare municipal records with national or community-maintained discovery sources only as secondary leads. Do not use those leads as proof of official status, current operation or reuse rights.

## 7. Research and approval boundary

This audit records public-source research only. No facility feature records were downloaded, bulk queried, imported, cached, transformed or published. No provider was contacted and no credentials were used.

The findings do not authorise dataset acquisition, API integration, redistribution, public-facing availability claims, production use or deployment. Any such work requires its own source, licence, technical, privacy, security and owner-approval gates.

The municipal source inventory and [AML category coverage matrix](aml-municipal-category-coverage-matrix.md) remain the canonical regional discovery and comparison references. This audit owns the detailed public-toilet research findings.
