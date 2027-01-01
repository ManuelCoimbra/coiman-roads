# Portugal Territorial Data Inventory: Source register, coverage and governance

# Portugal Territorial Data Inventory

**Status: Initial source inventory and research plan. This is not a complete national dataset catalogue, a verified facility register or approval to ingest data.**


## 1. Purpose

This document is the canonical, detailed research register for candidate Portuguese datasets and source assessments. It extends beyond roads and aviation to settlements, buildings, essential services, land use, environment, hazards, utilities, economy, culture and public planning. `docs/RESEARCH_AND_DATA_SOURCES.md` is the concise navigation index and must not maintain a competing detailed assessment. When a summary differs from a detailed record here, this inventory is authoritative until the source is rechecked.

The initial scope is mainland Portugal, all nine Azores islands, Madeira and Porto Santo. Every source must be assessed separately for geographic coverage, spatial resolution, temporal coverage, licence, access method, update cadence, completeness and suitability.


## 2. Source discovery and reuse rules

Use the following catalogues as discovery infrastructure:
- **DGT Open Data Centre:** https://cdd.dgterritorio.gov.pt/
- **DGT OGC API:** https://ogcapi.dgterritorio.gov.pt/
- **SNIG and the National Geographic Data Register:** https://snig.dgterritorio.gov.pt/
- **dados.gov.pt:** https://dados.gov.pt/
- **iGEO:** https://igeo.pt/
- **INE:** https://www.ine.pt/

DGT states that geographic information downloaded from its Open Data Centre is made available under CC BY 4.0, with attribution to DGT. Check the individual dataset record and terms before use. The DGT OGC API currently exposes selected collections, not necessarily every dataset in the catalogue.

SNIG is a metadata catalogue, not a blanket open licence. It can contain open, restricted, licensed, public-sector and privately produced records. A WMS/WFS/OGC viewing endpoint does not by itself grant download, republication, caching or derivative-work rights.

dados.gov.pt distinguishes open data from information that is merely publicly accessible. Public data is not automatically reusable. Record the licence and any conditions for each exact resource, not just the portal or publisher.


## 3. Initial candidate source register



**Full section:** [portugal-initial-candidate-source-register.md](portugal-initial-candidate-source-register.md)

## 4. Important dataset distinctions

### DGT COS and COSc

COS is the structural land-use reference product. DGT describes COS as vector data, with a 0.5 ha minimum mapping unit and a 3 to 5 year update cycle. COSc is an annual 10 m raster land-cover product. It represents the observed cover in a given year and must not be interpreted as the legal or planned land use of a parcel.

COS2025 was announced in October 2026. Verify the downloadable resource, licence, class schema, geographic extent and any changes to previous versions before importing it.

### INE statistics versus facility locations

INE tables can provide valuable counts, population, housing and service indicators by statistical geography. A count of hospitals or schools in a municipality does not identify their exact entrances, coordinates, opening status or services. CMR must not turn an aggregated count into a fabricated point map.

### Local datasets versus national coverage

A municipal dataset can be excellent evidence for that municipality. It does not establish national coverage. Preserve its exact spatial extent and publisher. Combine local sources only after entity matching, duplicate resolution, licence checks and freshness review.

### Protected areas and hazards

Legal protection boundaries, historical hazard zones, modelled susceptibility, forecasts, active warnings and observed incidents are different data types. Keep their legal and temporal meaning separate. A static flood-risk polygon must never be shown as proof of a current flood.


## 5. Geographic completeness matrix

Audit each domain independently across:
- Mainland Portugal, by municipality and parish.
- Azores, by island and municipality.
- Madeira, including Porto Santo.
- Urban, peri-urban, rural, remote, coastal, mountain and border areas.

For each domain and geography, record:
- Dataset and publisher.
- Source identifier and exact resource URL.
- Licence and attribution.
- Geographic and temporal coverage.
- Spatial resolution and coordinate reference system.
- Publication date, effective date and retrieval date.
- Update frequency and last successful refresh.
- Completeness and known omissions.
- Access method, format and technical constraints.
- Confidence, verification method and responsible reviewer.
- Whether public display, caching, redistribution and derivative use are allowed.

