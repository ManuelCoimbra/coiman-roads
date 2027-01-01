# Shared Audit Toolkit Phase 7: Consolidation and Calibration Review

**Status:** Initial consolidation review completed. Phase 7 remains open.
**Scope:** Static architecture, ownership, compatibility, test and measurement review of the six shared audit toolkits.
**Authority:** This review records evidence and recommendations. It does not authorise removal of compatibility interfaces, new dependencies, data acquisition or changes to domain validation rules.

## 1. Executive assessment

The six-toolkit architecture is implemented on one shared Python package and command entry point. The current structure has clear domain ownership and uses shared result and finding models. The repository retains the standard-library dependency baseline.

The review found no justified reason to merge the six domain modules into one module or remove the four legacy research wrappers. The wrappers remain referenced by the research guide and CI workflow. Their removal would change a documented compatibility surface before a usage and parity review.

The main consolidation opportunity is measurement and test discoverability, not code deletion. Runtime, false-positive rates, maintenance effort and token-level context savings are not yet measured across representative tasks.

## 2. Architecture and ownership

| Toolkit | Current implementation owner | Review |
|---|---|---|
| Documentation Integrity | `cmr_audit/documentation.py`, canonical Markdown checks remain in `scripts/check_docs.py` | Appropriate split. The shared module wraps the existing checker and adds ownership/advisory checks. Keep one Markdown checker implementation. |
| Research and Evidence | `cmr_audit/research.py`, profiles and research registers | Appropriate domain module. AML semantics remain profile-driven. |
| Data Quality and Geospatial | `cmr_audit/data_quality.py` and `cmr_audit/source_validation.py` | Keep separate validators for the generic GeoJSON contract and the Lisboa source-family contract. Both reuse shared findings and reporting. |
| Network and Mobility | `cmr_audit/mobility.py` | Appropriate separate domain module. It remains synthetic-fixture-only and does not compute topology or routes. |
| Requirements and Delivery | `cmr_audit/requirements.py` | Appropriate separate traceability module. It reports links and gaps, not completion approval. |
| Claude Context and Workflow | `cmr_audit/context.py` | Appropriate separate task-context module. It consumes canonical task-guide routes and does not inject context or call external models. |

Shared responsibilities remain in `cmr_audit/models.py`, `cmr_audit/reporting.py` and `cmr_audit/cli.py`. The common `AuditResult` and `Finding` contracts avoid six competing report formats.

No domain module should be merged solely to reduce the file count. Their input contracts, evidence semantics and failure modes differ.

## 3. Compatibility and wrapper decision

The four legacy research wrappers remain:
- `scripts/validate_sources.py`
- `scripts/check_coverage.py`
- `scripts/generate_matrix.py`
- `scripts/generate_audit_report.py`

The reference audit found active uses in:
- `docs/development/RESEARCH_AUDIT_TOOLKIT.md`, which documents all four commands.
- `tests/test_research_audit.py` and `tests/test_research_wrapper_parity.py`, which exercise the wrappers.
- `.github/workflows/docs-quality.yml`, which invokes all four wrappers against the empty template and populated registers.
- `docs/development/AUDIT_TOOLKIT_PHASE_0_COMPATIBILITY_BASELINE.md`, which records the original arguments and observable behaviour.

PRs #101 and #102 establish parity with the shared CLI. The tests compare exact validate/coverage output and exit behaviour, byte-identical matrix/report files, and matching failures for invalid JSON and structurally invalid registers. They cover the empty AML template and all four populated AML registers.

**Decision:** retain all four wrappers. They remain active compatibility entry points and CI dependencies. Removing them now would require migrating documentation, tests and workflow commands without reducing meaningful maintenance cost. Do not delete, rename or silently redirect their public arguments in this phase.

A future removal proposal must include a complete caller migration and a separate owner-reviewed compatibility change.

## 4. Test and runtime evidence

The PR #87 validation workflow ran the complete discovered Python test suite:
- 100 tests.
- 0.406 seconds reported by that GitHub Actions run.
- All tests passed.

This is one CI observation, not a stable performance benchmark. It does not establish per-toolkit runtime, scaling behaviour or laptop performance.

After the Phase 7 CLI integration-test additions in PRs #92–#96, the PR #96 workflow ran 135 tests in 0.467 seconds. All tests passed. This is another single CI observation, not a stable performance benchmark or a per-toolkit runtime measurement.

PR #98 added direct context-planner CLI error-path coverage. Its workflow ran 136 tests in 0.766 seconds, all passing. The elapsed time remains a single CI observation.

