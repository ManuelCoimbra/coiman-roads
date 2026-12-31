"""Shared command-line entry point for CMR audit toolkits."""
import argparse
import sys
from . import __version__
from .profiles import ProfileError, profile_for_register
from .research import RegisterError, audit, gaps, load, main as research_main
from .reporting import render_json
from .models import AuditResult, Finding
from .documentation import run_documentation_check
from .context import ContextPlanError, build_context_plan, build_handover, render_handover
from .requirements import TraceabilityError, load_manifest as load_requirements_manifest, trace as trace_requirements
from .data_quality import DataQualityError, validate_files as validate_data_files
from .source_validation import SourceValidationError, validate_source_files
from .mobility import main as mobility_main


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m cmr_audit", description="CMR shared audit toolkits")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="toolkit", required=True)
    research = sub.add_parser("research", help="Research register and coverage checks")
    commands = research.add_subparsers(dest="command", required=True)
    for name in ("validate", "coverage", "matrix", "report"):
        item = commands.add_parser(name)
        item.add_argument("--profile", required=True)
        item.add_argument("--register", required=True)
        item.add_argument("--format", choices=("text", "json"), default="text")
        if name in {"matrix", "report"}:
            item.add_argument("--output", required=True)
    documentation = sub.add_parser("documentation", help="Documentation integrity checks")
    doc_commands = documentation.add_subparsers(dest="doc_command", required=True)
    doc_check = doc_commands.add_parser("check", help="Run Markdown, ownership and advisory conflict checks")
    mode = doc_check.add_mutually_exclusive_group()
    mode.add_argument("--all", action="store_true", help="Check all Markdown files (default)")
    mode.add_argument("--changed-only", action="store_true", help="Check changed Markdown files from --base")
    doc_check.add_argument("--base", help="Git ref used with --changed-only")
    doc_check.add_argument("--format", choices=("text", "json"), default="text")

    context = sub.add_parser("context", help="Claude Code context planning and handovers")
    context_commands = context.add_subparsers(dest="context_command", required=True)
    plan = context_commands.add_parser("plan", help="Build a read-only context plan from an existing task-guide route")
    plan.add_argument("--task", required=True)
    plan.add_argument("--guide", required=True)
    plan.add_argument("--route", required=True)
    plan.add_argument("--include-optional", action="append", default=[])
    plan.add_argument("--format", choices=("text", "json"), default="text")
    handover = context_commands.add_parser("handover", help="Render a compact handover from supplied task state")
    handover.add_argument("--task", required=True)
    handover.add_argument("--status", required=True)
    handover.add_argument("--next", required=True, dest="next_action")
    handover.add_argument("--scope", default="")
    handover.add_argument("--changed", action="append", default=[])
    handover.add_argument("--tested", action="append", default=[])
    handover.add_argument("--unresolved", action="append", default=[])
    handover.add_argument("--read", action="append", default=[], dest="canonical_read")
    handover.add_argument("--decision", action="append", default=[])
    handover.add_argument("--approval-required", action="append", default=[])
    handover.add_argument("--format", choices=("text", "json"), default="text")

    requirements = sub.add_parser("requirements", help="Requirement and milestone traceability")
    requirement_commands = requirements.add_subparsers(dest="requirements_command", required=True)
    trace = requirement_commands.add_parser("trace", help="Check task, requirement, design, test and evidence links")
    trace.add_argument("--manifest", required=True, help="Path to a version 1 traceability register")
    trace.add_argument("--scope", required=True, help="Parent ID, task ID or 'all'")
    trace.add_argument("--format", choices=("text", "json"), default="text")

    data_tools = sub.add_parser("data", help="Structured data and geospatial quality checks")
    data_commands = data_tools.add_subparsers(dest="data_command", required=True)
    data_validate = data_commands.add_parser("validate", help="Validate a local feature collection")
    data_validate.add_argument("--schema", required=True)
    data_validate.add_argument("--input", required=True)
    data_validate.add_argument("--format", choices=("text", "json"), default="text")
    source_validate = data_commands.add_parser("validate-source", help="Validate a synthetic source-schema fixture")
    source_validate.add_argument("--schema", required=True)
    source_validate.add_argument("--input", required=True)
    source_validate.add_argument("--format", choices=("text", "json"), default="text")

    mobility = sub.add_parser("mobility", help="Synthetic network and mobility contract validation")
    mobility_commands = mobility.add_subparsers(dest="mobility_command", required=True)
    mobility_validate = mobility_commands.add_parser("validate", help="Validate the synthetic Phase 6A network fixtures")
    mobility_validate.add_argument("--manifest", required=True)
    mobility_validate.add_argument("--format", choices=("text", "json"), default="text")

    args = parser.parse_args(argv)
    if args.toolkit == "mobility":
        return mobility_main(["--manifest", args.manifest, "--format", args.format])
    if args.toolkit == "research":
        if args.format == "text":
            forwarded = [args.command, "--profile", args.profile, "--register", args.register]
            if hasattr(args, "output"):
                forwarded += ["--output", args.output]
            return research_main(forwarded)
        try:
            data = load(args.register)
            profile = profile_for_register(data, args.profile)
        except (RegisterError, ProfileError) as exc:
            result = AuditResult("research", args.command, {"profile": args.profile},
                [Finding("research.input.invalid", "error", str(exc), finding_id="research-input-invalid-0001")])
            print(render_json(result), end="")
            return 1
        result = audit(data, profile, args.command)
        if result.errors:
            print(render_json(result), end="")
            return 1
        if args.command == "coverage":
            result.summary["unassessed"] = [{"administrative_unit": unit, "category": category} for unit, category in gaps(data, profile)]
        elif args.command in {"matrix", "report"}:
            from pathlib import Path
            from .research import render_matrix, render_report
            output = Path(args.output)
            output.parent.mkdir(parents=True, exist_ok=True)
            content = render_matrix(data, profile) if args.command == "matrix" else render_report(data, result.warnings and [x.message for x in result.warnings] or [], profile)
            output.write_text(content, encoding="utf-8")
            result.outputs.append(str(output))
        print(render_json(result), end="")
        return 0
    if args.toolkit == "documentation":
        if args.changed_only and not args.base:
            parser.error("--changed-only requires --base")
        result, legacy_output, exit_code = run_documentation_check(args.base, args.changed_only)
        if args.format == "json":
            print(render_json(result), end="")
        else:
            if legacy_output:
                print(legacy_output, end="" if legacy_output.endswith("\n") else "\n")
            for finding in result.findings:
                if not finding.code.startswith("documentation.markdown."):
                    print(f"{finding.severity.upper()}: {finding.code} [{finding.location}]: {finding.message}")
            print("Ownership entries: " + str(result.summary.get("ownership_entries", 0)))
            print("Advisory conflict candidates: " + str(result.summary.get("conflict_candidates", 0)))
        return exit_code
    if args.toolkit == "context":
        try:
            if args.context_command == "plan":
                result = build_context_plan(args.task, args.guide, args.route, args.include_optional)
                if args.format == "json":
                    print(render_json(result), end="")
                else:
                    print("Task: " + result.summary["task"])
                    print("Route: " + result.summary["guide"] + " :: " + result.summary["route"])
                    print("Required documents:")
                    for item in result.summary["required_documents"]:
                        count = str(item["characters"]) + " characters" if item["exists"] else "MISSING"
                        print(f"  - {item['path']} ({count})")
                    print("Optional dependencies:")
                    for item in result.summary["optional_dependencies"]:
                        state = "selected" if item["selected"] else "excluded"
                        print(f"  - {item['path']} ({state})")
                    print("Excluded by default:")
                    for item in result.summary["excluded_by_default"]:
                        print("  - " + item)
                    print("Selected characters: " + str(result.summary["selected_characters"]))
                    print("Estimated tokens: not calibrated")
                    for finding in result.findings:
                        print(f"{finding.severity.upper()}: {finding.code} [{finding.location}]: {finding.message}")
                return 1 if result.errors else 0
            result = build_handover(args.task, args.status, args.next_action, args.scope,
                args.changed, args.tested, args.unresolved, args.canonical_read,
                args.decision, args.approval_required)
            if args.format == "json":
                print(render_json(result), end="")
            else:
                print(render_handover(result), end="")
            return 0
        except ContextPlanError as exc:
            parser.error(str(exc))
    if args.toolkit == "data":
        try:
            if args.data_command == "validate-source":
                result = validate_source_files(args.schema, args.input)
            else:
                result = validate_data_files(args.schema, args.input)
        except (DataQualityError, SourceValidationError) as exc:
            parser.error(str(exc))
        if args.format == "json":
            print(render_json(result), end="")
        else:
            print("Dataset: " + str(result.summary.get("dataset_id")))
            print("Features checked: " + str(result.summary.get("features", result.summary.get("features_checked", 0))))
            if "geometry_types" in result.summary:
                print("Geometry types: " + str(result.summary["geometry_types"]))
            for finding in result.findings:
                print(f"{finding.severity.upper()}: {finding.code} [{finding.location}]: {finding.message}")
            if "geometry_validation" in result.summary:
                print(result.summary["geometry_validation"])
            else:
                print("Declared CRS: " + str(result.summary.get("declared_crs")))
                print("Provenance records: " + ", ".join(result.summary.get("provenance_record_types", [])))
                print("Structural validation only; source completeness and operational state are not certified.")
        return 1 if result.errors else 0
    if args.toolkit == "requirements":
        try:
            data = load_requirements_manifest(args.manifest)
            result = trace_requirements(data, args.scope)
        except TraceabilityError as exc:
            parser.error(str(exc))
        if args.format == "json":
            print(render_json(result), end="")
        else:
            print("Scope: " + result.summary["scope"])
            print("Records checked: " + str(result.summary["records_checked"]))
            print("Status counts: " + ", ".join(f"{key}={value}" for key, value in result.summary["status_counts"].items()))
            print("Reference counts: " + ", ".join(f"{key}={value}" for key, value in result.summary["reference_counts"].items()))
            for finding in result.findings:
                print(f"{finding.severity.upper()}: {finding.code} [{finding.location}]: {finding.message}")
            print(result.summary["completion_authority"])
        return 1 if result.errors else 0
    return 2
