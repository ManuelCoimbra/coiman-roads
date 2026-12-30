"""Synthetic-only validation for the bounded Lisboa source schemas."""
import hashlib
import json
import math
from datetime import date
from pathlib import Path

from .models import AuditResult, Finding


class SourceValidationError(ValueError):
    """Raised when a schema or input document cannot be read."""


def _read_json(path, label):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SourceValidationError(f"{label} not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise SourceValidationError(
            f"Invalid {label} JSON at {exc.lineno}:{exc.colno}: {exc.msg}"
        ) from exc


def _finding(code, severity, message, location):
    digest = hashlib.sha256(location.encode("utf-8")).hexdigest()[:16]
    return Finding(code, severity, message, location, f"{code}-{digest}")


def load_source_schema(path):
    schema = _read_json(path, "source schema")
    if not isinstance(schema, dict) or schema.get("schema_version") != 1:
        raise SourceValidationError("Source schema must be an object with schema_version 1.")
    entries = schema.get("schemas")
    if not isinstance(entries, list) or not entries:
        raise SourceValidationError("Source schema requires a non-empty schemas array.")
    ids = [item.get("id") for item in entries if isinstance(item, dict)]
    if len(ids) != len(entries) or any(not isinstance(item, str) or not item for item in ids):
        raise SourceValidationError("Every source schema requires a non-empty id.")
    if len(ids) != len(set(ids)):
        raise SourceValidationError("Source schema IDs must be unique.")
    return schema


