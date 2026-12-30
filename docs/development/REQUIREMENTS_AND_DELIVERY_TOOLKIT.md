# Requirements and Delivery Toolkit

**Status:** Phase 4 implementation guide.
**Owner:** `cmr_audit/requirements.py`.
**Mode:** Read-only traceability audit.

## Purpose

The toolkit maps existing detailed milestone task identifiers to canonical requirements, design references, tests and completion evidence. It uses the repository's existing `CMR-####` task IDs and parent IDs. It does not introduce a parallel requirement-ID scheme or rewrite canonical specifications.

## Register

Start from `config/audit/requirements-register.template.json`. The template is intentionally empty. Add reviewed records only.

Each record contains:
- `task_id`: existing `CMR-####` detailed task identifier.
- `parent_id`: existing `NN-NN` parent milestone identifier.
- `source_path`: canonical parent task-group Markdown file containing that task.
- `status`: `planned`, `in_progress`, `blocked`, `completed` or `deferred`.
- `requirement_refs`: one or more canonical requirement documents, with an optional section label.
- `design_refs`: optional design/specification references.
- `test_refs`: optional test files and selectors.
- `evidence_refs`: optional completion-evidence files and descriptions.
- `dependencies`: existing `CMR-####` task IDs.

Paths must be repository-relative, resolve to existing files and remain inside the repository. The validator checks that the task ID appears under the declared parent heading in the declared source file. It does not infer a requirement mapping from nearby text.

## Run a traceability audit

From the repository root:

```bash
python -m cmr_audit requirements trace --manifest config/audit/requirements-register.template.json --scope all
```

Select one parent or detailed task:

```bash
python -m cmr_audit requirements trace --manifest config/audit/requirements-register.json --scope 27-09 --format json
python -m cmr_audit requirements trace --manifest config/audit/requirements-register.json --scope CMR-0081
```

The command reports missing canonical requirement links, design mappings, test references and evidence references. A completed record without an evidence reference is an error. Missing design and test references are warnings. Dependencies outside the selected scope are reported as informational because their status has not been checked.

## Interpretation

- A path existing does not prove that its content satisfies a requirement.
- A test reference does not prove that the test ran or passed.
- A completion-evidence reference does not prove that a reviewer accepted it.
- A `completed` status is caller-supplied metadata, not an approval.
- A dependency outside the selected scope is not validated.
- The toolkit does not approve milestones, releases or implementation.
- No canonical specification, milestone record, test or evidence file is modified.

The command emits deterministic JSON or concise text. It uses only the Python standard library and reads local repository files.
