"""Read-only documentation integrity checks layered over existing checks."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

from .models import AuditResult, Finding

ROOT = Path(__file__).resolve().parent.parent
OWNERSHIP_FILE = ROOT / "config" / "audit" / "documentation-ownership.json"
LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)]+)\)")
FENCE = re.compile(r"^\s*(\x60{3,}|~~~+)")
VALUE = re.compile(r"(?<![A-Za-z])\d+(?:[,.]\d+)?\s*(?:%|GB|MB|TB|KB|hours?|days?|weeks?|months?|years?|px|characters?|files?|tests?)?", re.I)
NORMATIVE = re.compile(r"\b(must|shall|required|only|never|always|minimum|maximum|at least|no more than|exactly|limit|budget|keep)\b", re.I)


def _finding(code: str, severity: str, message: str, location: str, identity: str) -> Finding:
    digest = hashlib.sha256(identity.encode("utf-8")).hexdigest()[:16]
    return Finding(code, severity, message, location, f"{code}-{digest}")


def _markdown_files() -> list[Path]:
    return sorted(path for path in ROOT.rglob("*.md")
                  if ".git" not in path.parts and "node_modules" not in path.parts)


def check_ownership() -> AuditResult:
    findings: list[Finding] = []
    try:
        manifest = json.loads(OWNERSHIP_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        findings.append(_finding("documentation.ownership.manifest.invalid", "error", str(exc),
                                 "config/audit/documentation-ownership.json", "ownership-manifest"))
        return AuditResult("documentation", "ownership", {"manifest": str(OWNERSHIP_FILE.relative_to(ROOT))}, findings)

    entries = manifest.get("canonical_documents") if isinstance(manifest, dict) else None
    if not isinstance(entries, list):
        findings.append(_finding("documentation.ownership.manifest.invalid", "error",
                                 "canonical_documents must be an array.", "config/audit/documentation-ownership.json",
                                 "ownership-entries"))
        return AuditResult("documentation", "ownership", {"entries": 0}, findings)

    seen: set[str] = set()
    for index, entry in enumerate(entries, 1):
        if not isinstance(entry, dict) or not all(isinstance(entry.get(key), str) and entry[key].strip()
                                                  for key in ("canonical_path", "index_path")):
            findings.append(_finding("documentation.ownership.entry.invalid", "error",
                                     f"Entry {index} requires canonical_path and index_path.",
                                     "config/audit/documentation-ownership.json", f"entry-{index}"))
            continue
        canonical, index_path = entry["canonical_path"], entry["index_path"]
        if canonical in seen:
            findings.append(_finding("documentation.ownership.duplicate", "error",
                                     f"Canonical document is registered more than once: {canonical}.",
                                     "config/audit/documentation-ownership.json", canonical))
            continue
        seen.add(canonical)
        target, index_file = (ROOT / canonical).resolve(), (ROOT / index_path).resolve()
        if not target.is_file() or ROOT not in target.parents:
            findings.append(_finding("documentation.ownership.target.missing", "error",
                                     f"Canonical document does not exist: {canonical}.", index_path, canonical))
            continue
        if not index_file.is_file() or ROOT not in index_file.parents:
            findings.append(_finding("documentation.ownership.index.missing", "error",
                                     f"Index does not exist: {index_path}.", index_path, index_path))
            continue
        linked = False
        for match in LINK.finditer(index_file.read_text(encoding="utf-8")):
            raw = match.group(1).strip()
            destination = raw[1:raw.index(">")] if raw.startswith("<") and ">" in raw else raw.split()[0].strip("\"'")
            parts = urlsplit(destination)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            resolved = ((ROOT / unquote(parts.path).lstrip("/")) if parts.path.startswith("/")
                        else (index_file.parent / unquote(parts.path))).resolve()
            if resolved == target:
                linked = True
                break
        if not linked:
            findings.append(_finding("documentation.ownership.index.link_missing", "error",
                                     f"{index_path} does not link to canonical document {canonical}.",
                                     index_path, f"{index_path}:{canonical}"))

    return AuditResult("documentation", "ownership",
                       {"manifest": str(OWNERSHIP_FILE.relative_to(ROOT)), "entries": len(entries)}, findings,
                       {"registered_documents": len(seen)})


def check_conflict_candidates() -> AuditResult:
    """Find exact normative lines whose only textual differences are numeric values."""
    candidates: dict[str, dict[str, list[tuple[str, int, str]]]] = defaultdict(lambda: defaultdict(list))
    files = _markdown_files()
    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        in_fence, fence_char, fence_size = False, "", 0
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            continue
        for line_no, line in enumerate(lines, 1):
            fence = FENCE.match(line)
            if fence:
                marker = fence.group(1)
                if not in_fence:
                    in_fence, fence_char, fence_size = True, marker[0], len(marker)
                elif marker[0] == fence_char and len(marker) >= fence_size:
                    in_fence, fence_char, fence_size = False, "", 0
                continue
            if in_fence or len(line.strip()) < 55 or not NORMATIVE.search(line):
                continue
            if re.search(r"\\bthis file contains\\b", line, re.I):
                continue
            if re.search(r"CMR-\d{4}", line):
                continue
            values = VALUE.findall(line)
            if not values:
                continue
            normalised = VALUE.sub("<value>", line.lower())
            normalised = re.sub(r"[*_>#|\[\]()]|\s+", " ", normalised).strip()
            if len(normalised.split()) < 8:
                continue
            value_key = " | ".join(value.strip().lower() for value in values)
            candidates[normalised][value_key].append((relative, line_no, line.strip()))

    findings: list[Finding] = []
    for normalised, value_groups in sorted(candidates.items()):
        locations = [item for group in value_groups.values() for item in group]
        if len(value_groups) < 2 or len({item[0] for item in locations}) < 2:
            continue
        locations.sort()
        refs = "; ".join(f"{path}:{line}" for path, line, _ in locations)
        values = ", ".join(sorted(value_groups))
        findings.append(_finding(
            "documentation.conflict.candidate", "warning",
            f"Matching normative wording contains different numeric values ({values}). Review: " +
            " | ".join(f"{path}:{line} {text}" for path, line, text in locations[:4]),
            refs, normalised,
        ))

    return AuditResult("documentation", "conflicts",
                       {"files_scanned": len(files), "method": "exact normative-line comparison"},
                       findings, {"candidates": len(findings)})


def check_markdown(base: str | None = None, changed_only: bool = False) -> tuple[AuditResult, str, int]:
    command = [sys.executable, str(ROOT / "scripts" / "check_docs.py")]
    if changed_only:
        if not base:
            raise ValueError("--changed-only requires --base")
        command += ["--changed-only", "--base", base]
    else:
        command.append("--all")
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    findings: list[Finding] = []
    annotation = re.compile(r"^::(error|warning) file=([^,]+),line=(\d+)::(.*)$")
    for line in result.stdout.splitlines():
        match = annotation.match(line)
        if not match:
            continue
        severity, path, line_no, message = match.groups()
        code = "documentation.markdown.error" if severity == "error" else "documentation.markdown.warning"
        findings.append(_finding(code, severity, message, f"{path}:{line_no}", f"{path}:{line_no}:{message}"))
    summary = {}
    for key, pattern in {
        "markdown_files_checked": r"Markdown files checked: (\d+)",
        "task_definitions_found": r"Task definitions found: (\d+)",
        "errors": r"Errors: (\d+)",
        "warnings": r"Warnings: (\d+)",
    }.items():
        match = re.search(pattern, result.stdout)
        if match:
            summary[key] = int(match.group(1))
    audit = AuditResult("documentation", "markdown", {"mode": "changed" if changed_only else "all"},
                        findings, summary)
    return audit, result.stdout + result.stderr, result.returncode


def run_documentation_check(base: str | None = None, changed_only: bool = False) -> tuple[AuditResult, str, int]:
    markdown, legacy_output, legacy_code = check_markdown(base, changed_only)
    ownership = check_ownership()
    conflicts = check_conflict_candidates()
    findings = markdown.findings + ownership.findings + conflicts.findings
    summary = {
        **markdown.summary,
        "ownership_entries": ownership.summary.get("registered_documents", 0),
        "conflict_candidates": conflicts.summary.get("candidates", 0),
    }
    result = AuditResult("documentation", "check",
                         {"markdown_mode": "changed" if changed_only else "all",
                          "ownership_mode": "full", "conflict_mode": "full"},
                         findings, summary)
    return result, legacy_output, 1 if legacy_code or result.errors else 0
