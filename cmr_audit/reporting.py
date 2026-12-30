"""Shared text and JSON rendering."""
import json
from .models import AuditResult

def render_json(result: AuditResult) -> str:
    return json.dumps(result.to_dict(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"

def render_findings(result: AuditResult) -> str:
    lines = []
    for finding in result.findings:
        prefix = finding.severity.upper()
        location = f" [{finding.location}]" if finding.location else ""
        lines.append(f"{prefix}: {finding.code}{location}: {finding.message}")
    return "\n".join(lines)