PRs #101 and #102 added and expanded wrapper parity checks across all AML registers. The PR #102 workflow ran 139 tests in 3.829 seconds, all passing. This total includes subprocess comparisons and is not a per-command benchmark.

The later PR #107 workflow also passed all 139 tests, in 3.315 seconds. This is a separate CI observation, not a per-command benchmark or target.

The workflow also validates the empty AML template and runs coverage and draft matrix/report generation for the populated AML registers. These checks exercise real repository register structures while preserving read-only source behaviour.

**Remaining measurement gap:** add repeatable per-command timing only where it answers a practical maintenance or performance question. Record environment, input size, repetitions and median duration. Do not add a benchmark framework or dependency without evidence that it is needed.

## 5. Context efficiency evidence

PR #78 reduced the required context for one representative parking task from 25,627 to 6,622 characters, a 74.2% reduction. This was a character-count comparison, not a token measurement.

A follow-up sample measured three current task-guide routes using the planner's inclusion rules. Each route includes the repository instructions, task-guide index, selected focused guide and its single canonical `Start with` document. Optional `Add when needed` documents remain excluded by default.

The comparison baseline is deliberately explicit: load the required documents plus every Markdown document linked in that route's `Add when needed` cell. This is a conservative all-linked-optional baseline, not a claim about actual Claude Code usage.

| Representative route | Required documents | Required characters | Linked optional documents | Optional characters | All-linked baseline | Reduction vs baseline |
|---|---:|---:|---:|---:|---:|---:|
| AML municipal source comparison and amenity coverage | 4 | 28,402 | 1 | 22,042 | 50,444 | 43.7% |
| Synthetic geospatial source-schema validation | 4 | 14,845 | 0 | 0 | 14,845 | 0% |
| Network or mobility validator implementation and tests | 4 | 13,741 | 2 | 22,285 | 36,026 | 61.9% |

For the AML route, the optional municipal source inventory is 22,042 characters. For the network route, the optional Phase 6B proposal and network contracts total 22,285 characters. The geospatial route has no linked Markdown optional dependency in its selected task-guide row. The planner loads these optional files only when explicitly selected.

Counts use Unicode code points in UTF-8-decoded file contents, matching the planner's documented Python `len()` metric. The reduction is measured against the all-linked-optional baseline above, not against a prior planner version or observed model token usage. The routes have different specifications, so their totals are not directly comparable as efficiency scores.