Use the [readiness states in the AML inventory](aml-municipal-source-inventory.md#readiness-states) for every source: discovery, metadata checked, rights checked, technical test eligible, owner-approved acquisition, validated, and rejected or stale. These describe the evidence and dataset, not provider correspondence. Record an unclear licence, incomplete coverage or an open question to an institution as a note beside the state. Do not treat a source as accepted for use until the exact intended CMR uses are covered by a valid licence or written permission and the required owner review is complete. Section 15 uses a separate workflow vocabulary for contact preparation and permission outcomes. Permission granted by a provider does not by itself approve ingestion or production integration. Never convert an empty cell into a claim that no facility or feature exists.


## 6. Entity validation and integration

Before importing a source:
1. Read the metadata and the licence for the exact resource.
2. Check the data dictionary, geometry type, coordinate system and temporal meaning.
3. Compare geographic extent against the CMR coverage boundary.
4. Identify whether the source describes a place, organisation, service, legal zone, statistical unit, observation or event.
5. Match records against existing CMR entities using stable identifiers and reviewed matching rules.
6. Keep conflicting records and their provenance. Do not overwrite an authoritative value with an unverified match.
7. Validate public entrance and access separately from the facility's approximate centroid.
8. Record the source version, import date, transformation and review history.
9. Set a refresh schedule appropriate to the source, not a generic schedule for all datasets.
10. Reject or quarantine records whose licence, provenance, accuracy or meaning cannot be established.


## 7. Priority order

1. **Foundation:** CAOP, settlement names, address/building source discovery, statistical boundaries and source metadata.
2. **Essential services:** healthcare, education, social support, civic services, emergency-service public locations and accessibility.
3. **Land and environment:** COS2025, COSc, built-up areas, terrain, water, protected areas and flood-risk layers.
4. **Utilities:** public service territories, charging infrastructure, published coverage and confirmed service notices.
5. **Economy and destinations:** employment, agriculture, industry, commerce, tourism, culture and recreation.
6. **Planning and change:** public plans, consultations, works, proposed projects and verified completion.
7. **Regional completion:** close gaps across islands, rural areas, border areas and smaller municipalities.

Priorities do not imply that every dataset is already reusable or available for every region.


## 8. Institutional contact triggers

This section defines when contact may be justified. Section 15 is the canonical operational workflow, contact register, candidate list and correspondence status vocabulary. Do not maintain a second contact-status system here.

Do not contact organisations simply because they publish data through a portal. First exhaust available open datasets and document the precise gap.

Potential future contacts include:
- DGT for address/building resources, COS products, administrative geography, OGC access or reuse clarification.
- INE and DGEEC for statistical definitions, geographic breakdowns and data interpretation.
- SNS, ULS and health authorities for current facility identity, public entrances, service availability and accessibility.
- Education authorities and municipalities for school locations, campuses, opening information and public access.
- GEP/MTSSS and municipalities for social-service facility registers.
- APA, ARH and SNIRH for environmental and water monitoring feeds or finer-resolution data.
- ICNF and ANEPC for authorised public hazard, forest and civil-protection information.
- IPMA for forecast, warning and observation feeds and their reuse conditions.
- ERSAR, water operators, ERSE, DGEG, REN, E-REDES and energy operators for public service territories and confirmed outage notices.
- ANACOM and telecommunications operators for public coverage data and methodology.
- Turismo de Portugal, heritage bodies, port authorities, airports, universities and large campuses for facility-level information, indoor maps and service feeds.
- NAV Portugal and other aviation rights holders where protected aeronautical material or derived data requires written permission.

When a specific gap requires contact, prepare the organisation, department, dataset or permission requested, intended use, affected CMR products, redistribution needs, update expectations and exact questions. The project owner will send the request. Do not contact third parties or represent CMR without explicit instruction.


## 9. Sources and verification references

### Selected dataset records reviewed during this inventory

**Full section:** [portugal-source-verification-references.md](portugal-source-verification-references.md)

## Document ownership and record precedence

Sections 10–15 contain detailed findings from subsequent research passes. They supersede the corresponding high-level candidate rows in section 3 where they provide more specific evidence, dates, licence findings or limitations. Section 3 remains a discovery overview, not a second live status register.

For cross-document consistency:
- This inventory owns detailed Portuguese dataset findings, source-readiness assessments, unresolved licence questions and next verification tasks.
- `docs/RESEARCH_AND_DATA_SOURCES.md` provides concise source categories and links to the relevant inventory sections. It must not duplicate detailed claims, counts, dates or readiness decisions.
- `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md` owns the cross-sector domain model and CMR requirements, not dataset-by-dataset research status.
- `docs/PORTUGAL_COVERAGE_PLAN.md` owns geographic coverage goals and completeness criteria, not source licensing decisions.

Readiness states in section 5 and correspondence states in section 15 are separate vocabularies. A source may be technically accessible while its licence remains unclear. A message may be approved to send while the dataset remains unapproved for ingestion.

