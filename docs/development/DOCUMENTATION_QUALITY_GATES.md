# Documentation Quality Gates

## Purpose

The documentation quality checker protects CMR's selective-loading structure and catches avoidable documentation errors before they reach `main`.

The checker is dependency-free and uses Python's standard library. Run it locally:

```bash
python scripts/check_docs.py --changed-only --base origin/main
python scripts/check_docs.py --all
python -m cmr_audit documentation check --all
python -m cmr_audit documentation check --all --format json
```

The first command checks Markdown files changed against the selected base. The second runs a repository-wide audit.

## Shared audit CLI

The shared entry point exposes the existing checker without reimplementing its Markdown rules:

```bash
python -m cmr_audit documentation check --all
python -m cmr_audit documentation check --changed-only --base origin/main
python -m cmr_audit documentation check --all --format json
```

The legacy `scripts/check_docs.py` remains the canonical implementation for local links, anchors, task IDs and context budgets. The shared CLI invokes it and translates its annotations into the common finding format. The ownership registry at `config/audit/documentation-ownership.json` lists only documents with an explicit repository-index obligation. The checker verifies that each registered canonical file exists and is linked from its declared index.

The cross-document scan reports advisory candidates only. It compares exact normative lines after replacing numeric values and flags matching wording with different values. It does not infer semantic equivalence, decide which value is correct or edit documents. Every candidate includes file and line references for human review. Absence of a candidate does not prove that the documentation has no contradictions.

## Automated checks

| Check | Pull request behaviour |
|---|---|
| Relative Markdown links | Errors for missing local files |
| Markdown heading anchors | Errors for missing local heading anchors |
| Duplicate heading text | Warning, because repeated headings can be intentional |
| Milestone task definitions | Errors for duplicate, missing, unexpected or non-unique IDs |
| Context budgets | Errors when changed entry-point documents exceed their character budget |
| Oversized specifications | Warning above 25,000 characters |
| Repeated parent-milestone boilerplate | Warning when present in changed Markdown |

The milestone register is checked globally on every run. It must contain exactly 1,000 unique task definitions, from `CMR-0001` through `CMR-1000`.

## Context budgets

The checker currently enforces these maximum sizes:

| Document | Maximum |
|---|---:|
| `CLAUDE.md` | 6,000 characters |
| Task guide entry point | 3,000 characters |
| `docs/README.md` | 12,000 characters |
| Detailed milestone register index | 4,000 characters |

These are guardrails for entry-point documents, not targets for every specification. The 3,000-character task-guide budget reflects the compact router and should remain in place while it fulfils that role. Reassess the budget only when its routing responsibilities materially change. Child specifications should be split when that improves task-specific loading without fragmenting coherent requirements.

## GitHub Actions

The Documentation Quality workflow runs automatically for Markdown and checker changes in pull requests targeting `main`, and for matching changes pushed to `main`.

Pull requests validate changed Markdown files and the complete milestone task-ID register. Pull requests changing 20 or more files also run the full repository audit, so broad restructurings verify repository-wide links, anchors, task IDs and context budgets before merge. Smaller changes avoid being blocked by unrelated legacy documentation debt.

Use the workflow's manual dispatch to run the full repository audit at any time. Full-audit warnings and failures should be reviewed and fixed in focused changes. Do not weaken a check merely to hide an existing issue.

## Scope and limitations

- Local file links and Markdown heading anchors are checked. External URLs are not fetched, so link availability, provider status and source accuracy still need separate review.
- Duplicate headings are warnings, not automatic failures.
- Character counts are proxies for context size. They are not exact tokenizer measurements.
- The checker does not decide whether requirements are correct, legally valid, safe or approved.
- A passing check does not grant implementation, data acquisition, provider contact, integration, deployment, pilot or release permission.
- Update the expected task count and budgets deliberately when the canonical project structure changes.