The current context planner deliberately leaves token estimates uncalibrated. No repository evidence establishes a representative token conversion factor or measured token savings across all task routes. The manual, privacy-respecting collection method is defined in [Claude Code Usage Planning and Calibration](CLAUDE_CODE_USAGE_PLANNING_AND_CALIBRATION.md#9-evaluation-and-calibration). Actual observations have not yet been collected.

**Decision:** preserve character counts as the current deterministic metric. Do not publish token savings or extrapolate the parking result to other tasks. Further token calibration requires observed Claude Code usage and a repeatable, privacy-respecting measurement method. The three current route samples provide character-count evidence only.

## 6. Dependency and maintenance review

The shared toolkit implementation continues to use Python's standard library. No additional dependency is justified by the reviewed responsibilities.

The six domain modules have distinct schemas and semantics. A universal domain schema would increase coupling and weaken ownership boundaries. Continue sharing identifiers, severity, provenance references, result models and serialization conventions while keeping domain-specific contracts local.

Maintenance effort, defect rates, false-positive rates and missed-finding rates have no established baseline. Do not invent numerical targets from the current test count.

## 7. Consolidation decisions

| Area | Decision | Reason |
|---|---|---|
| Shared result and finding models | Retain | Common output contract is already used across toolkits. |
| Shared CLI entry point | Retain | One discoverable command surface. |
| Markdown checker | Keep `scripts/check_docs.py` as canonical | Avoid duplicate parsing and link-validation logic. |
| Research wrappers | Retain | Documented and used by CI. |
| Generic geospatial and Lisboa source validators | Keep separate | Different input contracts and validation semantics. |
| Six domain modules | Retain | Distinct responsibilities and approval boundaries. |
| Third-party dependencies | Add none | Current scope is met by the standard library. |
| Token calibration | Defer | No validated measurement source or representative baseline. |
| Runtime optimisation | Defer | Current CI observation shows no demonstrated bottleneck. |

## 8. Command-level verification matrix

This matrix records the current test evidence. CLI tests exercise the public parser, output rendering and exit behaviour. Where a backend is mocked, its underlying domain logic is covered separately by focused tests.

| Toolkit and command surface | Valid input | Invalid input | JSON and exit behaviour | Help |
|---|---|---|---|---|
| Research: validate, coverage, matrix, report | All four JSON commands and all four legacy wrappers have valid-input coverage. | Invalid register JSON is reported; derived matrix output is blocked for invalid registers. | JSON summaries are asserted for all four commands; output files and non-zero exit behaviour are verified. | Root and research subcommand help are covered. |
| Documentation: check | CLI JSON and text rendering are tested with isolated checker results; ownership and conflict logic have separate tests. | Markdown failure exit behaviour and missing --base for changed-only mode are tested. | Combined JSON fields, text summaries and exit code 1 are asserted. Checker backend dispatch is isolated in CLI tests. | Root and documentation subcommand help are covered. |
| Context: plan, handover | A real canonical task-guide route is exercised through JSON; handover JSON and text output are covered. | Invalid routes, unsafe links and missing documents are tested at planner level; invalid CLI routes return exit code 2. | JSON serialization for plan and handover is asserted; token estimates remain null. | Root and context subcommand help are covered. |
| Requirements: trace | Valid empty-manifest trace output is tested through the CLI. | Trace findings produce exit code 1; missing manifests produce exit code 2. Invalid mappings and unsafe references have domain tests. | JSON and text summaries, findings and completion-authority wording are asserted. | Root and requirements subcommand help are covered. |
| Data: validate, validate-source | Generic and Lisboa source validators have valid fixture CLI coverage. | Generic invalid geometry returns 1; missing schema returns 2. Source validation covers invalid fixtures and path restrictions. | Generic validation covers JSON and text output. Source validation covers JSON and text output plus non-zero invalid-fixture behaviour. | Root and data subcommand help are covered. |
| Mobility: validate | Positive bundles and manifest path validation are tested. | Negative bundles are checked for expected finding codes. | End-to-end tests cover JSON aggregate output, error exit code, invalid manifest exit code and warning-only success. | Root and mobility subcommand help are covered. |
| Shared root CLI | Package entry point is exercised across all six toolkits. | Research, requirements and data input failures have explicit exit coverage. | Root help and version are tested; shared JSON serialization is exercised by each applicable command. | Root help/version and all six toolkit subcommand help routes are covered. |

### 8.1 Mobility manifest command contract

The canonical network manifest contains five positive fixtures and four negative or review fixtures. Negative entries record expected findings for the fixture tests.

**Decision:** \`mobility validate\` is a raw aggregate validator, not a fixture-suite pass/fail runner. It reports findings from every listed fixture and follows the approved Phase 6B exit contract:

- 0 when the aggregate contains no errors. Warnings and informational findings may remain.
- 1 when at least one fixture produces a contract error.
- 2 when invocation, manifest or fixture boundary validation fails.

The manifest's \`expected_result\` and \`expected_findings\` fields are test expectations. The unit tests verify them against each fixture. The command does not suppress expected negative findings or convert the aggregate into a successful test-suite result.

The canonical manifest therefore returns 1 because it intentionally includes invalid fixtures. This is expected behaviour under the approved exit contract. CI verifies the expected finding codes separately.

End-to-end CLI tests cover JSON output, the aggregate error exit code, invalid-manifest exit code, warning-only success and subcommand help.

## 9. Remaining Phase 7 work

1. Measure representative command runtimes only where input size or observed latency warrants it.
2. Collect repeated, opt-in Claude Code usage observations under the privacy-respecting method. Calibrate token estimates only when the sample supports it. Keep estimates null until then.
3. Review findings from real development use before setting false-positive, missed-finding or maintenance targets.

The main CLI integration gaps are covered by PRs #92–#96 and #98. Wrapper references and parity are verified by PRs #101–#102; all four wrappers remain active and are retained. A blank [manual calibration observation template](CLAUDE_CODE_CALIBRATION_OBSERVATION_TEMPLATE.md) now defines the metadata to collect for Claude Code usage and audit finding quality. As of 1 January 2027, [one finding review batch](2027-01-01-play-recreation-finding-review-batch.md) has been recorded and owner-reviewed. It covers one register and does not support a quality rate. No Claude Code usage observations have been recorded. The remaining items are calibration and observed-use work, not permission to change toolkit behaviour. Each still requires a bounded task and evidence. Phase 7 remains open.

## 10. Explicit exclusions

This review does not authorise:
- Removing compatibility wrappers or changing their public behaviour.
- Merging domain modules or introducing a universal schema.
- Adding third-party dependencies or benchmark infrastructure.
- Acquiring, downloading, importing or publishing real datasets.
- Contacting providers or connecting external services.
- Implementing topology computation, route generation or Navigation.
- Deployment, pilots or releases.
- Automatic approvals, evidence upgrades or canonical requirement changes.
