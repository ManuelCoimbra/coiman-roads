"""Read-only structural checks for synthetic CMR geospatial records."""
import hashlib
import json
import math
from datetime import date, datetime
from pathlib import Path
from .models import AuditResult, Finding

ROOT = Path(__file__).resolve().parent.parent


class DataQualityError(ValueError):
    pass


def _finding(code, severity, message, location):
    digest = hashlib.sha256(location.encode("utf-8")).hexdigest()[:16]
    return Finding(code, severity, message, location, f"{code}-{digest}")


def _json(path, label):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise DataQualityError(f"{label} not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise DataQualityError(f"Invalid {label} JSON at {exc.lineno}:{exc.colno}: {exc.msg}") from exc


def load_schema(path):
    schema = _json(path, "schema")
    if not isinstance(schema, dict) or schema.get("schema_version") != 1:
        raise DataQualityError("Schema must be an object with schema_version 1.")
    return schema


def _timestamp(value):
    if not isinstance(value, str):
        return None
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return result if result.tzinfo is not None else None
    except ValueError:
        return None


def _position(value, location, crs, dimensions, findings):
    if not isinstance(value, list) or len(value) not in (2, 3):
        findings.append(_finding("data.geometry.position.invalid", "error",
            "A position must contain two or three ordinates.", location))
        return
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in value):
        findings.append(_finding("data.geometry.coordinate.invalid", "error",
            "Coordinates must be finite numbers.", location))
        return
    dimensions.add(len(value))
    if crs == "OGC:CRS84" and not (-180 <= value[0] <= 180 and -90 <= value[1] <= 90):
        findings.append(_finding("data.geometry.coordinate.range", "error",
            "OGC:CRS84 coordinates require longitude [-180, 180] and latitude [-90, 90].", location))


def _line(value, location, crs, dimensions, findings):
    if not isinstance(value, list) or len(value) < 2:
        findings.append(_finding("data.geometry.line.invalid", "error",
            "A line requires at least two positions.", location))
        return
    for i, pos in enumerate(value):
        _position(pos, f"{location}[{i}]", crs, dimensions, findings)


def _ring(value, location, crs, dimensions, findings):
    if not isinstance(value, list) or len(value) < 4:
        findings.append(_finding("data.geometry.ring.invalid", "error",
            "A ring requires at least four positions.", location))
        return
    for i, pos in enumerate(value):
        _position(pos, f"{location}[{i}]", crs, dimensions, findings)
    if value[0] != value[-1]:
        findings.append(_finding("data.geometry.ring.unclosed", "error",
            "A ring must repeat its first position as its last position.", location))


def _polygon(value, location, crs, dimensions, findings):
    if not isinstance(value, list) or not value:
        findings.append(_finding("data.geometry.polygon.empty", "error",
            "A polygon requires an exterior ring.", location))
        return
    for i, ring in enumerate(value):
        _ring(ring, f"{location}.ring[{i}]", crs, dimensions, findings)


def _geometry(value, crs, schema, findings, location):
    if not isinstance(value, dict):
        findings.append(_finding("data.geometry.missing", "error", "Geometry must be a non-null object.", location))
        return None
    kind, coords = value.get("type"), value.get("coordinates")
    if kind not in schema.get("geometry_types", []):
        findings.append(_finding("data.geometry.type.invalid", "error", f"Unsupported geometry type: {kind}.", location))
        return None
    dims = set()
    if kind == "Point":
        _position(coords, location + ".coordinates", crs, dims, findings)
    elif kind == "MultiPoint":
        if not isinstance(coords, list) or not coords:
            findings.append(_finding("data.geometry.empty", "error", "MultiPoint cannot be empty.", location))
        else:
            for i, pos in enumerate(coords):
                _position(pos, f"{location}.coordinates[{i}]", crs, dims, findings)
    elif kind == "LineString":
        _line(coords, location + ".coordinates", crs, dims, findings)
    elif kind == "MultiLineString":
        if not isinstance(coords, list) or not coords:
            findings.append(_finding("data.geometry.empty", "error", "MultiLineString cannot be empty.", location))
        else:
            for i, line in enumerate(coords):
                _line(line, f"{location}.line[{i}]", crs, dims, findings)
    elif kind == "Polygon":
        _polygon(coords, location + ".coordinates", crs, dims, findings)
    elif kind == "MultiPolygon":
        if not isinstance(coords, list) or not coords:
            findings.append(_finding("data.geometry.empty", "error", "MultiPolygon cannot be empty.", location))
        else:
            for i, poly in enumerate(coords):
                _polygon(poly, f"{location}.polygon[{i}]", crs, dims, findings)
    if len(dims) > 1:
        findings.append(_finding("data.geometry.dimension.mixed", "error",
            "All positions in one geometry must use the same coordinate dimension.", location))
    if crs != "OGC:CRS84":
        findings.append(_finding("data.geometry.range.skipped", "info",
            f"Coordinate range checks are not defined for CRS {crs}; no axis order was inferred.", location))
    return {"type": kind, "coordinates": coords}


