"""Read-only Claude task context planning and handover helpers."""
from __future__ import annotations
import hashlib
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from .models import AuditResult, Finding

ROOT = Path(__file__).resolve().parent.parent
CLAUDE_INSTRUCTIONS = "CLAUDE.md"
TASK_GUIDE_INDEX = "docs/development/task-guides/README.md"
GUIDE_DIRECTORY = "docs/development/task-guides"
LINK = re.compile(r"\[([^\]]+)\]\((<[^>]+>|[^)]+)\)")
TABLE_SEPARATOR = re.compile(r"^\s*\|?\s*:?-{3,}")
FENCE = re.compile(r"^\s*(?:\x60{3,}|~{3,})")

class ContextPlanError(ValueError):
    """Raised when a requested route cannot be resolved safely."""

def _finding(code: str, severity: str, message: str, location: str, identity: str) -> Finding:
    digest = hashlib.sha256(identity.encode("utf-8")).hexdigest()[:16]
    return Finding(code, severity, message, location, f"{code}-{digest}")

def _normalise(value: str) -> str:
    value = value.replace(chr(96), "")
    value = re.sub(r"[*_]", "", value)
    return " ".join(value.casefold().split())

def _local_links(cell: str, guide_path: Path) -> list[dict[str, str]]:
    links: list[dict[str, str]] = []
    for label, raw in LINK.findall(cell):
        destination = raw.strip()
        if destination.startswith("<") and destination.endswith(">"):
            destination = destination[1:-1]
        parts = urlsplit(destination)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        target = (guide_path.parent / unquote(parts.path)).resolve()
        if ROOT not in target.parents and target != ROOT:
            raise ContextPlanError(f"Route link escapes the repository: {destination}")
        relative = target.relative_to(ROOT).as_posix()
        if relative.lower().endswith(".md"):
            links.append({"path": relative, "label": label.strip()})
    return links

def _read_route(guide: Path, route: str) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    lines = guide.read_text(encoding="utf-8").splitlines()
    headers: list[str] | None = None
    selected: list[str] | None = None
    in_fence = False
    for line in lines:
        fence = FENCE.match(line)
        if fence:
            in_fence = not in_fence
            continue
        if in_fence or not line.strip().startswith("|"):
            continue
        cells = [part.strip() for part in line.strip().strip("|").split("|")]
        if headers is None:
            lowered = [_normalise(cell) for cell in cells]
            if lowered[:3] == ["task", "start with", "add when needed"]:
                headers = lowered
            continue
        if len(cells) < 3 or TABLE_SEPARATOR.match(line):
            continue
        if _normalise(cells[0]) == _normalise(route):
            selected = cells
            break
    if headers is None:
        raise ContextPlanError(f"{guide.relative_to(ROOT)} has no supported Task / Start with / Add when needed table.")
    if selected is None:
        available = []
        for line in lines:
            if line.strip().startswith("|"):
                cells = [part.strip() for part in line.strip().strip("|").split("|")]
                if len(cells) >= 3 and _normalise(cells[0]) not in {"task", "------"} and not TABLE_SEPARATOR.match(line):
                    available.append(cells[0])
        raise ContextPlanError("Route does not exactly match a task row. Available routes: " + "; ".join(available))
    return _local_links(selected[1], guide), _local_links(selected[2], guide)

