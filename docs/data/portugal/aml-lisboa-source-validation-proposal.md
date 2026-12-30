# Lisboa Source Validation Proposal

**Status:** Approved bounded synthetic-only prototype. Implementation submitted for review.  
**Prepared:** 30 December 2026.  
**Scope:** Four Lisboa municipal point-layer candidates across public toilets, playgrounds and fire stations.  
**Approval:** The project owner approved this exact synthetic-only scope on 30 December 2026. This does not approve real-data access, dataset acquisition or application implementation.

## 1. Purpose

Test whether CMR's existing audit and geospatial data contracts can represent four different municipal point-layer schemas without losing provenance, coordinate-reference information, feature-date semantics or uncertainty.

The prototype must use synthetic fixtures only. It must not connect to municipal services or read real feature records.

## 2. Source candidates and evidence

| Candidate | Metadata-only evidence | Remaining source questions |
|---|---|---|
| General public sanitary facilities | Geocortex mapservice 24, layer 21; point geometry; fields `COD_SIG`, `MORADA`, `FREGUESIA`, `PROPRIETARIO`, `ESTADO_CONSERVACAO`, `SE_ANNO_CAD_DATA`. Catalogue declares CC0. | Source CRS, service edit date, exact relationship to catalogue GeoJSON, meaning of the record-date field and public/private ownership or access semantics. The service name and owner field must not be interpreted as proof that all listed facilities are public. |
| Automatic public sanitary facilities | `Equipamentos_EspacoPublico` FeatureServer, layer 1; point geometry, 102100 (3857), GeoJSON, max 2,000 records; data/schema edit 21 September 2026. Fields `COD_SIG`, `IDTIPO`, `MORADA`, `DESIGNACAO`. Catalogue declares CC0. | Feature survey date, completeness, current access and operational status; reconcile stale catalogue resource metadata with service metadata. |
| Playgrounds | `MapaBase_WGS84` MapServer, layer 13; point geometry, 102100 (3857), GeoJSON, max 1,000 records; fields include `COD_SIG`, `IDTIPO`, `MORADA`, `DESIGNACAO`, `DTM_ADD`, `DTM_UPD`, `GESTAO`, `SERVICO_CML`. A separate Geocortex layer 32 links to the same catalogue record. Catalogue declares CC0. | Exact relationship between service publications and catalogue resource; values and semantics of date fields; feature freshness, completeness, accessibility and operational condition. |
| Fire stations | `POISocorro` FeatureServer, layer 1; point geometry, 102100 (3857), GeoJSON, max 1,000 records; fields include `COD_SIG`, `CODIGO`, `NOME`, `MORADA`, `FREGUESIA`, `TELEFONES`, `CODIGO_POS`, `TIPO`. Data/schema edit 30 October 2026. Catalogue declares CC0. | Feature survey date, completeness and current public-facing status. Service edit date does not establish operational readiness. |

All source pages and layer pages are documented in the [resource metadata verification report](aml-resource-metadata-verification-2026-12-30.md). These metadata observations are not proof that the catalogue resource and service layer contain identical records.

## 3. Prototype boundary

The prototype may:

- Use Python standard library only.
- Create synthetic GeoJSON-like fixtures with invented coordinates, identifiers and attributes.
- Validate point geometry structure, required identifiers, optional fields, date syntax, declared CRS labels and provenance references.
- Preserve source CRS as metadata. It must not transform coordinates.
- Test explicit handling of EPSG:3857 versus EPSG:4326.
- Test separate schemas for general toilets, automatic toilets, playgrounds and fire stations.
- Report missing, unknown or conflicting metadata without guessing values.
- Produce deterministic JSON and text reports.
- Run locally in an isolated workspace with read-only behaviour outside that workspace.

The prototype must not:

- Access any municipal URL, API, ArcGIS endpoint or live service.
- Send feature queries, even limited or filtered ones.
- Download, cache, copy, import, transform or redistribute real datasets.
- Use real personal information or operational emergency data.
- Infer public access, opening hours, accessibility, facility condition, potability, completeness or operational readiness.
- Create production maps, routes, navigation features or user-facing availability claims.
- Add third-party dependencies before a separate dependency review.

## 4. Synthetic fixture design

Create one valid and several invalid fixtures for each source schema.

| Fixture family | Required synthetic fields | Checks |
|---|---|---|
| General toilets | SIG code, address, parish, owner, conservation state, record date | Unknown CRS remains unknown; owner and condition are not operational availability. |
| Automatic toilets | SIG code, type ID, address, designation | EPSG:3857 declaration is preserved; no opening-hours or working-state inference. |
| Playgrounds | SIG code, type ID, address, designation, added/updated dates, management fields | Date fields are retained with source names; no inferred inspection or safety certification. |
| Fire stations | SIG code, code, name, address, parish, telephone, postcode, type | Public location fields stay separate from staffing, vehicle availability and response capability. |

Invalid fixtures must cover missing identifiers, duplicate identifiers, wrong geometry type, malformed coordinates, invalid date values, missing CRS, conflicting CRS declarations and unexpected fields. Duplicate findings remain advisory unless a deterministic identity rule is explicitly defined.

## 5. Acceptance criteria

The prototype is acceptable only if all of the following pass:

1. All four valid synthetic fixtures pass structural validation.
2. Every invalid fixture produces the expected stable finding code.
3. The validator never silently converts EPSG:3857 to EPSG:4326 or claims coordinate accuracy.
4. Unknown metadata remains unknown in the output.
5. Service edit timestamps and feature survey dates remain distinct concepts.
6. Catalogue metadata and service-layer metadata remain separate provenance records.
7. Fire-station location data cannot imply operational readiness.
8. Output is deterministic across repeated runs.
9. No network access or file access outside the isolated prototype workspace occurs.
10. Automated tests cover each accepted and rejected case.

The prototype must report structural validity only. Passing tests do not certify geographic truth, positional accuracy, legal reuse rights, source completeness or operational status.

## 6. Implementation sequence after approval

1. Approval of this exact synthetic-only scope and acceptance criteria is recorded above.
2. Reuse the existing `cmr_audit` data contracts and GeoJSON profile.
3. Keep the validator confined to the versioned schema and synthetic fixture directory.
4. Reuse shared finding and report structures; do not modify the existing generic GeoJSON contract.
5. Run automated tests and produce a limitations report.
6. Review the result against the acceptance criteria before considering any real-data validation.

## 7. Separate approval gates

A later real-data test requires a separate proposal and approval. It must identify the exact dataset, resource URL, permitted access method, sample size, fields, licence and attribution, storage location, retention, cleanup, expected cost and rollback procedure.

A real-data test must also establish that the service-layer record is the same resource as the catalogue dataset, confirm the meaning of feature dates, and document the publisher's completeness and update statements.

Any download, API query, caching, transformation, import, redistribution, provider contact, credentials, paid service, deployment, public pilot or release remains separately gated.

## 8. Approval boundary

Approval applies only to the synthetic-only prototype. The implementation must not acquire or process municipal data. Keep all four real sources at metadata-review stage until source identity, rights, feature freshness and completeness questions are resolved. Any later real-data test requires separate explicit approval.
