#!/usr/bin/env python3
"""Dependency-free CMR Markdown and documentation quality checks."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
TASK_DIR = ROOT / "docs" / "planning" / "milestones"
EXPECTED_TASK_COUNT = 1000
CONTEXT_BUDGETS = {
    "CLAUDE.md": 6000,
    "docs/development/task-guides/README.md": 11000,
    "docs/README.md": 12000,
    "docs/DETAILED_MILESTONE_REGISTER.md": 4000,
}
MAX_SPEC_CHARS = 25000

INLINE_LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)]+)\)")
REFERENCE_DEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s*(\S+)", re.MULTILINE)
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
TASK_ROW = re.compile(r"^\|\s*(CMR-\d{4})\s*\|", re.MULTILINE)
CODE_FENCE = re.compile(r"^\s*(\x60{3,}|~~~+)")


class Reporter:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, path: str, line: int, message: str) -> None:
        item = f"{path}:{line}: {message}"
        self.errors.append(item)
        print(f"::error file={path},line={line}::{message}")

    def warning(self, path: str, line: int, message: str) -> None:
        item = f"{path}:{line}: {message}"
        self.warnings.append(item)
        print(f"::warning file={path},line={line}::{message}")


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def markdown_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.md")
        if ".git" not in p.parts and "node_modules" not in p.parts
    )


def changed_markdown(base: str) -> list[Path]:
    result = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=ACMR", f"{base}...HEAD"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    )
    paths = []
    for name in result.stdout.splitlines():
        path = ROOT / name
        if path.suffix.lower() == ".md" and path.is_file():
            paths.append(path)
    return sorted(set(paths))


def strip_code_fences(content: str) -> str:
    output = []
    fence_char = None
    fence_size = 0
    for line in content.splitlines():
        match = CODE_FENCE.match(line)
        if match:
            marker = match.group(1)
            char = marker[0]
            if fence_char is None:
                fence_char, fence_size = char, len(marker)
            elif char == fence_char and len(marker) >= fence_size:
                fence_char, fence_size = None, 0
            output.append("")
        elif fence_char is None:
            output.append(line)
        else:
            output.append("")
    return "\n".join(output)


def heading_slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\x60([^\x60]*)\x60", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("&amp;", "and").replace("&", "and")
    chars = []
    for char in text.lower():
        category = unicodedata.category(char)
        if char.isspace():
            chars.append("-")
        elif char == "-" or category[0] in {"L", "N"}:
            chars.append(char)
    slug = re.sub(r"-+", "-", "".join(chars)).strip("-")
    return slug


def headings_and_anchors(content: str) -> tuple[set[str], dict[str, int], list[tuple[int, str]]]:
    clean = strip_code_fences(content)
    anchors: set[str] = set()
    counts: dict[str, int] = defaultdict(int)
    duplicates: list[tuple[int, str]] = []
    for line_no, line in enumerate(clean.splitlines(), 1):
        match = HEADING.match(line)
        if not match:
            continue
        base = heading_slug(match.group(2))
        if not base:
            continue
        count = counts[base]
        slug = base if count == 0 else f"{base}-{count}"
        counts[base] += 1
        if count:
            duplicates.append((line_no, match.group(2)))
        anchors.add(slug)
    for match in re.finditer(r'<(?:a|span)\s+[^>]*(?:id|name)="([^"]+)"', clean, re.IGNORECASE):
        anchors.add(match.group(1))
    return anchors, dict(counts), duplicates


def parse_destination(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("<") and ">" in raw:
        return raw[1:raw.index(">")]
    return raw.split()[0].strip("\"'")


def check_local_link(source: Path, line_no: int, destination: str,
                     all_files: set[Path], anchor_cache: dict[Path, set[str]],
                     reporter: Reporter) -> None:
    destination = destination.strip()
    if not destination or destination.startswith("#"):
        target = source
        fragment = destination[1:] if destination.startswith("#") else ""
    else:
        parts = urlsplit(destination)
        if parts.scheme or parts.netloc:
            return
        if destination.startswith("//"):
            return
        raw_path = unquote(parts.path)
        fragment = unquote(parts.fragment)
        target = (ROOT / raw_path.lstrip("/")) if raw_path.startswith("/") else (source.parent / raw_path)
        target = target.resolve()

    if target.is_dir():
        candidates = [target / "README.md", target / "index.md"]
        target = next((p for p in candidates if p in all_files), candidates[0])

    if target.suffix == "" and not target.exists():
        target = target.with_suffix(".md")

    if not target.exists() or (target.is_file() and target.suffix.lower() == ".md" and target not in all_files):
        reporter.error(relative(source), line_no, f"Broken local link: {destination}")
        return

    if fragment and target.suffix.lower() == ".md" and target in all_files:
        if target not in anchor_cache:
            content = target.read_text(encoding="utf-8")
            anchor_cache[target] = headings_and_anchors(content)[0]
        if fragment not in anchor_cache[target]:
            reporter.error(relative(source), line_no,
                           f"Missing anchor '#{fragment}' in {relative(target)}")


def check_markdown(path: Path, all_files: set[Path], reporter: Reporter,
                   anchor_cache: dict[Path, set[str]]) -> None:
    content = path.read_text(encoding="utf-8")
    clean = strip_code_fences(content)

    anchors, counts, duplicates = headings_and_anchors(content)
    for line_no, heading in duplicates:
        reporter.warning(relative(path), line_no, f"Repeated heading text: {heading}")

    for base, count in counts.items():
        if count > 1:
            reporter.warning(relative(path), 1, f"Heading anchor '{base}' occurs {count} times; GitHub adds numeric suffixes.")

    for match in INLINE_LINK.finditer(clean):
        line_no = clean.count("\n", 0, match.start()) + 1
        check_local_link(path, line_no, parse_destination(match.group(1)),
                         all_files, anchor_cache, reporter)

    for match in REFERENCE_DEF.finditer(clean):
        line_no = clean.count("\n", 0, match.start()) + 1
        check_local_link(path, line_no, parse_destination(match.group(2)),
                         all_files, anchor_cache, reporter)

    budget = CONTEXT_BUDGETS.get(relative(path))
    if budget is not None and len(content) > budget:
        reporter.error(relative(path), 1,
                       f"Context budget exceeded: {len(content)} characters, limit {budget}.")

    if len(content) > MAX_SPEC_CHARS:
        reporter.warning(relative(path), 1,
                         f"Large Markdown file: {len(content)} characters. Consider a focused index and child specifications.")

    for match in re.finditer(r"\bthis parent milestone\b", clean, re.IGNORECASE):
        line_no = clean.count("\n", 0, match.start()) + 1
        reporter.warning(relative(path), line_no,
                         "Repeated parent-milestone boilerplate; use the parent index for shared context.")


def check_task_register(reporter: Reporter) -> None:
    files = sorted(TASK_DIR.glob("*-parents-*.md"))
    definitions: dict[str, list[tuple[Path, int]]] = defaultdict(list)

    for path in files:
        content = path.read_text(encoding="utf-8")
        for match in TASK_ROW.finditer(content):
            task_id = match.group(1)
            line_no = content.count("\n", 0, match.start()) + 1
            definitions[task_id].append((path, line_no))

    for task_id, occurrences in sorted(definitions.items()):
        if len(occurrences) > 1:
            for path, line_no in occurrences[1:]:
                reporter.error(relative(path), line_no,
                               f"Duplicate task definition: {task_id}")

    expected = [f"CMR-{number:04d}" for number in range(1, EXPECTED_TASK_COUNT + 1)]
    actual = sorted(definitions)
    missing = sorted(set(expected) - set(actual))
    unexpected = sorted(set(actual) - set(expected))
    if missing:
        reporter.error("docs/planning/milestones", 1,
                       f"Missing task IDs ({len(missing)}): {', '.join(missing[:12])}")
    if unexpected:
        reporter.error("docs/planning/milestones", 1,
                       f"Unexpected task IDs ({len(unexpected)}): {', '.join(unexpected[:12])}")
    if len(actual) != EXPECTED_TASK_COUNT:
        reporter.error("docs/planning/milestones", 1,
                       f"Expected {EXPECTED_TASK_COUNT} unique task IDs, found {len(actual)}.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="Check every Markdown file.")
    parser.add_argument("--changed-only", action="store_true", help="Check Markdown files changed from --base.")
    parser.add_argument("--base", help="Git ref used with --changed-only.")
    args = parser.parse_args()

    if args.changed_only and not args.base:
        parser.error("--changed-only requires --base")
    if args.all and args.changed_only:
        parser.error("Choose either --all or --changed-only")

    files = markdown_files() if args.all or not args.changed_only else changed_markdown(args.base)
    all_files = set(markdown_files())
    reporter = Reporter()
    anchor_cache: dict[Path, set[str]] = {}

    for path in files:
        check_markdown(path, all_files, reporter, anchor_cache)

    check_task_register(reporter)

    task_total = sum(
        1 for path in sorted(TASK_DIR.glob("*-parents-*.md"))
        for _ in TASK_ROW.finditer(path.read_text(encoding="utf-8"))
    )
    print()
    print(f"Markdown files checked: {len(files)}")
    print(f"Task definitions found: {task_total}")
    print(f"Errors: {len(reporter.errors)}")
    print(f"Warnings: {len(reporter.warnings)}")
    if reporter.errors:
        print("\nErrors:")
        for item in reporter.errors:
            print(f"- {item}")
        return 1
    print("Documentation quality checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
