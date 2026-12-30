"""Profile-driven research register validation and draft reporting."""
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
from .models import AuditResult, Finding
from .profiles import ProfileError, profile_for_register

EVIDENCE = {"R", "S", "P", "H", "-"}
SOURCE_TYPES = {"dataset", "service", "portal", "document", "directory", "other"}
LICENCES = {"open", "restricted", "unknown", "not_applicable"}
STATUSES = {"active", "inactive", "seasonal", "planned", "unknown", "not_applicable"}
DATES = {"checked_on", "metadata_updated", "document_date", "feature_date_start", "feature_date_end", "valid_from", "valid_to"}
SLUG = re.compile(r"^[a-z0-9][a-z0-9._-]{1,63}$")

class RegisterError(ValueError):
    pass

def load(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise RegisterError(f"Register not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise RegisterError(f"Invalid JSON at {exc.lineno}:{exc.colno}: {exc.msg}") from exc
    if not isinstance(data, dict):
        raise RegisterError("Register root must be an object.")
    return data

def valid_date(value):
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False

def validate(data, profile=None):
    if profile is None:
        profile = profile_for_register(data)
    units = profile["administrative_units"]
    unit_field = profile.get("register_unit_field", "administrative_units")
    source_unit_field = profile.get("source_unit_field", "administrative_units")
    assessment_unit_field = profile.get("assessment_unit_field", "administrative_unit")
    unit_label = profile.get("administrative_unit_label", "administrative unit")
    categories = {item["id"]: item["name"] for item in profile["categories"]}
    errors, warnings = [], []
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1.")
    if data.get("region") != profile.get("region"):
        errors.append(f"region must be {profile.get('region')}.")
    if data.get(unit_field) != units:
        field_label = "municipalities" if unit_field == "municipalities" else unit_field
        errors.append(f"{field_label} must match the canonical ordered list of {len(units)}.")
    cats = data.get("categories")
    if not isinstance(cats, list):
        errors.append("categories must be an array.")
        cats = []
    ids = [item.get("id") for item in cats if isinstance(item, dict)]
    safe_ids = [item for item in ids if isinstance(item, str)]
    if set(safe_ids) != set(categories) or len(ids) != len(categories):
        errors.append(f"categories must contain all {len(categories)} canonical IDs exactly once.")
    for item in cats:
        if isinstance(item, dict) and isinstance(item.get("id"), str) and item.get("name") != categories.get(item.get("id")):
            errors.append(f"Incorrect category name for {item.get('id')}.")
    sources = data.get("sources", [])
    assessments = data.get("assessments", [])
    if not isinstance(sources, list):
        errors.append("sources must be an array.")
        sources = []
    if not isinstance(assessments, list):
        errors.append("assessments must be an array.")
        assessments = []
    by_id = {}
    required = {"id", "title", "publisher", "url", source_unit_field, "categories", "source_type", "checked_on"}
    for index, source in enumerate(sources, 1):
        label = f"source[{index}]"
        if not isinstance(source, dict):
            errors.append(f"{label} must be an object.")
            continue
        missing = required - source.keys()
        if missing:
            errors.append(f"{label} missing: {', '.join(sorted(missing))}.")
            continue
        source_id = source["id"]
        if not isinstance(source_id, str) or not SLUG.fullmatch(source_id):
            errors.append(f"{label}.id must be a lowercase slug.")
        elif source_id in by_id:
            errors.append(f"Duplicate source id: {source_id}.")
        else:
            by_id[source_id] = source
        parsed = urlparse(str(source["url"]))
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"{label}.url must be an absolute HTTP(S) URL.")
        if not str(source["title"]).strip() or not str(source["publisher"]).strip():
            errors.append(f"{label} title and publisher must not be empty.")
        if not isinstance(source["source_type"], str) or source["source_type"] not in SOURCE_TYPES:
            errors.append(f"{label}.source_type is invalid.")
        ms, cs = source[source_unit_field], source["categories"]
        if not isinstance(ms, list) or not ms or any(not isinstance(m, str) or (m not in units and m != "*") for m in ms):
            errors.append(f"{label}.{source_unit_field} is invalid.")
        if not isinstance(cs, list) or not cs or any(not isinstance(c, str) or c not in categories for c in cs):
            errors.append(f"{label}.categories is invalid.")
        for field in DATES:
            if source.get(field) not in (None, "") and not valid_date(source[field]):
                errors.append(f"{label}.{field} must use YYYY-MM-DD.")
        if not valid_date(source["checked_on"]):
            errors.append(f"{label}.checked_on must use YYYY-MM-DD.")
        licence = source.get("licence", {})
        state = licence.get("status", "unknown") if isinstance(licence, dict) else None
        if not isinstance(state, str) or state not in LICENCES:
            errors.append(f"{label}.licence.status is invalid.")
        elif state in {"unknown", "restricted"}:
            warnings.append(f"{source_id}: reuse rights are {state}; this is not permission to reuse.")
        elif state == "open" and not licence.get("name"):
            warnings.append(f"{source_id}: open licence has no exact name.")
        if not source.get("resource_id"):
            warnings.append(f"{source_id}: exact resource/layer identifier missing.")
        if source.get("source_type") in {"dataset", "service"} and not source.get("feature_date_start") and not source.get("feature_date_end"):
            warnings.append(f"{source_id}: feature date unknown.")
        if not source.get("crs"):
            warnings.append(f"{source_id}: CRS missing or not applicable.")
        status = source.get("operational_status", "unknown")
        if not isinstance(status, str) or status not in STATUSES:
            errors.append(f"{label}.operational_status is invalid.")
    required_assessment = {assessment_unit_field, "category", "evidence", "source_ids", "reviewed_on", "search_scope"}
    seen = set()
    for index, assessment in enumerate(assessments, 1):
        label = f"assessment[{index}]"
        if not isinstance(assessment, dict):
            errors.append(f"{label} must be an object.")
            continue
        missing = required_assessment - assessment.keys()
        if missing:
            errors.append(f"{label} missing: {', '.join(sorted(missing))}.")
            continue
        unit, category = assessment[assessment_unit_field], assessment["category"]
        if unit not in units:
            errors.append(f"{label} has unknown {unit_label}: {unit}.")
        if not isinstance(category, str) or category not in categories:
            errors.append(f"{label} has unknown category: {category}.")
        if isinstance(unit, str) and isinstance(category, str):
            if (unit, category) in seen:
                errors.append(f"Duplicate assessment: {unit} / {category}.")
            seen.add((unit, category))
        evidence = assessment["evidence"]
        if not isinstance(evidence, list) or not evidence or any(not isinstance(code, str) or code not in EVIDENCE for code in evidence) or len(set(code for code in evidence if isinstance(code, str))) != len(evidence):
            errors.append(f"{label}.evidence must be a non-empty list of unique evidence codes.")
            evidence = []
        elif "-" in evidence and len(evidence) > 1:
            errors.append(f"{label}.evidence cannot combine '-' with other codes.")
        refs = assessment["source_ids"]
        if not isinstance(refs, list):
            errors.append(f"{label}.source_ids must be an array.")
            refs = []
        for source_id in refs:
            source = by_id.get(source_id) if isinstance(source_id, str) else None
            if source is None:
                errors.append(f"{label} references unknown source: {source_id}.")
            elif isinstance(category, str) and category not in source.get("categories", []):
                errors.append(f"{label} source {source_id} is not tagged for {category}.")
            elif isinstance(unit, str) and unit not in source.get(source_unit_field, []) and "*" not in source.get(source_unit_field, []):
                errors.append(f"{label} source {source_id} does not cover {unit}.")
        if not valid_date(assessment["reviewed_on"]):
            errors.append(f"{label}.reviewed_on must use YYYY-MM-DD.")
        if not isinstance(assessment["search_scope"], str) or not assessment["search_scope"].strip():
            errors.append(f"{label}.search_scope is required.")
        if any(code != "-" for code in evidence) and not refs:
            errors.append(f"{label}: positive evidence requires a source id.")
    return errors, warnings

def gaps(data, profile=None):
    profile = profile or profile_for_register(data)
    unit_field = profile.get("assessment_unit_field", "administrative_unit")
    done = {(item.get(unit_field), item.get("category")) for item in data.get("assessments", []) if isinstance(item, dict)}
    return [(unit, category["id"]) for unit in profile["administrative_units"] for category in profile["categories"] if (unit, category["id"]) not in done]

def render_matrix(data, profile=None):
    profile = profile or profile_for_register(data)
    categories = {item["id"]: item["name"] for item in profile["categories"]}
    unit_field = profile.get("assessment_unit_field", "administrative_unit")
    lookup = {(item[unit_field], item["category"]): "/".join(item["evidence"]) for item in data.get("assessments", [])}
    title = f"Generated {profile.get('region', 'Research')} Research Coverage Matrix"
    if profile.get("profile_id") == "aml":
        title = "Generated AML Research Coverage Matrix"
    lines = ["# " + title, "", "Generated from the structured register. Draft output only. It does not replace the canonical evidence matrix.", "", "| " + profile.get("administrative_unit_label", "Administrative unit").title() + " | " + " | ".join(categories.values()) + " |", "|---|" + "|".join("---:" for _ in categories) + "|"]
    for unit in profile["administrative_units"]:
        lines.append("| " + unit + " | " + " | ".join(lookup.get((unit, category), "Not assessed") for category in categories) + " |")
    lines += ["", "Evidence: R exact dataset record, S public GIS service/layer, P official portal/category evidence, H historical/planning/secondary evidence, - no category-specific evidence recorded after a documented search. Not assessed is not evidence of absence.", ""]
    return "\n".join(lines)

def render_report(data, warnings, profile=None):
    profile = profile or profile_for_register(data)
    categories = {item["id"]: item["name"] for item in profile["categories"]}
    counts = {category: Counter() for category in categories}
    for assessment in data.get("assessments", []):
        for code in assessment["evidence"]:
            counts[assessment["category"]][code] += 1
    missing = gaps(data, profile)
    total = len(profile["administrative_units"]) * len(categories)
    title = "AML Research Audit Report" if profile.get("profile_id") == "aml" else f"{profile.get('region', 'Research')} Research Audit Report"
    lines = ["# " + title, "", f"- Sources: {len(data.get('sources', []))}", f"- Assessments: {len(data.get('assessments', []))} / {total}", f"- Unassessed pairs: {len(missing)}", "", "## Category coverage", "", "| Category | R | S | P | H | - | Unassessed |", "|---|---:|---:|---:|---:|---:|---:|"]
    for category, name in categories.items():
        lines.append(f"| {name} | " + " | ".join(str(counts[category][code]) for code in ["R", "S", "P", "H", "-"]) + f" | {sum(1 for _, item in missing if item == category)} |")
    lines += ["", "## Unassessed pairs", ""] + [f"- {unit}: {categories[category]}" for unit, category in missing]
    if not missing:
        lines.append("All administrative-unit/category pairs have an assessment.")
    lines += ["", "## Metadata warnings", ""] + ([f"- {warning}" for warning in warnings] or ["No metadata warnings."])
    lines += ["", "## Interpretation", "", "Evidence codes describe recorded evidence type. They do not certify truth, completeness, current operation, legal reuse or product readiness. An unassessed pair is not evidence of absence.", ""]
    return "\n".join(lines)

def audit(data, profile, command):
    errors, warnings = validate(data, profile)
    findings = [Finding("research.register.invalid", "error", message, finding_id=f"research-register-error-{index:04d}") for index, message in enumerate(errors, 1)]
    findings += [Finding("research.metadata.incomplete", "warning", message, finding_id=f"research-metadata-warning-{index:04d}") for index, message in enumerate(warnings, 1)]
    total = len(profile["administrative_units"]) * len(profile["categories"])
    return AuditResult("research", command, {"profile": profile["profile_id"], "region": profile["region"], "administrative_units": len(profile["administrative_units"]), "categories": len(profile["categories"]), "coverage_pairs": total}, findings, {"sources": len(data.get("sources", [])), "assessments": len(data.get("assessments", [])), "unassessed_pairs": len(gaps(data, profile))})

def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ["validate", "coverage", "matrix", "report"]:
        command = sub.add_parser(name)
        command.add_argument("--register", required=True)
        command.add_argument("--profile")
        if name in {"matrix", "report"}:
            command.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        data = load(args.register)
        profile = profile_for_register(data, args.profile)
    except (RegisterError, ProfileError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    errors, warnings = validate(data, profile)
    if args.command == "validate":
        for warning in warnings:
            print("WARNING: " + warning)
        for error in errors:
            print("ERROR: " + error)
        print(f"Sources: {len(data.get('sources', []))}; assessments: {len(data.get('assessments', []))}; errors: {len(errors)}; warnings: {len(warnings)}")
        return 1 if errors else 0
    if errors:
        print("Register has validation errors. Run validate_sources.py first.", file=sys.stderr)
        for error in errors:
            print("ERROR: " + error, file=sys.stderr)
        return 1
    if args.command == "coverage":
        for unit, category in gaps(data, profile):
            print(f"{unit}\t{category}")
        total = len(profile["administrative_units"]) * len(profile["categories"])
        print(f"Unassessed pairs: {len(gaps(data, profile))} / {total}")
    else:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render_matrix(data, profile) if args.command == "matrix" else render_report(data, warnings, profile), encoding="utf-8")
        print(f"Wrote {output}")
    return 0
