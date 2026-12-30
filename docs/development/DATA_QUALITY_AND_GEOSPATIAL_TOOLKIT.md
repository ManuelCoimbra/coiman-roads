# Data Quality and Geospatial Toolkit

**Status:** Phase 5 implementation guide.
**Owner:** `cmr_audit/data_quality.py`.
**Mode:** Read-only structural validation. Python standard library only.

## Initial contract

The first version validates a small feature-collection contract in `config/audit/schemas/geospatial-feature-collection.v1.json`. The examples under `tests/fixtures/geospatial/` are synthetic and do not represent surveyed or authoritative geography.

Each feature has a stable non-empty identifier, GeoJSON geometry, a properties object and geometry metadata. Metadata records purpose, CRS, positional accuracy, source reference, capture method, observation timestamp and verification status. Validity dates are optional.

## Run

```bash
python -m cmr_audit data validate --schema config/audit/schemas/geospatial-feature-collection.v1.json --input tests/fixtures/geospatial/valid-feature-collection.json
python -m cmr_audit data validate --schema config/audit/schemas/geospatial-feature-collection.v1.json --input tests/fixtures/geospatial/invalid-unclosed-polygon.json --format json
```

## Checks

- Feature identifiers are present and unique.
- Geometry type and nested coordinate structure are valid.
- Positions contain two or three finite numeric ordinates.
- Coordinate dimensions remain consistent within a geometry.
- Lines have at least two positions. Polygon rings have at least four positions and are closed.
- OGC:CRS84 uses longitude/latitude order and its coordinate ranges are checked.
- Other CRS identifiers are preserved. Range checks are skipped because this version does not transform coordinates or infer axis order.
- Geometry metadata, source references, capture method, verification state and temporal fields are checked.
- Exact duplicate geometries are reported as review warnings.

## Limits

This is structural validation, not a GIS engine. It does not transform coordinates, calculate positional accuracy, validate polygon self-intersections, test topology or network connectivity, infer legal access, establish geographic truth or certify reuse rights. No positional-quality thresholds are defined. Unknown metadata remains unknown.

The tool does not download, import, transform, cache or publish external datasets. It does not modify input files. Third-party geospatial libraries remain outside this phase until separately evaluated and approved.

## Lisboa source-schema prototype

The approved synthetic-only prototype extends the shared data CLI with a separate source-schema validator. It reuses `AuditResult`, `Finding` and deterministic JSON reporting without changing the existing generic GeoJSON collection contract.

Run a fixture from the repository root:

```bash
python -m cmr_audit data validate-source --schema config/audit/schemas/lisboa-source-schemas.v1.json --input tests/fixtures/lisboa_sources/lisboa-fire-stations.valid.json --format json
```

The versioned schema defines four source families: general sanitary facilities, automatic sanitary facilities, playgrounds and fire stations. Four valid fixtures and eight focused invalid/advisory fixtures cover required fields, duplicate identifiers, point geometry, finite coordinates, date syntax, missing/conflicting CRS and unexpected properties.

The validator requires separate catalogue-dataset, catalogue-resource and service-layer provenance records. It preserves service edit dates separately from feature survey dates. Unknown values remain unknown. EPSG:3857 coordinates are retained without geographic range checks or coordinate transformation. Duplicate feature identifiers are warnings because identity semantics have not been established. Unexpected properties are retained and reported as warnings.

The command is deliberately confined to the versioned Lisboa schema and files resolving inside `tests/fixtures/lisboa_sources/`. It does not write files, open network connections, access live services or accept external input paths. The fixtures contain invented identifiers, attributes, dates and coordinates only.

This prototype validates structure and metadata representation. It does not establish source identity, reuse rights, feature freshness, completeness, public access, accessibility, facility condition, safety or operational status. Any real-data validation requires a separate proposal and approval.
