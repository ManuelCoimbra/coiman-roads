# CMR Shared Audit Toolkit Architecture and Delivery Plan

**Status: Architecture proposal approved for planning. Implementation remains subject to task-specific acceptance and the existing supervised-development gates.**

## 1. Purpose

CMR should use one shared, dependency-light audit framework with six focused toolkits. The objective is to improve documentation integrity, research quality, data validation, mobility-network validation, requirements traceability and Claude Code context efficiency without creating separate script collections or large mandatory context files.

This document owns the shared architecture, module boundaries, command conventions, delivery order and acceptance criteria. Domain specifications remain the owners of domain requirements. This plan does not replace them.

## 2. Current baseline

PR #58 introduced the first research toolkit:
- `scripts/research_audit.py` contains shared validation and report logic.
- Four small scripts expose validation, coverage, matrix and report commands.
- `data/research/aml-register.template.json` defines an AML-specific register.
- `tests/test_research_audit.py` contains seven unit tests.
- `docs/development/RESEARCH_AUDIT_TOOLKIT.md` documents the current tool.

The current implementation is useful but tightly coupled to AML: it hardcodes 18 municipalities, 11 categories and a 198-pair coverage model. Preserve its behaviour while extracting reusable concepts. Do not silently convert existing narrative audits into structured records or treat an unassessed item as a negative finding.

The repository already has `scripts/check_docs.py` for Markdown links, anchors, milestone IDs and context budgets. Extend that checker where appropriate; do not create a competing documentation checker.

## 3. Architecture

Use one Python package-style command entry point, with focused modules and shared infrastructure. Prefer the standard library. Add third-party dependencies only when a specific capability cannot reasonably be delivered with the standard library and its value, maintenance cost, licence and storage impact are documented and approved.

Proposed layout:

```text
cmr_audit/
  __init__.py                # shared core contracts and current research module
  __main__.py                 # python -m cmr_audit entry point
scripts/
  check_docs.py
  research_audit.py          # temporary compatibility layer
tests/
  audit/
    test_core.py
    test_documentation.py
    test_research.py
    test_data_quality.py
    test_mobility.py
    test_requirements.py
    test_context.py
config/
  audit/
    profiles/
```

This is a target layout, not an instruction to create empty packages immediately. Add each module when its delivery phase is approved and ready.

### Shared core responsibilities

The shared core owns:
- CLI parsing and consistent exit codes.
- Versioned configuration and schema loading.
- Common result types: error, warning, informational finding and skipped check.
- Stable finding identifiers and source/file/line references where available.
- JSON output for machine processing and concise Markdown/text output for people.
- Deterministic ordering and reproducible reports.
- Explicit scope, exclusions and tool version in every report.
- Safe output behaviour. Never overwrite canonical documents or source data unless a command explicitly supports a reviewed write operation and the user selects it.

A check reports evidence. It does not grant approval or make a domain decision.

## 4. Six toolkits and ownership boundaries

### 4.1 Documentation Integrity

**Existing owner:** `scripts/check_docs.py` and Documentation Quality Gates.

Responsibilities:
- Local links, anchors, duplicate identifiers and index routing.
- Canonical document ownership and stale references.
- Required terminology and known structural invariants.
- Cross-document consistency candidates, including conflicting dates, product counts, statuses and approval language.
- Repeated or near-duplicate requirement detection as advisory findings.
- Document size, entry-point context budgets and selective-loading structure.

Boundaries:
- Keep deterministic structural checks in `check_docs.py` or call them through the shared CLI.
- Semantic comparisons may identify candidate conflicts but must cite both locations and require human resolution.
- Do not automatically rewrite requirements, merge specifications or delete text.
- External URL availability and factual correctness remain separate research tasks.

### 4.2 Research and Evidence

**Existing owner:** PR #58 research audit toolkit.

Responsibilities:
- Configurable regions, administrative units, categories and research profiles.
- Source records, exact resource identifiers, provenance and licence evidence.
- Search scope, retrieval/check dates, feature dates and metadata dates.
- Evidence codes, confidence, contradictions, gaps and verification history.
- Coverage matrices and category/region reports.
- Historical, literary, field, oral-history and documentary source records where relevant.

Boundaries:
- Separate source existence, public access, reuse rights, feature freshness, operational status and product suitability.
- Preserve unknown values and conflicting evidence.
- Never upgrade evidence automatically.
- No crawling, scraping, API harvesting, downloads, provider contact or credentials in the initial phases.
- Migrate AML from hardcoded constants to a profile only after schema compatibility tests. Do not change current AML evidence meanings during migration.

### 4.3 Data Quality and Geospatial

