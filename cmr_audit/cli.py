"""Shared command-line entry point for CMR audit toolkits."""
import argparse
import sys
from . import __version__
from .profiles import ProfileError, profile_for_register
from .research import RegisterError, audit, gaps, load, main as research_main
from .reporting import render_json
from .models import AuditResult, Finding

def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m cmr_audit", description="CMR shared audit toolkit")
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
    args = parser.parse_args(argv)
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
            result = AuditResult(
                "research", args.command, {"profile": args.profile},
                [Finding("research.input.invalid", "error", str(exc), finding_id="research-input-invalid-0001")],
            )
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
    return 2
