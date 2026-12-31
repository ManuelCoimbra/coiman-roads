"""Read-only validator for synthetic Phase 6B network bundles."""
import argparse
import json
import math
import re
import sys
from datetime import date, datetime
from pathlib import Path

from .models import AuditResult, Finding

FIXTURE_ROOT = Path("tests/fixtures/network")
COLLECTIONS = ("source_records", "nodes", "edges", "turn_restrictions", "crossings", "transfers", "scheduled_services")
ROOT_KEYS = {"schema_version", "fixture_only", "network_id", "network_state", "effective_period", *COLLECTIONS, "fixture_expectation"}
ROOT_REQUIRED = ROOT_KEYS - {"fixture_expectation"}
ALLOWED = {
    "source_records": {"id", "source_type", "source_identifier", "licence_status", "retrieved_at"},
    "nodes": {"id", "node_type", "mode", "level", "position", "access", "verification_status", "source_ref"},
    "edges": {"id", "mode", "from_node", "to_node", "level_from", "level_to", "connector_type", "access", "verification_status", "source_ref"},
    "turn_restrictions": {"id", "incoming_edge", "via_node", "outgoing_edge", "restriction", "effective_period", "source_ref"},
    "crossings": {"id", "crossing_type", "feature_a", "feature_b", "level_a", "level_b", "physical_connection", "connector_ref", "source_ref"},
    "transfers": {"id", "from_node", "to_node", "from_mode", "to_mode", "pathway_edge_ids", "access", "accessibility", "published_minimum_seconds", "estimated_seconds", "effective_period", "source_ref"},
    "scheduled_services": {"id", "service_type", "from_facility", "to_facility", "schedule_ref", "operating_calendar_ref", "time_zone", "verification_status", "source_ref"},
}
REQUIRED = {
    "source_records": {"id", "source_type", "source_identifier", "licence_status", "retrieved_at"},
    "nodes": {"id", "node_type", "mode", "level", "position", "access", "verification_status", "source_ref"},
    "edges": {"id", "mode", "from_node", "to_node", "level_from", "level_to", "access", "verification_status", "source_ref"},
    "turn_restrictions": {"id", "incoming_edge", "via_node", "outgoing_edge", "restriction", "effective_period", "source_ref"},
    "crossings": {"id", "crossing_type", "feature_a", "feature_b", "level_a", "level_b", "physical_connection", "source_ref"},
    "transfers": {"id", "from_node", "to_node", "from_mode", "to_mode", "pathway_edge_ids", "access", "accessibility", "effective_period", "source_ref"},
    "scheduled_services": {"id", "service_type", "from_facility", "to_facility", "schedule_ref", "operating_calendar_ref", "time_zone", "verification_status", "source_ref"},
}
ALLOWED_ENDPOINTS = {
    "road": {"road", "facility"},
    "pedestrian": {"pedestrian", "facility", "rail"},
    "cycling": {"cycling", "facility"},
    "rail": {"rail"},
}
VALID_MODES = {"road", "pedestrian", "cycling", "rail"}
VALID_ACCESS = {"permitted", "prohibited", "conditional", "unknown"}
VALID_VERIFICATION = {"unverified", "provisional", "verified", "disputed", "stale", "unknown"}


class MobilityValidationError(ValueError):
    """The manifest or fixture boundary cannot be safely processed."""


class Collector:
    def __init__(self):
        self.findings = []

    def add(self, code, severity, location, message, identity=None):
        suffix = identity or location
        self.findings.append(Finding(code, severity, message, location, f"mobility:{code}:{suffix}"))


def _is_date(value):
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def _is_datetime(value):
    if not isinstance(value, str) or not re.fullmatch(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})",
        value,
    ):
        return False
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).tzinfo is not None
    except ValueError:
        return False


def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _enum(value, allowed, location, field, collector):
    if not isinstance(value, str) or value not in allowed:
        collector.add("mobility.schema.root_invalid", "error", location, f"{field} has an unsupported value.")