def validate_collection(data, schema):
    if not isinstance(data, dict):
        raise DataQualityError("Input collection root must be an object.")
    findings = []
    if data.get("schema_version") != 1:
        findings.append(_finding("data.schema.version", "error", "schema_version must be 1.", "schema_version"))
    dataset_id = data.get("dataset_id")
    if not isinstance(dataset_id, str) or not dataset_id.strip():
        findings.append(_finding("data.dataset.id", "error", "dataset_id must be a non-empty identifier.", "dataset_id"))
    features = data.get("features")
    if not isinstance(features, list):
        findings.append(_finding("data.features.invalid", "error", "features must be an array.", "features"))
        features = []
    seen_ids, seen_geometries = set(), {}
    counts = {"features": 0, "geometry_types": {}, "duplicate_ids": 0, "duplicate_geometries": 0}
    statuses = set(schema.get("verification_statuses", []))
    required = schema.get("required_geometry_metadata", [])
    for i, feature in enumerate(features):
        loc = f"features[{i}]"
        if not isinstance(feature, dict):
            findings.append(_finding("data.feature.invalid", "error", "Feature must be an object.", loc))
            continue
        counts["features"] += 1
        fid = feature.get("id")
        if not isinstance(fid, str) or not fid.strip():
            findings.append(_finding("data.feature.id.invalid", "error", "Feature id must be non-empty.", loc))
            fid = f"invalid-{i}"
        elif fid in seen_ids:
            counts["duplicate_ids"] += 1
            findings.append(_finding("data.feature.id.duplicate", "error", f"Duplicate feature id: {fid}.", loc))
        seen_ids.add(fid)
        meta = feature.get("geometry_metadata")
        if not isinstance(meta, dict):
            findings.append(_finding("data.geometry.metadata.missing", "error", "geometry_metadata must be an object.", loc))
            meta = {}
        for key in required:
            if key not in meta:
                findings.append(_finding("data.geometry.metadata.field_missing", "error", f"Missing geometry metadata: {key}.", loc + "." + key))
        for key in ("purpose", "crs", "source_ref", "capture_method"):
            if key in required and (not isinstance(meta.get(key), str) or not meta[key].strip()):
                findings.append(_finding("data.geometry.metadata.field_invalid", "error", f"{key} must be a non-empty string.", loc + "." + key))
        accuracy = meta.get("positional_accuracy_m")
        if accuracy is None:
            findings.append(_finding("data.geometry.accuracy.unknown", "warning", "Positional accuracy is unknown.", loc))
        elif isinstance(accuracy, bool) or not isinstance(accuracy, (int, float)) or not math.isfinite(accuracy) or accuracy <= 0:
            findings.append(_finding("data.geometry.accuracy.invalid", "error", "Accuracy must be positive finite metres or null.", loc))
        observed = meta.get("observed_at")
        if observed is None:
            findings.append(_finding("data.geometry.observation.unknown", "warning", "Observation timestamp is unknown.", loc))
        elif _timestamp(observed) is None:
            findings.append(_finding("data.geometry.observation.invalid", "error", "observed_at needs an ISO 8601 timestamp with UTC offset.", loc))
        status = meta.get("verification_status")
        if not isinstance(status, str) or status not in statuses:
            findings.append(_finding("data.geometry.verification.invalid", "error", "Unknown verification_status.", loc))
        valid_from, valid_to = meta.get("valid_from"), meta.get("valid_to")
        parsed = []
        for key, raw in (("valid_from", valid_from), ("valid_to", valid_to)):
            if raw is None:
                parsed.append(None)
            else:
                try:
                    parsed.append(date.fromisoformat(raw) if isinstance(raw, str) else None)
                except ValueError:
                    parsed.append(None)
                if parsed[-1] is None:
                    findings.append(_finding("data.geometry.validity.invalid", "error", f"{key} must be an ISO date or null.", loc))
        if parsed[0] and parsed[1] and parsed[0] > parsed[1]:
            findings.append(_finding("data.geometry.validity.order", "error", "valid_from is later than valid_to.", loc))
        crs = meta.get("crs")
        geom = _geometry(feature.get("geometry"), crs, schema, findings, loc)
        if geom:
            counts["geometry_types"][geom["type"]] = counts["geometry_types"].get(geom["type"], 0) + 1
            key = json.dumps([crs, geom], sort_keys=True, separators=(",", ":"), ensure_ascii=False)
            if key in seen_geometries:
                counts["duplicate_geometries"] += 1
                findings.append(_finding("data.geometry.duplicate", "warning",
                    f"Exact geometry duplicate of feature {seen_geometries[key]}.", loc))
            else:
                seen_geometries[key] = fid
        if not isinstance(feature.get("properties"), dict):
            findings.append(_finding("data.feature.properties.invalid", "error", "properties must be an object.", loc))
    return AuditResult("data", "validate", {"dataset_id": dataset_id or "unknown"}, findings, {
        "dataset_id": dataset_id, **counts, "read_only": True,
        "geometry_validation": "Structural checks only. Geographic accuracy, topology, legal access and factual truth are not certified.",
    })


def validate_files(schema_path, input_path):
    return validate_collection(_json(input_path, "input collection"), load_schema(schema_path))