Responsibilities:
- Validate structured records against approved schemas.
- Check coordinate reference identifiers, geometry validity, empty/null geometry and coordinate ranges.
- Detect duplicate identifiers, duplicate geometries and suspicious attribute combinations.
- Check temporal fields, source freshness and coverage metadata.
- Report topology or positional-quality indicators only when the relevant specification defines the method and thresholds.
- Produce machine-readable findings linked to source record and feature identifiers.

Boundaries:
- Start with synthetic fixtures and small approved samples.
- Do not download or import real datasets as part of toolkit development without separate approval.
- Do not infer missing geometry, CRS, licence, feature date or operational state.
- A technically valid geometry is not proof of geographic accuracy or legal reuse.
- Heavy geospatial dependencies require a separate evaluation and approval. The standard-library baseline remains the default.

### 4.4 Network and Mobility Validation

Responsibilities:
- Validate graph references, node/edge identity and connectivity.
- Check directed edges, turn restrictions, access rules and level/elevation transitions.
- Validate pedestrian, cycling, road, rail and multimodal transfer relationships using mode-specific rules.
- Detect impossible or suspicious connections and missing required attributes.
- Check separation of historical, hypothetical, planned and operational networks.
- Produce route-test fixtures and human-review queues.

Boundaries:
- Do not create or approve production routes.
- Do not infer legal access from geometry or missing restrictions.
- Do not treat connected geometry as safe or accessible.
- Navigation acceptance remains governed by its own safety, topology, freshness and operational gates.
- Do not build a routing engine inside this toolkit.

### 4.5 Requirements and Delivery

Responsibilities:
- Requirement IDs, canonical owners and cross-document references.
- Requirement-to-design, requirement-to-test and requirement-to-evidence traceability.
- Acceptance criteria completeness and test coverage mapping.
- Milestone dependency integrity and completion evidence.
- Detect orphaned, duplicated, superseded or conflicting requirements.
- Produce scoped readiness reports for a task or release.

Boundaries:
- A linked test is not proof it passed. Read actual test results.
- A completed milestone entry is not implementation proof without evidence.
- The checker may flag missing approvals but must not grant approvals.
- Do not change roadmap dates, priority or scope automatically.

### 4.6 Claude Context and Workflow

Responsibilities:
- Classify a task using an explicit task manifest or selected task-guide route.
- Recommend the smallest canonical document set from existing task guides and dependency links.
- Detect duplicate context paths and identify optional versus required documents.
- Estimate context size and report the estimation method and uncertainty.
- Produce compact task manifests, handovers and review checklists.
- Identify which documents and tests may be affected by a proposed change.
- Recommend an existing model/effort workflow route where relevant, without assuming model availability or changing Claude Code settings.

Boundaries:
- No automatic repository-wide document loading.
- No hidden context injection or external model/API calls.
- No autonomous scope decisions, approvals, merges or releases.
- Do not duplicate the task-guide router. The toolkit should consume and validate its canonical routes.
- Token estimates are advisory. Calibrate against actual Claude Code usage where observable; character counts are not token counts.

## 5. Shared command interface

Use one discoverable entry point:

```bash
python -m cmr_audit --help
python -m cmr_audit documentation check --changed-only --base origin/main
python -m cmr_audit research validate --profile aml
python -m cmr_audit research coverage --profile aml
python -m cmr_audit data validate --schema <schema> --input <fixture>
python -m cmr_audit mobility validate --profile <mode>
python -m cmr_audit requirements trace --scope <task-or-release>
python -m cmr_audit context plan --task <task-id-or-description>
```

Commands and flags above define the intended interface, not currently available commands. Retain the PR #58 wrapper scripts until the new research commands pass parity tests. Remove wrappers only in a separately reviewed compatibility change.

Every command must support:
- Help text and documented required inputs.
- Non-zero exit on invalid input or failed required checks.
- Stable machine-readable JSON output.
- Concise human-readable output.
- Explicit read-only default.
- Clear distinction between errors, warnings, skipped checks and unresolved human decisions.

## 6. Shared configuration and data contracts

Use versioned JSON configuration initially. A profile defines scope, not evidence:
- Profile ID and schema version.
- Region and administrative units.
- Categories or domain types.
- Applicable validation rules.
- Threshold references and their canonical specification owner.
- Output preferences and resource limits.

Keep reusable entities separate:
- Source record.
- Evidence/observation.
- Assessment or validation finding.
- Geographic or domain entity reference.
- Requirement and acceptance criterion.
- Review decision and approval record.

Do not force all toolkit records into one oversized universal schema. Share stable identifiers, timestamps, provenance references, severity and output conventions; keep domain-specific fields in their owning models. Schema migrations must be versioned, tested and reversible.