def _period(period, location, collector):
    if not isinstance(period, dict) or set(period) != {"valid_from", "valid_to"}:
        collector.add("mobility.period.invalid", "error", location, "Effective period must contain valid_from and valid_to.")
        return
    start, end = period.get("valid_from"), period.get("valid_to")
    if start is not None and not _is_date(start) or end is not None and not _is_date(end):
        collector.add("mobility.period.invalid", "error", location, "Effective period dates must use YYYY-MM-DD or null.")
    elif start and end and start > end:
        collector.add("mobility.period.invalid", "error", location, "Effective period starts after it ends.")


def _records(data, collection):
    value = data.get(collection)
    return value if isinstance(value, list) else []


def _lookup(mapping, key):
    return mapping.get(key) if isinstance(key, str) else None


def validate_bundle(data, fixture_path):
    c = Collector()
    if not isinstance(data, dict):
        c.add("mobility.schema.root_invalid", "error", fixture_path, "Bundle root must be a JSON object.")
        return c.findings
    missing = ROOT_REQUIRED - data.keys()
    extra = data.keys() - ROOT_KEYS
    if missing or extra:
        c.add("mobility.schema.root_invalid", "error", fixture_path,
              f"Root fields invalid. Missing: {sorted(missing)}; unexpected: {sorted(extra)}.")
    if not isinstance(data.get("schema_version"), int) or isinstance(data.get("schema_version"), bool) or data.get("schema_version") != 1:
        c.add("mobility.schema.version_unsupported", "error", fixture_path, "Only network bundle schema version 1 is supported.")
    if data.get("fixture_only") is not True:
        c.add("mobility.fixture.synthetic_required", "error", fixture_path, "fixture_only must be true.")
    if not isinstance(data.get("network_id"), str) or not data.get("network_id"):
        c.add("mobility.schema.root_invalid", "error", fixture_path, "network_id must be a non-empty string.")
    state = data.get("network_state")
    if isinstance(state, str) and state in {"historical", "planned", "hypothetical"}:
        c.add("mobility.network.state." + state, "info", fixture_path, f"Bundle state is {state}; it must not be presented as current.")
    elif state != "current":
        c.add("mobility.schema.root_invalid", "error", fixture_path, "network_state is invalid.")
    _period(data.get("effective_period"), fixture_path + ":effective_period", c)

    records = {name: _records(data, name) for name in COLLECTIONS}
    for name in COLLECTIONS:
        if not isinstance(data.get(name), list):
            c.add("mobility.schema.root_invalid", "error", fixture_path + ":" + name, f"{name} must be an array.")
    for collection, items in records.items():
        seen = set()
        duplicate_reported = set()
        for index, item in enumerate(items):
            loc = f"{fixture_path}:{collection}[{index}]"
            if not isinstance(item, dict):
                c.add("mobility.schema.root_invalid", "error", loc, "Entity must be an object.")
                continue
            absent = REQUIRED[collection] - item.keys()
            unexpected = item.keys() - ALLOWED[collection]
            if absent or unexpected:
                c.add("mobility.schema.root_invalid", "error", loc, f"Missing required fields: {sorted(absent)}; unexpected fields: {sorted(unexpected)}.")
            identifier = item.get("id")
            if isinstance(identifier, str):
                if identifier in seen and identifier not in duplicate_reported:
                    c.add("mobility.id.duplicate", "error", loc, f"Duplicate identifier {identifier}.", identifier)
                    duplicate_reported.add(identifier)
                seen.add(identifier)
            else:
                c.add("mobility.schema.root_invalid", "error", loc, "Entity id must be a string.")
    sources = {item.get("id"): item for item in records["source_records"] if isinstance(item, dict) and isinstance(item.get("id"), str)}
    nodes = {item.get("id"): item for item in records["nodes"] if isinstance(item, dict) and isinstance(item.get("id"), str)}
    edges = {item.get("id"): item for item in records["edges"] if isinstance(item, dict) and isinstance(item.get("id"), str)}
    feature_ids = set(nodes) | set(edges)
    connector_ids = {key for key, value in nodes.items() if value.get("node_type") == "connector"} | {
        key for key, value in edges.items() if value.get("connector_type") in {"ramp", "stairs", "lift", "vertical_link"}
    }
    for source in records["source_records"]:
        if isinstance(source, dict) and (source.get("source_type") != "synthetic_fixture" or source.get("licence_status") != "synthetic"):
            c.add("mobility.fixture.synthetic_required", "error", fixture_path + ":source_records", "Every source record must be synthetic_fixture with synthetic licence status.", str(source.get("id", "source")))
    for collection, items in records.items():
        for index, item in enumerate(items):
            if not isinstance(item, dict):
                continue
            ident = str(item.get("id", index))
            loc = f"{fixture_path}:{collection}:{ident}"
            if collection != "source_records":
                source_ref = item.get("source_ref")
                if not isinstance(source_ref, str) or source_ref not in sources:
                    c.add("mobility.provenance.source_unresolved", "error", loc, f"Source reference {source_ref!r} does not resolve.", ident)
            if collection == "source_records":
                _enum(item.get("source_type"), {"synthetic_fixture", "official_record", "operator_record", "survey", "other"}, loc, "source_type", c)
                _enum(item.get("licence_status"), {"synthetic", "declared", "review_required", "unknown"}, loc, "licence_status", c)
                source_identifier = item.get("source_identifier")
                if not isinstance(source_identifier, str) or not source_identifier.strip():
                    c.add("mobility.schema.root_invalid", "error", loc, "source_identifier must be a non-empty string.", ident)
                if not _is_datetime(item.get("retrieved_at")):
                    c.add("mobility.schema.root_invalid", "error", loc, "retrieved_at must be an RFC 3339 date-time with a timezone.", ident)
            elif collection == "nodes":
                _enum(item.get("node_type"), {"junction", "access_point", "facility", "platform", "stop", "berth", "terminal", "crossing", "connector"}, loc, "node_type", c)
                _enum(item.get("mode"), {"road", "pedestrian", "cycling", "rail", "facility"}, loc, "node mode", c)
                position = item.get("position")
                if not isinstance(position, dict) or set(position) != {"x", "y"} or any(not _finite_number(position.get(axis)) for axis in ("x", "y")):
                    c.add("mobility.schema.root_invalid", "error", loc, "position must contain finite numeric x and y coordinates.", ident)
                if not isinstance(item.get("level"), int) or isinstance(item.get("level"), bool):
                    c.add("mobility.schema.root_invalid", "error", loc, "Node level must be an integer.", ident)
            elif collection == "edges":
                for field in ("level_from", "level_to"):
                    if not isinstance(item.get(field), int) or isinstance(item.get(field), bool):
                        c.add("mobility.schema.root_invalid", "error", loc, f"{field} must be an integer.", ident)
                if item.get("connector_type") is not None:
                    _enum(item.get("connector_type"), {"ramp", "stairs", "lift", "vertical_link", "none"}, loc, "connector_type", c)
            elif collection == "turn_restrictions":
                _enum(item.get("restriction"), {"prohibited", "only"}, loc, "restriction", c)
            elif collection == "crossings":
                _enum(item.get("crossing_type"), {"bridge", "tunnel", "overpass", "underpass", "at_grade", "other"}, loc, "crossing_type", c)
                for field in ("level_a", "level_b"):
                    if not isinstance(item.get(field), int) or isinstance(item.get(field), bool):
                        c.add("mobility.schema.root_invalid", "error", loc, f"{field} must be an integer.", ident)
                if not isinstance(item.get("physical_connection"), bool):
                    c.add("mobility.schema.root_invalid", "error", loc, "physical_connection must be a boolean.", ident)
            elif collection == "transfers":
                _enum(item.get("from_mode"), {"road", "pedestrian", "cycling", "rail", "facility"}, loc, "from_mode", c)
                _enum(item.get("to_mode"), {"road", "pedestrian", "cycling", "rail", "facility"}, loc, "to_mode", c)
                _enum(item.get("accessibility"), {"step_free", "steps", "partial", "unknown"}, loc, "accessibility", c)
                for seconds_field in ("published_minimum_seconds", "estimated_seconds"):
                    seconds = item.get(seconds_field)
                    if seconds is not None and (not isinstance(seconds, int) or isinstance(seconds, bool) or seconds < 0):
                        c.add("mobility.schema.root_invalid", "error", loc, f"{seconds_field} must be a non-negative integer or null.", ident)
            elif collection == "scheduled_services":
                _enum(item.get("service_type"), {"ferry", "flight"}, loc, "service_type", c)
                for field in ("schedule_ref", "operating_calendar_ref", "time_zone"):
                    value = item.get(field)
                    if not isinstance(value, str) or not value.strip():
                        c.add("mobility.schema.root_invalid", "error", loc, f"{field} must be a non-empty string.", ident)
            if collection in {"nodes", "edges", "transfers"}:
                access = item.get("access")
                if not isinstance(access, dict):
                    c.add("mobility.schema.root_invalid", "error", loc + ":access", "Access must be an object.", ident)
                else:
                    if access.keys() - {"status", "condition_ref", "legal_basis_ref"}:
                        c.add("mobility.schema.root_invalid", "error", loc + ":access", "Access object contains unsupported fields.", ident)
                    status = access.get("status")
                    if not isinstance(status, str) or status not in VALID_ACCESS:
                        c.add("mobility.schema.root_invalid", "error", loc + ":access", "Access status is invalid.", ident)
                    elif status == "unknown":
                        c.add("mobility.access.unknown", "warning", loc, "Unknown access must not be treated as permission.", ident)
                    elif status == "conditional":
                        if not access.get("condition_ref"):
                            c.add("mobility.schema.root_invalid", "error", loc + ":access", "Conditional access requires condition_ref.", ident)
                        c.add("mobility.access.conditional", "warning", loc, "Conditional access requires separate authoritative evaluation.", ident)
            verification = item.get("verification_status")
            if verification is not None:
                if not isinstance(verification, str) or verification not in VALID_VERIFICATION:
                    c.add("mobility.schema.root_invalid", "error", loc, "Verification status is invalid.", ident)
                elif verification in {"unverified", "disputed", "stale", "unknown"}:
                    c.add("mobility.verification." + verification, "warning", loc, f"Verification status is {verification}.", ident)
            if collection in {"turn_restrictions", "transfers"}:
                _period(item.get("effective_period"), loc + ":effective_period", c)
    for edge in records["edges"]:
        if not isinstance(edge, dict):
            continue
        ident = str(edge.get("id", "edge")); loc = f"{fixture_path}:edges:{ident}"
        mode = edge.get("mode")
        if not isinstance(mode, str) or mode not in VALID_MODES:
            c.add("mobility.edge.mode.unsupported", "error", loc, f"Unsupported edge mode {mode!r}.", ident)
        a, b = _lookup(nodes, edge.get("from_node")), _lookup(nodes, edge.get("to_node"))
        if a is None or b is None:
            c.add("mobility.node.reference_unresolved", "error", loc, "Edge endpoint node does not resolve.", ident)
            continue
        allowed = ALLOWED_ENDPOINTS.get(mode, set()) if isinstance(mode, str) else set()
        if not isinstance(a.get("mode"), str) or a.get("mode") not in allowed or not isinstance(b.get("mode"), str) or b.get("mode") not in allowed:
            c.add("mobility.edge.endpoint_mode_mismatch", "error", loc, "Endpoint node modes are incompatible with the edge mode.", ident)
        if edge.get("level_from") != a.get("level") or edge.get("level_to") != b.get("level"):
            c.add("mobility.edge.level_mismatch", "error", loc, "Edge endpoint levels differ from referenced node levels.", ident)
        if edge.get("level_from") != edge.get("level_to") and edge.get("connector_type") not in {"ramp", "stairs", "lift", "vertical_link"}:
            c.add("mobility.edge.level.connector_missing", "error", loc, "A level change requires an explicit connector type.", ident)
    for turn in records["turn_restrictions"]:
        if not isinstance(turn, dict): continue
        ident = str(turn.get("id", "turn")); loc = f"{fixture_path}:turn_restrictions:{ident}"
        incoming, outgoing = _lookup(edges, turn.get("incoming_edge")), _lookup(edges, turn.get("outgoing_edge"))
        via = _lookup(nodes, turn.get("via_node"))
        if incoming is None or outgoing is None or via is None:
            c.add("mobility.turn.reference_unresolved", "error", loc, "Incoming edge, outgoing edge or via node does not resolve.", ident)
        elif incoming.get("to_node") != turn.get("via_node") or outgoing.get("from_node") != turn.get("via_node"):
            c.add("mobility.turn.sequence_disconnected", "error", loc, "Turn edges do not form the directed incoming, via-node, outgoing sequence.", ident)
    for crossing in records["crossings"]:
        if not isinstance(crossing, dict): continue
        ident = str(crossing.get("id", "crossing")); loc = f"{fixture_path}:crossings:{ident}"
        a, b = crossing.get("feature_a"), crossing.get("feature_b")
        connector_ref = crossing.get("connector_ref")
        if (not isinstance(a, str) or not isinstance(b, str) or a not in feature_ids or b not in feature_ids
                or (connector_ref is not None and (not isinstance(connector_ref, str) or connector_ref not in connector_ids))):
            c.add("mobility.crossing.reference_unresolved", "error", loc, "Crossing features must resolve to network nodes or edges and connector_ref must resolve to a declared connector.", ident)
        if crossing.get("physical_connection") is True and not crossing.get("connector_ref"):
            c.add("mobility.crossing.connector_missing", "error", loc, "A physical crossing connection requires a connector reference.", ident)
    for transfer in records["transfers"]:
        if not isinstance(transfer, dict): continue
        ident = str(transfer.get("id", "transfer")); loc = f"{fixture_path}:transfers:{ident}"
        start, end = transfer.get("from_node"), transfer.get("to_node")
        path_ids = transfer.get("pathway_edge_ids")
        if not isinstance(start, str) or not isinstance(end, str) or start not in nodes or end not in nodes or not isinstance(path_ids, list) or any(not isinstance(pid, str) or pid not in edges for pid in path_ids):
            c.add("mobility.transfer.reference_unresolved", "error", loc, "Transfer endpoint or pathway edge reference does not resolve.", ident)
            continue
        if transfer.get("accessibility") == "unknown":
            c.add("mobility.transfer.accessibility.unknown", "warning", loc, "Unknown accessibility must not be described as step-free or accessible.", ident)
        if transfer.get("estimated_seconds") is not None:
            c.add("mobility.transfer.duration.estimated", "warning", loc, "Transfer duration is an estimate, not a published or guaranteed time.", ident)
        if path_ids:
            current = start; valid_path = True
            for pid in path_ids:
                edge = edges[pid]
                if edge.get("mode") != "pedestrian":
                    c.add("mobility.transfer.pathway_mode_invalid", "error", loc, f"Pathway edge {pid} is not pedestrian.", ident); valid_path = False; break
                if edge.get("from_node") != current:
                    valid_path = False; break
                current = edge.get("to_node")
            if not valid_path or current != end:
                c.add("mobility.transfer.pathway_disconnected", "error", loc, "Pedestrian pathway edges do not form an ordered path between transfer endpoints.", ident)
    for service in records["scheduled_services"]:
        if not isinstance(service, dict): continue
        ident = str(service.get("id", "service")); loc = f"{fixture_path}:scheduled_services:{ident}"
        for field in ("from_facility", "to_facility"):
            node = _lookup(nodes, service.get(field))
            if (node is None or node.get("mode") != "facility" or not isinstance(node.get("node_type"), str)
                    or node.get("node_type") not in {"facility", "berth", "terminal"}):
                c.add("mobility.service.facility_invalid", "error", loc, f"{field} must reference a facility, berth or terminal node.", ident)
                break
        c.add("mobility.service.scheduled_only", "info", loc, "Scheduled service is not a geometric edge, confirmed booking or real-time operation.", ident)
    return c.findings


