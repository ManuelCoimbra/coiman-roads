"""Read-only requirements, milestone and delivery traceability checks."""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path
from .models import AuditResult, Finding

ROOT = Path(__file__).resolve().parent.parent
TASK_ID = re.compile(r"^CMR-\d{4}$")
PARENT_ID = re.compile(r"^\d{2}-\d{2}$")
STATUSES = {"planned", "in_progress", "blocked", "completed", "deferred"}


class TraceabilityError(ValueError):
    """Raised when a traceability manifest cannot be loaded safely."""


def load_manifest(path: str | Path) -> dict:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise TraceabilityError(f"Traceability manifest not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise TraceabilityError(f"Invalid JSON at {exc.lineno}:{exc.colno}: {exc.msg}") from exc
    if not isinstance(data, dict):
        raise TraceabilityError("Manifest root must be an object.")
    return data


def _finding(code, severity, message, location, identity):
    digest = hashlib.sha256(identity.encode("utf-8")).hexdigest()[:16]
    return Finding(code, severity, message, location, f"{code}-{digest}")


def _safe_file(raw, label, findings, identity):
    if not isinstance(raw, str) or not raw.strip():
        findings.append(_finding("requirements.path.invalid", "error",
            f"{label} must be a non-empty repository-relative path.", label, identity))
        return None
    candidate = Path(raw)
    if candidate.is_absolute() or ".." in candidate.parts:
        findings.append(_finding("requirements.path.unsafe", "error",
            f"{label} must not be absolute or traverse outside the repository: {raw}.", raw, identity))
        return None
    resolved = (ROOT / candidate).resolve()
    if ROOT not in resolved.parents or not resolved.is_file():
        findings.append(_finding("requirements.path.missing", "error",
            f"{label} does not resolve to an existing repository file: {raw}.", raw, identity))
        return None
    return resolved


def _task_section(source, parent_id):
    lines = source.read_text(encoding="utf-8").splitlines()
    start = next((i + 1 for i, line in enumerate(lines)
                  if line.strip() == f"## Parent {parent_id}"), None)
    if start is None:
        return ""
    end = next((i for i in range(start, len(lines))
                if re.match(r"^## Parent \d{2}-\d{2}\s*$", lines[i].strip())), len(lines))
    return "\n".join(lines[start:end])


def _validate_references(record, field, detail_key, findings, task_id):
    refs = record.get(field, [])
    if not isinstance(refs, list):
        findings.append(_finding("requirements.references.invalid", "error",
            f"{field} must be an array.", task_id, f"{task_id}:{field}"))
        return []
    seen, valid = set(), []
    for index, ref in enumerate(refs, 1):
        label = f"{task_id}.{field}[{index}]"
        if not isinstance(ref, dict):
            findings.append(_finding("requirements.reference.invalid", "error",
                f"{label} must be an object.", task_id, label))
            continue
        path = _safe_file(ref.get("path"), label + ".path", findings, label)
        if path is None:
            continue
        relative = path.relative_to(ROOT).as_posix()
        if relative in seen:
            findings.append(_finding("requirements.reference.duplicate", "warning",
                f"{label} duplicates reference {relative}.", relative, label))
            continue
        seen.add(relative)
        detail = ref.get(detail_key, "")
        if detail and not isinstance(detail, str):
            findings.append(_finding("requirements.reference.detail.invalid", "error",
                f"{label}.{detail_key} must be a string when supplied.", relative, label + ":detail"))
            continue
        valid.append({"path": relative, detail_key: detail})
    return valid


def trace(data: dict, scope: str) -> AuditResult:
    findings = []
    if not isinstance(data, dict):
        raise TraceabilityError("Manifest root must be an object.")
    if data.get("schema_version") != 1:
        findings.append(_finding("requirements.schema.unsupported", "error",
            "schema_version must be 1.", "schema_version", "schema_version"))
    records = data.get("records")
    if not isinstance(records, list):
        findings.append(_finding("requirements.records.invalid", "error",
            "records must be an array.", "records", "records"))
        records = []
    if not isinstance(scope, str) or not scope.strip():
        raise TraceabilityError("Scope must be a non-empty parent ID, task ID or 'all'.")
    scope = scope.strip()
    if scope.casefold() == "all":
        selected = records
    else:
        selected = [item for item in records if isinstance(item, dict)
                    and (item.get("parent_id") == scope or item.get("task_id") == scope)]
        if not selected:
            findings.append(_finding("requirements.scope.empty", "warning",
                f"No traceability records match scope {scope}.", scope, scope))
    seen_ids, status_counts = set(), {status: 0 for status in sorted(STATUSES)}
    totals = {"requirement_refs": 0, "design_refs": 0, "test_refs": 0, "evidence_refs": 0}
    output_records = []
    for index, record in enumerate(selected, 1):
        label = f"records[{index}]"
        if not isinstance(record, dict):
            findings.append(_finding("requirements.record.invalid", "error",
                f"{label} must be an object.", label, label))
            continue
        task_id, parent_id = record.get("task_id"), record.get("parent_id")
        if not isinstance(task_id, str) or not TASK_ID.fullmatch(task_id):
            findings.append(_finding("requirements.task_id.invalid", "error",
                f"{label}.task_id must use the existing CMR-#### format.", label, f"{label}:task_id"))
            task_id = str(task_id)
        elif task_id in seen_ids:
            findings.append(_finding("requirements.task_id.duplicate", "error",
                f"Duplicate task identifier: {task_id}.", task_id, task_id))
        seen_ids.add(task_id)
        if not isinstance(parent_id, str) or not PARENT_ID.fullmatch(parent_id):
            findings.append(_finding("requirements.parent_id.invalid", "error",
                f"{task_id}.parent_id must use the NN-NN parent milestone format.", task_id, f"{task_id}:parent"))
        source = _safe_file(record.get("source_path"), f"{task_id}.source_path", findings, f"{task_id}:source")
        if source is not None and isinstance(parent_id, str) and PARENT_ID.fullmatch(parent_id):
            section = _task_section(source, parent_id)
            if not section:
                findings.append(_finding("requirements.parent_section.missing", "error",
                    f"{source.relative_to(ROOT)} has no Parent {parent_id} section.",
                    source.relative_to(ROOT).as_posix(), f"{task_id}:{parent_id}:section"))
            elif not re.search(r"\b" + re.escape(task_id) + r"\b", section):
                findings.append(_finding("requirements.task_source.missing", "error",
                    f"{task_id} is not present in Parent {parent_id} in its declared source.",
                    source.relative_to(ROOT).as_posix(), f"{task_id}:{parent_id}:task"))
        status = record.get("status")
        if not isinstance(status, str) or status not in STATUSES:
            findings.append(_finding("requirements.status.invalid", "error",
                f"{task_id}.status must be one of: {', '.join(sorted(STATUSES))}.",
                task_id, f"{task_id}:status"))
        else:
            status_counts[status] += 1
        refs = {}
        for field, detail in (("requirement_refs", "section"), ("design_refs", "section"),
                              ("test_refs", "selector"), ("evidence_refs", "description")):
            refs[field] = _validate_references(record, field, detail, findings, task_id)
            totals[field] += len(refs[field])
        if not refs["requirement_refs"]:
            findings.append(_finding("requirements.mapping.requirement_missing", "error",
                f"{task_id} has no canonical requirement reference.", task_id, f"{task_id}:requirement"))
        if not refs["design_refs"]:
            findings.append(_finding("requirements.mapping.design_missing", "warning",
                f"{task_id} has no design or specification mapping.", task_id, f"{task_id}:design"))
        if not refs["test_refs"]:
            findings.append(_finding("requirements.mapping.test_missing", "warning",
                f"{task_id} has no test reference.", task_id, f"{task_id}:test"))
        if not refs["evidence_refs"]:
            severity = "error" if status == "completed" else "warning"
            findings.append(_finding("requirements.mapping.evidence_missing", severity,
                f"{task_id} has no completion evidence reference.", task_id, f"{task_id}:evidence"))
        dependencies = record.get("dependencies", [])
        if not isinstance(dependencies, list) or any(
                not isinstance(item, str) or not TASK_ID.fullmatch(item) for item in dependencies):
            findings.append(_finding("requirements.dependencies.invalid", "error",
                f"{task_id}.dependencies must contain CMR-#### identifiers.", task_id, f"{task_id}:dependencies"))
            dependencies = []
        if task_id in dependencies:
            findings.append(_finding("requirements.dependencies.self", "error",
                f"{task_id} cannot depend on itself.", task_id, f"{task_id}:self"))
        in_scope_ids = {item.get("task_id") for item in selected if isinstance(item, dict)}
        for dependency in sorted(set(dependencies)):
            if dependency not in in_scope_ids:
                findings.append(_finding("requirements.dependencies.out_of_scope", "info",
                    f"Dependency {dependency} is not represented in this selected scope; its status was not checked.",
                    task_id, f"{task_id}:{dependency}"))
        output_records.append({"task_id": task_id, "parent_id": parent_id, "status": status,
            **refs, "dependencies": sorted(set(dependencies))})
    return AuditResult("requirements", "trace", {"scope": scope}, findings, {
        "scope": scope, "records_checked": len(output_records), "status_counts": status_counts,
        "reference_counts": totals, "read_only": True,
        "completion_authority": "No completion, test pass, milestone approval or release approval is inferred.",
        "records": output_records,
    })