## 7. Claude Code context policy

The default path remains:
1. `CLAUDE.md`.
2. `docs/development/task-guides/README.md`.
3. One matching task guide.
4. Only the canonical specifications and evidence required by that task.
5. The relevant toolkit command help or focused toolkit guide only when using that toolkit.

Do not add all six toolkit manuals to `CLAUDE.md`. Keep one compact toolkit index and route each task to a single module guide.

A context plan should return:
- Task classification and confidence.
- Required files, with a reason for each.
- Optional dependencies, loaded only if the task crosses them.
- Explicitly excluded files or inventories.
- Suggested commands and expected outputs.
- Estimated characters and, only when calibrated, estimated tokens.
- Missing information that requires owner input.

If task classification is uncertain, show the proposed route and ask for clarification rather than loading broad context. Preserve the existing task guide as the canonical source of routing decisions.

## 8. Delivery sequence

Implement in dependency order. Each phase is a separate bounded task with its own acceptance criteria and review. A phase does not authorise the next phase automatically.

### Phase 0 — Architecture and compatibility baseline
- Record this architecture and map existing scripts, tests and documentation to their future owners.
- Confirm the current PR #58 behaviour and CLI output as regression fixtures.
- Identify schema limitations and migration risks.
- No production toolkit refactor in this phase.

### Phase 1 — Shared core and research generalisation
- Introduce the shared CLI/core and migrate research logic behind it.
- Replace AML-only constants with versioned profiles.
- Define profile-owned administrative-unit and category fields so new regions do not require engine edits.
- Preserve the AML template, 18 × 11 coverage and evidence meanings through migration.
- Keep old commands operational until parity is proven.
- Provide deterministic JSON output and shared finding/result contracts.
- Add a second synthetic profile test to prove the engine is not coupled to AML.
- Keep all operations read-only by default and retain the standard-library dependency baseline.

### Phase 2 — Documentation Integrity integration
- Expose existing documentation checks through the shared CLI without duplicating implementation.
- Add deterministic canonical-owner/index checks from a small explicit registry.
- Add advisory cross-document conflict candidates with precise file and line references.
- Keep conflict detection rule-based and conservative. It may flag matching normative wording with different numeric values; it must not claim semantic completeness.
- Preserve the existing GitHub Actions workflow and full-audit behaviour.
- Keep the existing Markdown checker as the canonical implementation for links, anchors, task IDs and context budgets.

### Phase 3 — Claude Context and Workflow
- Consume the existing task-guide routes.
- Generate read-only task context plans and compact handovers.
- Measure selected context size and report exclusions.
- Do not automatically edit Claude instructions or change model settings.

### Phase 4 — Requirements and Delivery
- Define a traceability schema using existing requirement and milestone identifiers.
- Map requirements to specifications, tests and completion evidence.
- Report missing links without marking work complete.

### Phase 5 — Data Quality and Geospatial
- Approve the minimum data schemas and synthetic fixtures first.
- Add geometry and attribute checks using the lightest suitable dependencies.
- Evaluate external libraries separately before adding them.

### Phase 6A — Network Contracts and Synthetic Fixtures
- Define the versioned mode-specific graph contract from the canonical data and routing specifications.
- Define node, directed-edge, turn-restriction, crossing, access, temporal-state, provenance, transfer and scheduled-service semantics.
- Build synthetic positive and negative fixtures for road, pedestrian, cycling, rail and multimodal transfers.
- Review contract coverage, expected findings, limitations and acceptance criteria before implementation.
- Do not implement a validator or routing engine in Phase 6A.

### Phase 6B — Network and Mobility Validation
- [Phase 6B Validator Proposal](NETWORK_MOBILITY_VALIDATOR_PHASE_6B_PROPOSAL.md) defines the proposed rule catalogue, severities, stable finding identity, fixture-only command boundary, exit behaviour and acceptance criteria.
- Implementation remains blocked until the project owner approves that exact proposal.
- If approved, implement read-only, deterministic validation within the approved contract and synthetic fixture boundary.
- Keep ferry and flight services as scheduled relationships, not geometric network edges.
- Do not create or approve production routes, infer legal access or certify operational readiness.

