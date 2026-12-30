# Audit Toolkit Phase 0: Compatibility Baseline

**Status: Baseline recorded.** This document captures the current implementation before shared-core changes. It does not authorise the Phase 1 refactor.

## Purpose

Preserve observable behaviour while the AML-specific research toolkit moves behind the shared audit framework. Use the regression tests in `tests/test_research_audit.py` as the executable compatibility record. Update this document only when a reviewed change intentionally changes the contract.

## Current implementation map

| Concern | Current owner | Responsibility | Phase 1 treatment |
|---|---|---|---|
| Research validation and report logic | `scripts/research_audit.py` | AML constants, JSON loading, validation, coverage, Markdown rendering and CLI dispatch | Extract behind shared core while retaining a compatibility entry point |
| Source validation command | `scripts/validate_sources.py` | Maps to `validate` | Preserve wrapper and arguments until parity is proven |
| Coverage command | `scripts/check_coverage.py` | Maps to `coverage` | Preserve wrapper and output |
| Matrix command | `scripts/generate_matrix.py` | Maps to `matrix` | Preserve wrapper and output |
| Audit report command | `scripts/generate_audit_report.py` | Maps to `report` | Preserve wrapper and output |
| AML scope and schema example | `data/research/aml-register.template.json` | 18 municipalities, 11 categories, empty source and assessment arrays | Preserve semantics; later move scope into a versioned AML profile |
| Research unit tests | `tests/test_research_audit.py` | Validator, evidence, coverage and matrix behaviour | Retain and expand as migration regression tests |
| Markdown integrity | `scripts/check_docs.py` | Links, anchors, milestone task IDs and selected context checks | Remain the single implementation owner; expose through shared CLI later without duplication |
| Research usage and evidence rules | `docs/development/RESEARCH_AUDIT_TOOLKIT.md` | User-facing commands, register fields, evidence meanings and boundaries | Keep as the focused research guide |
| Shared architecture and phase order | `docs/development/SHARED_AUDIT_TOOLKIT_ARCHITECTURE_AND_DELIVERY_PLAN.md` | Shared module ownership, interfaces, gates and acceptance criteria | Canonical architecture owner |
| Audit task routing | `docs/development/task-guides/audit-tooling.md` | Selective document loading | Route Phase 0 and Phase 1 tasks here |
| CI integration | `.github/workflows/docs-quality.yml` | Changed Markdown checks, research tests and empty-template validation | Preserve current checks; add shared-core checks only with the relevant implementation |

## Existing command contract

Run commands from the repository root. All four wrappers require `--register`. Matrix and report also require `--output`.

| Command | Required arguments | Successful observable result |
|---|---|---|
| `python scripts/validate_sources.py` | `--register PATH` | Prints warnings and errors, then a source/assessment/error/warning summary. Returns 0 when there are no errors, including when warnings exist. |
| `python scripts/check_coverage.py` | `--register PATH` | Prints each unassessed municipality/category pair and the total. The empty AML template reports 198 / 198. |
| `python scripts/generate_matrix.py` | `--register PATH --output PATH` | Writes a draft Markdown matrix. Unassessed cells are labelled `Not assessed`. |
| `python scripts/generate_audit_report.py` | `--register PATH --output PATH` | Writes a Markdown report with source count, assessment count, category evidence counts, unassessed pairs and metadata warnings. |

### Exit and failure behaviour

- Valid register and successful command: exit code 0.
- Missing register, invalid JSON or structurally invalid register: non-zero exit code.
- Derived commands refuse to write output when register validation reports errors.
- Invalid JSON is reported as an error without a Python traceback.
- Validation warnings do not currently make the validation command fail.
- Output files are draft outputs. They do not replace canonical research documentation.

### Empty AML template baseline

The current template defines:
- 18 ordered municipalities.
- 11 ordered category identifiers.
- 198 municipality/category pairs.
- No source records.
- No assessments.

Expected outcomes:
- Validation summary: 0 sources, 0 assessments, 0 errors and 0 warnings.
- Coverage: 198 unassessed pairs.
- Matrix: every municipality/category cell says `Not assessed`.
- Report: 0 / 198 assessments and 198 unassessed pairs.

An unassessed pair is not evidence of absence. Evidence codes retain their existing meanings: R, S, P, H and the standalone `-` code.

## Regression coverage

The test suite retains the seven existing validator and rendering tests and adds six command-line tests. The command-line tests execute the public wrapper scripts as subprocesses.

The added checks cover:
1. Empty-template validation summary and exit code.
2. Coverage output and the 198-pair total.
3. Matrix output path and draft content.
4. Report output path and assessment totals.
5. Invalid JSON error handling without a traceback.
6. Refusal to generate derived output from an invalid register.

Run the suite:

```bash
python -m unittest discover -s tests -p "test_research_audit.py" -v
```

The existing workflow already runs this test command and validates the empty template. No workflow change is required for these tests.

## Migration risks and constraints

| Risk | Required control |
|---|---|
| AML scope is hardcoded in Python | Move scope to a versioned profile only after profile-loading tests prove the same 18 × 11 coverage. |
| Wrapper scripts are used by existing documentation and workflows | Keep all four wrappers until command parity is demonstrated and separately reviewed. |
| Evidence semantics could change during schema extraction | Preserve R, S, P, H and `-`; preserve the rule that missing assessments remain unassessed. |
| Source metadata and evidence could be conflated | Keep source records, assessments and validation findings as separate concepts. |
| Warnings could become errors or disappear | Capture current warning and exit-code behaviour before proposing intentional changes. |
| Draft output could overwrite canonical research | Preserve explicit output paths and read-only source behaviour. |
| Documentation checks could be duplicated in the new package | Keep `scripts/check_docs.py` as the sole checker implementation. |
| A passing structural check could be mistaken for factual approval | Reports must continue to distinguish structural validity from source authority, freshness, reuse rights and operational truth. |

### Known limitations to retain visibly

- The research engine is AML-specific and assumes exactly 18 municipalities and 11 categories.
- The register schema is version 1 and has no general region-profile mechanism.
- The current CLI emits human-readable output only. A stable JSON output contract is not yet implemented.
- The current implementation does not discover sources, fetch URLs, download data or contact providers.
- Existing narrative research has not been migrated into structured source and assessment records.
- Structural validation does not establish factual accuracy, source authority, licence permission, freshness or operational status.

These limitations are migration inputs, not reasons to broaden Phase 0.

## Phase 0 completion criteria

- [x] Existing script, test, documentation and CI ownership mapped.
- [x] Current wrapper arguments and observable behaviour recorded.
- [x] Regression tests exercise all four wrappers.
- [x] Empty AML template behaviour captured.
- [x] Migration risks and non-goals recorded.
- [ ] CI passes on the Phase 0 pull request.
- [ ] Changes reviewed and merged.

Phase 1 may begin only after the baseline PR is reviewed and merged. Phase 1 must add parity tests before changing implementation ownership.
