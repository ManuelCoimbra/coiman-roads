# Claude Context and Workflow Toolkit

**Status:** Phase 3 implementation guide.
**Scope:** Read-only context plans and compact handovers for supervised Claude Code work.
**Owner:** cmr_audit/context.py.

## Purpose

The toolkit consumes the existing task-guide index and one selected task-guide row. It resolves linked canonical documents, separates optional dependencies, checks file availability and reports the selected character count.

It does not create a second task router. The user selects the focused guide and copies the exact task-row label from that guide. The planner validates that route and builds the context manifest.

## Context plan

Run from the repository root:

    python -m cmr_audit context plan --task "Compare AML public amenity coverage" --guide data-and-research.md --route "AML municipal source comparison and amenity coverage"

The guide must be a filename in docs/development/task-guides/. The route must exactly match a row in that guide's Task column.

The planner always includes:
1. CLAUDE.md.
2. docs/development/task-guides/README.md.
3. The selected task guide.
4. The single canonical Markdown link in that route's Start with cell.

Each task-guide row must contain exactly one canonical link in Start with. Put alternatives and supporting specifications in Add when needed, and split distinct tasks into separate rows. The planner loads every Start with link, so multiple links would force unrelated documents into the required context.

Links in Add when needed remain optional. Add one only when the task crosses that dependency:

    python -m cmr_audit context plan --task "Compare AML municipality coverage" --guide data-and-research.md --route "AML municipal source comparison and amenity coverage" --include-optional docs/data/portugal/aml-municipal-source-inventory.md

Use --format json for machine-readable output. Required missing files are errors. Selected optional missing files are warnings. Unselected optional files are not read.

## Report fields

The plan reports:
- Task, explicitly selected guide and exact route, with explicit selection confidence.
- Required documents with reasons, existence and character counts.
- Optional dependencies and whether each was selected.
- Excluded context categories.
- Suggested commands, expected outputs and missing required information.
- Selected document count and total characters.
- Character-count method and an uncalibrated token estimate field.

Character counts use Python's Unicode string length after UTF-8 decoding. They are not token counts. Token estimates remain null until measured against representative Claude Code usage. Do not infer savings from character counts alone.

The planner reads repository files only. It does not inject context, change Claude instructions, alter model or effort settings, access the network, write files or approve work.

## Compact handover

Generate a Markdown handover from explicit task state:

    python -m cmr_audit context handover --task "Implement context planner" --status "Review ready" --next "Inspect CI and review the pull request" --scope "Phase 3 approved implementation only" --changed cmr_audit/context.py --tested "python -m unittest discover -s tests -p test_context_planner.py"

Repeat --changed, --tested, --unresolved, --read, --decision and --approval-required for multiple entries. These capture changed files, validation evidence, unresolved issues, canonical documents read, decisions and their authority, and pending owner approvals. The command writes the handover to standard output only. It does not verify claims supplied by the caller.

## Safety and limitations

- The user selects the existing task-guide route. The planner does not guess the task category.
- The planner does not parse optional prose into dependencies. It uses local Markdown links in the selected row.
- The planner includes the single canonical document linked in Start with. Optional dependencies remain excluded unless selected.
- Character counts include full file contents and do not account for Claude Code system prompts, caching, tokenizer differences or tool context.
- No automatic context injection, external model/API calls, telemetry, repository-wide loading, approvals, merges or releases.
- No document is modified. Output is a report only.

## Acceptance criteria

- Existing task-guide files remain the canonical routing source.
- Every task row in every focused guide contains exactly one Markdown link in Start with.
- Only an explicitly selected guide and exact task row are accepted.
- Required documents resolve from safe repository-relative links.
- Optional documents remain excluded unless explicitly selected.
- Missing required files produce errors; missing selected optional files produce warnings.
- Character counts and exclusions are deterministic.
- Token estimates remain unavailable until calibrated.
- Handover output preserves supplied status, scope, files, evidence, canonical documents read, decisions and authority, unresolved items, pending approvals and next action without claiming verification.
- Standard library only, read-only by default and covered by synthetic tests.