def build_context_plan(task: str, guide_name: str, route: str,
                       include_optional: list[str] | None = None) -> AuditResult:
    if not task.strip() or not route.strip():
        raise ContextPlanError("Task and route must be non-empty.")
    if Path(guide_name).name != guide_name or not guide_name.endswith(".md"):
        raise ContextPlanError("Guide must be a filename inside the canonical task-guides directory.")
    guide = (ROOT / GUIDE_DIRECTORY / guide_name).resolve()
    if ROOT not in guide.parents or not guide.is_file():
        raise ContextPlanError(f"Task guide does not exist: {GUIDE_DIRECTORY}/{guide_name}")
    required_links, optional_links = _read_route(guide, route)
    def unique_links(items):
        seen = set()
        unique = []
        duplicates = []
        for item in items:
            if item["path"] in seen:
                duplicates.append(item["path"])
                continue
            seen.add(item["path"])
            unique.append(item)
        return unique, duplicates
    required_links, duplicate_required = unique_links(required_links)
    optional_links, duplicate_optional = unique_links(optional_links)
    optional_by_path = {item["path"]: item for item in optional_links}
    selected_optional = include_optional or []
    unknown = sorted(set(selected_optional) - set(optional_by_path))
    if unknown:
        raise ContextPlanError("Optional paths must be linked by the selected route: " + ", ".join(unknown))
    required = [
        {"path": CLAUDE_INSTRUCTIONS, "reason": "Repository-wide instructions and mandatory boundaries."},
        {"path": TASK_GUIDE_INDEX, "reason": "Canonical task-guide routing index."},
        {"path": (Path(GUIDE_DIRECTORY) / guide_name).as_posix(), "reason": "Selected focused task guide."},
    ]
    required.extend({"path": item["path"], "reason": f"Start with: {item['label']}."} for item in required_links)
    required_by_path = {}
    duplicate_paths = list(duplicate_required + duplicate_optional)
    for item in required:
        if item["path"] in required_by_path:
            duplicate_paths.append(item["path"])
        else:
            required_by_path[item["path"]] = item
    required = list(required_by_path.values())
    optional = [
        {"path": item["path"], "reason": f"Add when needed: {item['label']}.", "selected": item["path"] in selected_optional}
        for item in optional_links
    ]
    documents = []
    total_chars = 0
    findings: list[Finding] = []
    for item in required:
        path = ROOT / item["path"]
        if not path.is_file():
            findings.append(_finding("context.required_document.missing", "error",
                                     f"Required context document is missing: {item['path']}.",
                                     item["path"], item["path"]))
            documents.append({**item, "exists": False, "characters": None})
            continue
        size = len(path.read_text(encoding="utf-8"))
        total_chars += size
        documents.append({**item, "exists": True, "characters": size})
    selected_optional_docs = []
    required_paths = {item["path"] for item in required}
    for item in optional:
        if not item["selected"]:
            continue
        if item["path"] in required_paths:
            duplicate_paths.append(item["path"])
            continue
        path = ROOT / item["path"]
        if not path.is_file():
            findings.append(_finding("context.optional_document.missing", "warning",
                                     f"Selected optional document is missing: {item['path']}.",
                                     item["path"], item["path"]))
            selected_optional_docs.append({**item, "exists": False, "characters": None})
            continue
        size = len(path.read_text(encoding="utf-8"))
        total_chars += size
        selected_optional_docs.append({**item, "exists": True, "characters": size})
    summary = {
        "task": task.strip(),
        "route_selection": "explicit",
        "classification_confidence": "Explicit guide and route selection by the user; no automatic task classification.",
        "suggested_commands": [],
        "suggested_commands_note": "No task-specific command is inferred. Use commands defined by the selected canonical specification.",
        "expected_outputs": ["A context manifest in the selected output format. No repository files are changed."],
        "guide": (Path(GUIDE_DIRECTORY) / guide_name).as_posix(),
        "route": route.strip(),
        "required_documents": documents,
        "optional_dependencies": optional,
        "selected_optional_documents": selected_optional_docs,
        "duplicate_paths_removed": sorted(set(duplicate_paths)),
        "excluded_by_default": [
            "Other task guides.",
            "Optional dependencies not explicitly selected.",
            "The repository-wide documentation index and unrelated specifications.",
            "Municipal inventories, milestone group files and other bulk reference collections.",
            "All toolkit manuals not required by the selected route.",
        ],
        "selected_document_count": len([item for item in documents if item["exists"]]) +
                                   len([item for item in selected_optional_docs if item["exists"]]),
        "selected_characters": total_chars,
        "character_count_method": "Python len() over UTF-8-decoded Unicode text; this is a character count, not a token count.",
        "estimated_tokens": None,
        "token_estimation_status": "Not calibrated against observed Claude Code usage.",
        "missing_information": sorted({finding.location for finding in findings}),
        "read_only": True,
    }
    return AuditResult("context", "plan", {"task": task.strip(), "guide": guide_name, "route": route.strip()},
                       findings, summary)

def build_handover(task: str, status: str, next_action: str, scope: str = "",
                   changed: list[str] | None = None, tested: list[str] | None = None,
                   unresolved: list[str] | None = None,
                   read: list[str] | None = None,
                   decisions: list[str] | None = None,
                   approvals: list[str] | None = None) -> AuditResult:
    if not task.strip() or not status.strip() or not next_action.strip():
        raise ContextPlanError("Task, status and next action must be non-empty.")
    summary = {
        "task": task.strip(),
        "status": status.strip(),
        "approved_scope": scope.strip(),
        "changed_files": changed or [],
        "validation_evidence": tested or [],
        "unresolved_items": unresolved or [],
        "canonical_documents_read": read or [],
        "decisions_and_authority": decisions or [],
        "owner_approval_required": approvals or [],
        "next_action": next_action.strip(),
        "authority_note": "A handover is a summary, not proof that changes exist, tests passed or approvals were granted.",
    }
    return AuditResult("context", "handover", {"read_only": True}, [], summary)

def render_handover(result: AuditResult) -> str:
    data = result.summary
    lines = [
        "# Claude Code Handover", "",
        f"## Task\n{data['task']}", "",
        f"## Status\n{data['status']}", "",
        f"## Approved scope\n{data['approved_scope'] or 'Not supplied.'}", "",
        "## Changed files",
    ]
    lines.extend(f"- {item}" for item in data["changed_files"] or ["None supplied."])
    lines.extend(["", "## Validation evidence"])
    lines.extend(f"- {item}" for item in data["validation_evidence"] or ["None supplied."])
    lines.extend(["", "## Canonical documents read"])
    lines.extend(f"- {item}" for item in data["canonical_documents_read"] or ["None supplied."])
    lines.extend(["", "## Decisions and authority"])
    lines.extend(f"- {item}" for item in data["decisions_and_authority"] or ["None supplied."])
    lines.extend(["", "## Unresolved items"])
    lines.extend(f"- {item}" for item in data["unresolved_items"] or ["None supplied."])
    lines.extend(["", "## Owner approval required"])
    lines.extend(f"- {item}" for item in data["owner_approval_required"] or ["None supplied."])
    lines.extend(["", f"## Next action\n{data['next_action']}", "",
                  f"> {data['authority_note']}", ""])
    return "\n".join(lines)
