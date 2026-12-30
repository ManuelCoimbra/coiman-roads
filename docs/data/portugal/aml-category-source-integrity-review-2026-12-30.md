# AML Category Source Integrity Review

**Review date:** 30 December 2026  
**Scope:** Targeted source-level verification of the AML public-toilet and drinking-water category audits, plus the CMR satellite and historical imagery rights requirements.  
**Method:** Rechecked official municipal portals, open-data catalogue records, municipal meeting minutes and the current Google Maps Platform EEA terms. This is a targeted integrity review, not a full re-audit of every municipal claim or a legal opinion.

## 1. Confirmed corrections

### 1.1 Public-toilet evidence counts

The regional result is now explicitly partitioned into mutually exclusive municipality groups:

- Lisboa: one municipality with two exact public-toilet catalogue records.
- Twelve other municipalities with official sources identifying existing public or visitor-facing facilities: Alcochete, Almada, Amadora, Cascais, Mafra, Moita, Oeiras, Palmela, Seixal, Sesimbra, Setúbal and Sintra.
- Three municipalities with historical official facility evidence and unresolved current operation: Barreiro, Montijo and Vila Franca de Xira.
- Loures: one conditional venue facility with unrestricted public access unconfirmed.
- Odivelas: one strategic policy reference, not an existing facility inventory.

The groups total 18 municipalities. They count evidence classifications, not facilities or service coverage.

### 1.2 Lisboa has two public-toilet dataset records

The municipal open-data portal exposes two separate records:

- [Instalações Sanitárias](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias): declared CC0, GeoJSON resource, catalogue metadata updated 18 November 2026, stated bimonthly metadata cadence. Its CRS metadata says WGS84 (WKID 3857), meaning the WGS84 datum with the Web Mercator projection. This is distinct from EPSG:4326, but not inherently contradictory. Exact source-layer metadata and feature survey dates remain unresolved.
- [Instalações Sanitárias Públicas Automáticas](https://dados.cm-lisboa.pt/dataset/instalacoes-sanitarias-publicas-automaticas): declared CC0, GeoJSON resource. The resource page reports unknown data-update date, metadata last updated 25 August 2016, datastore inactive and datastore contents not confirmed complete. Do not treat it as a current or complete feed.

This does not change the municipality count. Lisboa remains the only municipality in the reviewed AML pass with exact public-toilet dataset records. It changes the record count from one to two and adds an important freshness qualification.

### 1.3 Montijo and Oeiras gap wording

The public-toilet index previously said that no exact facility inventory or public-toilet dataset had been identified for Montijo or Oeiras. That wording could imply there was no facility evidence. It now distinguishes:

- Montijo: a 2024 municipal Assembly record describes public toilets in Parque Municipal, including condition and access concerns. Current operation remains unresolved.
- Oeiras: a 2026 procurement specification identifies fixed public toilet facilities at Praia da Torre, Praia de Santo Amaro and Praia de Paço de Arcos, with seasonal service conditions.

Neither source is a complete reusable geospatial inventory or live availability feed. The Vortal procurement document could not be independently retrieved through the research browser during this review, so its detailed conditions remain subject to manual source reinspection.

### 1.4 Seixal interpretation

The 21 October 2026 Seixal council minutes contain both a concern that public sanitary facilities were insufficient in several types of public space and a municipal clarification that facilities existed at the Amora waterfront, Parque do Serrado, Quinta de Marialva, Paio Pires and other waterfront and bathing areas. Some were described as free and self-cleaning. These statements are compatible: named facilities exist, while sufficiency and distribution remain concerns. The minutes do not establish a complete inventory, live status or universal free access.

### 1.5 Drinking-water source qualifications

- Cascais's [Bebedouro dataset](https://dadosabertos.cascais.pt/pt_PT/dataset/geocascais-bebedouro) currently displays Creative Commons Attribution, WGS84 EPSG:4326 and GeoJSON, GeoPackage, KML, Shapefile, DXF, CSV and JSON resources. The catalogue does not state a licence version or feature freshness. Retain the requirement to verify the exact licence version and attribution wording.
- Amadora's municipal page describes nine new dog parks with drinking fountains for dogs and their companions, in addition to two existing parks. The source does not establish that the two older parks have the same equipment. The fountains' potability and current operational state are not certified by the page.
- Vila Franca de Xira's [Inventário de Estruturas de Água](https://www.cm-vfxira.pt/saber-lazer/patrimonio/inventario-de-estruturas-de-agua) was updated at page level on 7 October 2026 and lists georeferenced structures, including named drinking fountains. This page update is not the survey date of every feature. Historical structures, decorative features and drinking fountains must remain distinct. The inventory does not establish potable status for every point or grant a confirmed reuse licence.
- Setúbal's [municipal announcement](https://noticias.mun-setubal.pt/ambiente/sms-inauguram-rede-de-bebedouros-inclusivos-no-ambito-do-dia-mundial-da-agua/) confirms the first inclusive public drinking fountain at Praça do Bocage was inaugurated on 23 March 2026. Ten units were planned for the first phase; the other nine must not be represented as installed without further evidence.
- Loures's approximately 300 fountains figure dates from March 2019 and includes schools, gardens and parks. It is not a current count of unrestricted public facilities.
- Barreiro's four Mata da Machada fountains are explicitly non-potable in the municipal source and must remain excluded from potable routing and coverage calculations.

## 2. Imagery rights review

The current [Google Maps Platform EEA Terms of Service](https://cloud.google.com/terms/maps-platform/eea) state that they apply where the customer's billing account address is in the EEA, subject to a stated exception for qualifying pre-8 July 2025 integrations that remain unmodified. Section 3.3.2 prohibits scraping, caching except where service-specific terms permit it, and creating content from Google Maps Content. Its examples explicitly include tracing or digitising roads and buildings from the Maps JavaScript API Satellite basemap or Street View imagery.

The CMR imagery specification now distinguishes Google Maps Platform EEA terms from standalone Google Earth products. Product-specific terms and third-party imagery rights must be checked separately. No imagery has been acquired, cached, traced, integrated or published.

## 3. Remaining verification work

1. Inspect the actual GeoJSON geometry CRS and representative feature attributes for Lisboa's general sanitary dataset, only after separate data-access approval.
2. Verify whether the automatic-toilet ArcGIS resource is currently live, complete and aligned with the municipal source layer. Its portal metadata alone is insufficient.
3. Reinspect the Oeiras 2026 procurement specification through its official procurement record and verify whether the facilities were installed and operated as specified. Do not infer current operation from the tender specification.
4. Verify current public access, seasonal dates, maintenance and accessibility at the named toilet facilities before presenting operational claims.
5. For drinking fountains, verify potable supply, feature type, current status and maintenance date individually. Do not infer potability from the words *fonte*, *chafariz* or *bebedouro* alone.
6. Confirm the precise Cascais CC BY licence version and attribution requirement before reuse.
7. Recheck all provider terms immediately before any imagery integration, account creation, paid service, caching or offline package proposal.

## 4. Limits and approval boundary

This review verified selected public source records and the wording of selected municipal claims. It did not independently verify every location, inspect bulk datasets, download or query feature collections, contact providers, test APIs, certify water quality or assess legal compliance for a particular deployment.

No datasets or imagery were acquired, imported, cached, transformed, integrated or published. No provider was contacted, no account or credential was created, and no paid service or deployment was authorised. This review does not grant acquisition, redistribution, production-use or implementation approval.