### Phase 7 — Consolidation and calibration
- [Phase 7 Consolidation Review](AUDIT_TOOLKIT_PHASE_7_CONSOLIDATION_REVIEW.md) is the evidence record for ownership, compatibility, command verification, runtime observations and context efficiency.
- Keep the six domain modules separate because their schemas and evidence semantics differ.
- Retain all four research compatibility wrappers. Repository references and parity are verified; documentation, tests and CI still invoke them. Removal requires a complete caller migration and a separate reviewed change.
- Preserve the standard-library dependency baseline. Do not add benchmark infrastructure without a demonstrated need.
- The PR #102 workflow ran 139 tests in 3.829 seconds; the later PR #107 workflow ran 139 tests in 3.315 seconds. Both include subprocess parity checks and are single CI observations, not per-command benchmarks or performance targets. Do not add per-command profiling until a practical latency or scaling question warrants it.
- Three representative task-guide routes have documented character counts. Against a reproducible baseline of required documents plus every linked optional Markdown document, the current required-only context is 43.7% smaller for AML research, 0% smaller for synthetic geospatial validation, and 61.9% smaller for network/mobility work. These are character-count comparisons, not measured Claude Code token savings or a comparison with a prior planner version.
- Keep token estimates uncalibrated until observed Claude Code usage supports a defensible method.
- The command-level verification matrix and wrapper parity checks are complete. False-positive, missed-finding and maintenance targets remain deferred until reviewed real-development use provides evidence.
- Phase 7 remains open until token calibration and observed-use review have evidence and separate acceptance.

## 9. Acceptance criteria

The shared framework is acceptable only when:
- Existing PR #58 commands and outputs remain compatible during migration.
- AML profile tests preserve all 18 municipalities, 11 categories and 198 unassessed pairs in the empty template.
- Profiles can define another region without editing shared engine code.
- Shared output formats and exit codes are stable and documented.
- Invalid, incomplete, duplicate and contradictory inputs are tested.
- All checks are deterministic and read-only by default.
- Reports identify the exact scope and distinguish machine findings from human decisions.
- No check silently changes canonical documents, source data, requirements or evidence status.
- CI tests each changed module and runs the full documentation audit on broad documentation changes.
- Claude context plans load only task-relevant canonical files and report what they excluded.
- Measured context savings are demonstrated against representative tasks, not assumed from file counts.
- Dependency, storage, runtime and maintenance costs are documented before adding non-standard libraries.
- All applicable supervised-development gates and owner approvals are met.

## 10. Governance and non-goals

This architecture does not authorise:
- Dataset acquisition, bulk querying, scraping, caching or redistribution.
- Provider contact, credentials, paid services or external API integration.
- Processing personal, health or sensitive data.
- Production routing, operational claims or changes to authoritative geographic data.
- Deployment, public access, pilots, beta distribution or releases.
- Automatic edits to canonical requirements or approvals.

The toolkits are development and quality-assurance tools. They do not add AI features to CMR products. Claude Code remains a supervised development tool.

## 11. Success measures

Track:
- False-positive and missed-finding rates from reviewed audits.
- Number of repeated manual checks removed.
- Time to identify canonical task context.
- Files and estimated tokens loaded per representative task.
- Percentage of requirements linked to tests and evidence.
- Defects caught before merge.
- Runtime and dependency footprint.
- Maintenance effort per toolkit.

Do not optimise for number of scripts, checks, reports or commits. Keep a toolkit only when it reduces measurable work or improves verification quality without weakening human control.


## Phase 1 implementation note

The Phase 1 branch introduces the first shared implementation under the repository-root `cmr_audit` package so the documented `python -m cmr_audit` invocation works without a custom `PYTHONPATH`. The current shared core owns profile loading, common finding/result structures, deterministic JSON serialization and the research CLI. The AML profile explicitly maps the existing `municipalities` and `municipality` register fields. Generic profiles can instead declare `administrative_units` and `administrative_unit`. The four legacy wrappers remain compatibility entry points until a later reviewed change.


## Phase 2 implementation note

The documentation module wraps `scripts/check_docs.py` as a subprocess and translates its annotations into shared findings. It does not fork or duplicate the existing Markdown rules. Canonical index obligations are limited to the explicit entries in `config/audit/documentation-ownership.json`. The advisory conflict scan compares exact normative lines after numeric-value normalisation and reports candidate pairs only. It does not decide which statement is authoritative, modify documents or approve requirements.


## Phase 3 implementation note

The Phase 3 context module consumes one explicitly selected row from an existing focused task guide. The user supplies the guide filename and exact Task-column label; the module does not infer a task category or create a competing router. It always includes CLAUDE.md, the task-guide index, the selected guide and local Markdown links in the row's Start with cell. Add when needed links remain excluded unless selected explicitly. The planner reports file existence, reasons, exclusions, duplicate paths, suggested-command limits, expected outputs, missing information and Unicode character counts. Token estimates remain null until calibrated against observed Claude Code usage. A compact handover renderer accepts caller-supplied task state, including canonical documents read, decisions and authority, unresolved issues and pending owner approvals, and writes only to standard output. Both commands are read-only and use synthetic tests.