def validate_manifest(manifest_path):
    root = Path.cwd().resolve()
    fixture_root = (root / FIXTURE_ROOT).resolve()
    supplied = Path(manifest_path)
    resolved_manifest = (root / supplied).resolve() if not supplied.is_absolute() else supplied.resolve()
    if resolved_manifest != fixture_root / "manifest.json":
        raise MobilityValidationError("Manifest must be tests/fixtures/network/manifest.json.")
    try:
        manifest = json.loads(resolved_manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise MobilityValidationError(f"Cannot read valid network fixture manifest: {exc}") from exc
    if (not isinstance(manifest, dict) or not isinstance(manifest.get("manifest_version"), int)
            or isinstance(manifest.get("manifest_version"), bool) or manifest.get("manifest_version") != 1):
        raise MobilityValidationError("Manifest must be a version 1 object.")
    if manifest.get("schema") != "config/audit/schemas/network-graph.v1.schema.json":
        raise MobilityValidationError("Manifest schema path is not the canonical network schema.")
    entries = []
    for group in ("positive", "negative"):
        values = manifest.get(group)
        if not isinstance(values, list):
            raise MobilityValidationError(f"Manifest {group} entries must be an array.")
        entries.extend(values)
    collector = Collector()
    fixture_count = 0
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
            raise MobilityValidationError("Every manifest entry must contain a fixture path.")
        rel = Path(entry["path"])
        target = (fixture_root / rel).resolve()
        if rel.is_absolute() or not target.is_relative_to(fixture_root) or target == fixture_root:
            raise MobilityValidationError(f"Fixture path escapes the synthetic fixture directory: {entry['path']}")
        try:
            data = json.loads(target.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            collector.add("mobility.input.invalid_json", "error", (FIXTURE_ROOT / rel).as_posix(), f"Invalid JSON at {exc.lineno}:{exc.colno}: {exc.msg}.")
            fixture_count += 1
            continue
        except OSError as exc:
            raise MobilityValidationError(f"Cannot read fixture {entry['path']}: {exc}") from exc
        relative = (FIXTURE_ROOT / rel).as_posix()
        collector.findings.extend(validate_bundle(data, relative))
        fixture_count += 1
    severity_order = {"error": 0, "warning": 1, "info": 2}
    collector.findings.sort(key=lambda f: (f.location or "", severity_order.get(f.severity, 9), f.code, f.finding_id or ""))
    result = AuditResult(
        "network_mobility", "mobility validate",
        {"manifest": (FIXTURE_ROOT / "manifest.json").as_posix(), "fixture_only": True},
        collector.findings,
        {"fixtures_checked": fixture_count, "errors": sum(f.severity == "error" for f in collector.findings),
         "warnings": sum(f.severity == "warning" for f in collector.findings),
         "info": sum(f.severity == "info" for f in collector.findings)},
    )
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    try:
        result = validate_manifest(args.manifest)
    except MobilityValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    from .reporting import render_json
    if args.format == "json":
        print(render_json(result), end="")
    else:
        print(f"Fixtures checked: {result.summary['fixtures_checked']}")
        for finding in result.findings:
            print(f"{finding.severity.upper()}: {finding.code} [{finding.location}]: {finding.message}")
        print("Errors: {errors}; warnings: {warnings}; info: {info}".format(**result.summary))
    return 1 if result.errors else 0