def _valid_date(value):
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def validate_source_document(data, schema):
    findings = []
    if not isinstance(data, dict):
        raise SourceValidationError("Input source document root must be an object.")

    if data.get("schema_version") != 1:
        findings.append(_finding("source.schema.version", "error",
            "schema_version must be 1.", "schema_version"))

    schema_id = data.get("source_schema_id")
    definitions = {item["id"]: item for item in schema["schemas"]}
    definition = definitions.get(schema_id) if isinstance(schema_id, str) else None
    if definition is None:
        findings.append(_finding("source.schema.id.unknown", "error",
            f"Unknown source schema ID: {schema_id}.", "source_schema_id"))
        definition = {"id": schema_id or "unknown", "required_properties": [],
                      "date_fields": [], "crs_policy": "unknown_allowed"}

    dataset_id = data.get("dataset_id")
    if not isinstance(dataset_id, str) or not dataset_id.strip():
        findings.append(_finding("source.dataset.id.invalid", "error",
            "dataset_id must be a non-empty string.", "dataset_id"))

    records = data.get("source_records")
    if not isinstance(records, list):
        findings.append(_finding("source.provenance.invalid", "error",
            "source_records must be an array.", "source_records"))
        records = []

    record_types = set()
    record_ids = set()
    service_records = []
    for index, record in enumerate(records):
        location = f"source_records[{index}]"
        if not isinstance(record, dict):
            findings.append(_finding("source.provenance.record.invalid", "error",
                "Each provenance record must be an object.", location))
            continue
        record_id = record.get("record_id")
        if not isinstance(record_id, str) or not record_id.strip():
            findings.append(_finding("source.provenance.id.invalid", "error",
                "record_id must be a non-empty string.", location))
        elif record_id in record_ids:
            findings.append(_finding("source.provenance.id.duplicate", "error",
                f"Duplicate provenance record ID: {record_id}.", location))
        else:
            record_ids.add(record_id)
        record_type = record.get("record_type")
        if record_type not in schema.get("source_record_types", []):
            findings.append(_finding("source.provenance.type.invalid", "error",
                f"Unsupported provenance record type: {record_type}.", location))
        else:
            record_types.add(record_type)
        source_ref = record.get("source_ref")
        if not isinstance(source_ref, str) or not source_ref.startswith("urn:cmr:synthetic:"):
            findings.append(_finding("source.provenance.reference.invalid", "error",
                "Prototype provenance references must use the synthetic URN namespace.", location))
        metadata = record.get("metadata")
        if not isinstance(metadata, dict):
            findings.append(_finding("source.provenance.metadata.invalid", "error",
                "Provenance metadata must be an object.", location))
            metadata = {}
        if record_type == "service_layer":
            service_records.append(metadata)
            crs = metadata.get("crs")
            if crs not in schema.get("allowed_crs", []):
                findings.append(_finding("source.crs.invalid", "error",
                    f"Unsupported or missing CRS declaration: {crs}.", location + ".metadata.crs"))
            geometry_type = metadata.get("geometry_type")
            if geometry_type != schema.get("geometry_type", "Point"):
                findings.append(_finding("source.geometry.type.invalid", "error",
                    "Service-layer geometry type does not match the source schema.", location + ".metadata.geometry_type"))
            edit_date = metadata.get("service_data_edit_date")
            if edit_date is not None and not _valid_date(edit_date):
                findings.append(_finding("source.service_edit_date.invalid", "error",
                    "service_data_edit_date must be an ISO date or null.", location))
            survey_date = metadata.get("feature_survey_date")
            if survey_date is not None and not _valid_date(survey_date):
                findings.append(_finding("source.feature_survey_date.invalid", "error",
                    "feature_survey_date must be an ISO date or null.", location))

    for required_type in ("catalogue_dataset", "catalogue_resource", "service_layer"):
        if required_type not in record_types:
            findings.append(_finding("source.provenance.type.missing", "error",
                f"Missing distinct {required_type} provenance record.", "source_records." + required_type))
    if len(service_records) > 1:
        findings.append(_finding("source.provenance.service_layer.multiple", "warning",
            "Multiple service-layer records are retained separately; their relationship is not inferred.",
            "source_records"))

    declared_crs = data.get("declared_crs", "unknown")
    if declared_crs not in schema.get("allowed_crs", []):
        findings.append(_finding("source.crs.invalid", "error",
            f"Unsupported dataset CRS declaration: {declared_crs}.", "declared_crs"))
    for index, metadata in enumerate(service_records):
        service_crs = metadata.get("crs", "unknown")
        if declared_crs != "unknown" and service_crs != "unknown" and declared_crs != service_crs:
            findings.append(_finding("source.crs.conflict", "error",
                "Dataset and service-layer CRS declarations conflict; no conversion is attempted.",
                f"source_records.service_layer[{index}].metadata.crs"))

    policy = definition.get("crs_policy")
    if policy == "epsg3857" and declared_crs not in ("EPSG:3857", "unknown"):
        findings.append(_finding("source.crs.policy", "error",
            "This source schema expects EPSG:3857 or an explicitly unknown CRS.", "declared_crs"))
    if policy == "unknown_allowed" and declared_crs != "unknown":
        findings.append(_finding("source.crs.unknown_expected", "warning",
            "The reviewed source CRS is unresolved; retain it as unknown until verified.", "declared_crs"))
    for index, metadata in enumerate(service_records):
        service_crs = metadata.get("crs", "unknown")
        location = f"source_records.service_layer[{index}].metadata.crs"
        if policy == "epsg3857" and service_crs not in ("EPSG:3857", "unknown"):
            findings.append(_finding("source.crs.policy", "error",
                "This source schema expects EPSG:3857 or an explicitly unknown service-layer CRS.", location))
        if policy == "unknown_allowed" and service_crs != "unknown":
            findings.append(_finding("source.crs.unknown_expected", "warning",
                "The service-layer CRS is unresolved; retain it as unknown until verified.", location))

    features = data.get("features")
    if not isinstance(features, list) or not features:
        findings.append(_finding("source.features.invalid", "error",
            "features must be a non-empty array.", "features"))
        features = []

    seen_ids = set()
    for index, feature in enumerate(features):
        location = f"features[{index}]"
        if not isinstance(feature, dict):
            findings.append(_finding("source.feature.invalid", "error",
                "Each feature must be an object.", location))
            continue
        feature_id = feature.get("id")
        if not isinstance(feature_id, str) or not feature_id.strip():
            findings.append(_finding("source.feature.id.invalid", "error",
                "Feature id must be a non-empty string.", location))
        elif feature_id in seen_ids:
            findings.append(_finding("source.feature.id.duplicate", "warning",
                f"Duplicate feature ID: {feature_id}. Identity semantics are not inferred.", location))
        else:
            seen_ids.add(feature_id)
        geometry = feature.get("geometry")
        if not isinstance(geometry, dict) or geometry.get("type") != schema.get("geometry_type", "Point"):
            findings.append(_finding("source.geometry.type.invalid", "error",
                f"Geometry must be {schema.get('geometry_type', 'Point')}.", location + ".geometry"))
        else:
            coordinates = geometry.get("coordinates")
            if (not isinstance(coordinates, list) or len(coordinates) != 2 or
                any(isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value)
                    for value in coordinates)):
                findings.append(_finding("source.geometry.coordinates.invalid", "error",
                    "Point coordinates must contain exactly two finite numeric ordinates.", location + ".geometry"))
            elif declared_crs == "OGC:CRS84" and not (
                -180 <= coordinates[0] <= 180 and -90 <= coordinates[1] <= 90
            ):
                findings.append(_finding("source.geometry.coordinates.range", "error",
                    "OGC:CRS84 coordinates require longitude [-180, 180] and latitude [-90, 90].",
                    location + ".geometry"))

        properties = feature.get("properties")
        if not isinstance(properties, dict):
            findings.append(_finding("source.feature.properties.invalid", "error",
                "Feature properties must be an object.", location + ".properties"))
            continue
        for field in definition.get("required_properties", []):
            if field not in properties or properties[field] is None or properties[field] == "":
                findings.append(_finding("source.feature.property.missing", "error",
                    f"Missing required property: {field}.", location + ".properties." + field))
        expected = set(definition.get("required_properties", []))
        for field in sorted(set(properties) - expected):
            findings.append(_finding("source.feature.property.unexpected", "warning",
                f"Unexpected property retained without interpretation: {field}.",
                location + ".properties." + field))
        for field in definition.get("date_fields", []):
            value = properties.get(field)
            if value is not None and not _valid_date(value):
                findings.append(_finding("source.feature.date.invalid", "error",
                    f"{field} must be an ISO date or null; no date meaning is inferred.",
                    location + ".properties." + field))

    service_summary = []
    for metadata in service_records:
        service_summary.append({
            "crs": metadata.get("crs", "unknown"),
            "service_data_edit_date": metadata.get("service_data_edit_date"),
            "feature_survey_date": metadata.get("feature_survey_date"),
        })

    return AuditResult("data", "validate-source", {
        "profile": "lisboa-synthetic",
        "source_schema_id": schema_id,
        "dataset_id": dataset_id,
    }, findings, {
        "dataset_id": dataset_id,
        "source_schema_id": schema_id,
        "features_checked": len(features),
        "provenance_record_types": sorted(record_types),
        "declared_crs": declared_crs,
        "service_metadata": service_summary,
        "structural_validation_only": True,
        "network_access": False,
        "input_modified": False,
        "limitations": schema.get("limitations", []),
    })


def validate_source_files(schema_path, input_path):
    root = Path(__file__).resolve().parent.parent
    allowed_schema = (root / "config/audit/schemas/lisboa-source-schemas.v1.json").resolve()
    allowed_fixtures = (root / "tests/fixtures/lisboa_sources").resolve()
    try:
        selected_schema = Path(schema_path).resolve(strict=True)
        selected_input = Path(input_path).resolve(strict=True)
    except FileNotFoundError as exc:
        raise SourceValidationError(f"Prototype input not found: {exc.filename}") from exc
    if selected_schema != allowed_schema or not selected_schema.is_file():
        raise SourceValidationError("The prototype accepts only its versioned Lisboa source schema.")
    if not selected_input.is_relative_to(allowed_fixtures) or not selected_input.is_file():
        raise SourceValidationError("Input must resolve inside tests/fixtures/lisboa_sources; external files are outside this prototype scope.")
    return validate_source_document(_read_json(selected_input, "input source document"),
                                    load_source_schema(selected_schema))
