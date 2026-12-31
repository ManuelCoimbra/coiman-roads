# Network and Mobility Validator

**Status:** Phase 6B implementation.
**Command:** `python -m cmr_audit mobility validate --manifest tests/fixtures/network/manifest.json --format json`

## Scope

The validator reads the canonical synthetic network fixture manifest and the JSON fixtures listed by it. It rejects manifest and fixture paths that resolve outside `tests/fixtures/network/`. It writes no files and makes no network requests. It uses Python standard-library modules and the shared `AuditResult`, `Finding` and JSON renderer.

The command does not accept arbitrary input paths. Add new cases to the versioned synthetic fixture manifest and test suite.

## Findings

Errors cover invalid JSON, root and entity structure, unsupported schema versions, synthetic-only provenance, duplicate IDs, unresolved source/node/entity references, unsupported edge modes, endpoint-mode and level mismatches, missing level connectors, invalid directed turns, invalid crossings, disconnected or non-pedestrian transfers, invalid service facilities and invalid effective periods.

Warnings preserve uncertainty. Unknown and conditional access, unverified/disputed/stale/unknown verification, unknown transfer accessibility and estimated transfer durations require review. They are not converted into permission, accessibility or operational claims.

Informational findings identify historical, planned and hypothetical bundles and scheduled services. A scheduled ferry or flight is not a geometric edge, confirmed booking or real-time operation.

Finding IDs use `mobility:<finding-code>:<entity-id-or-fixture-path>`. Results are sorted by fixture path, severity, code and finding ID. JSON output is deterministic.

## Command behaviour

The canonical manifest contains positive examples and intentionally invalid examples. The command reports all findings as a raw aggregate. It does not treat the manifest as a test-suite pass/fail file. The manifest's `expected_result` and `expected_findings` values are checked by the unit tests, which verify that each fixture produces its declared outcome. Expected negative findings remain visible in aggregate output and cause exit code 1, as required by the approved contract.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | No contract errors. Warnings and informational findings may remain. |
| 1 | At least one contract error was found. |
| 2 | Invocation, manifest or fixture boundary is invalid. |

## Limits

This is structural and contract-consistency validation over invented fixtures. It does not compute geometric intersections, topology, connected components, coordinate accuracy or routes. It does not infer legal/public access, safety, service operation, timetable freshness, accessibility or passenger interchange feasibility. It does not validate real networks or certify source evidence, licence status or production readiness.

The validator does not modify canonical data. Future real-data validation, topology analysis, routing, external services and production use require separate proposals and approval.
