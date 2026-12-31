# Phase 6B: Network and Mobility Validator Proposal

**Status:** Proposed implementation scope. Owner approval required before validator code is written.
**Depends on:** [Phase 6A Network and Mobility Contracts](NETWORK_AND_MOBILITY_CONTRACTS.md).
**Implementation status:** No validator implementation is included in this proposal.

## Purpose

Define a bounded, deterministic validator for the versioned CMR network bundle. The first implementation will validate synthetic fixtures only and report structural and contract-consistency findings through the existing shared audit framework.

This proposal does not select a routing engine, establish production thresholds, validate real networks or authorise Navigation implementation.

## Proposed command and boundary

Proposed command:

```text
python -m cmr_audit mobility validate --manifest tests/fixtures/network/manifest.json --format json
```

The command will read only the manifest and fixtures under `tests/fixtures/network/`. It will resolve every manifest path and reject paths outside that directory. It will require `fixture_only: true` and synthetic source records. It will write no files, make no network calls and reuse the shared `AuditResult`, `Finding` and deterministic JSON output. Findings will have stable ordering. Warnings will remain visible and will not fail the run. The command will reject arbitrary external input paths, live endpoints, downloaded datasets and credentials.

## Rule catalogue

Severity meanings:
- **error:** A deterministic contract violation. The affected fixture is not contract-valid.
- **warning:** The record is representable but needs human review or cannot safely be used as a permission or accessibility claim.
- **info:** Context for interpreting the bundle. Informational findings do not affect exit status.

### Errors

| Finding code | Rule | Deterministic check |
|---|---|---|
| `mobility.input.invalid_json` | Invalid JSON | The fixture cannot be parsed as one JSON value. |
| `mobility.schema.root_invalid` | Invalid bundle root | Required fields are absent, field types are wrong, or unsupported root/entity fields appear. |
| `mobility.schema.version_unsupported` | Unsupported contract version | `schema_version` is not version 1. |
| `mobility.fixture.synthetic_required` | Synthetic-only boundary | `fixture_only` is not true, or a fixture source is not marked `synthetic_fixture` with `licence_status: synthetic`. |
| `mobility.id.duplicate` | Duplicate entity identifier | An ID is repeated within the same entity collection. |
| `mobility.provenance.source_unresolved` | Missing source reference | An entity references a source record ID that does not exist in the bundle. |
| `mobility.node.reference_unresolved` | Missing node reference | An edge, turn, crossing, transfer or service references a node that does not exist. |
| `mobility.edge.mode.unsupported` | Unsupported edge mode | An edge mode is outside road, pedestrian, cycling and rail. Ferry and flight are service types, not edge modes. |
| `mobility.edge.endpoint_mode_mismatch` | Incompatible endpoint modes | Endpoint node modes do not satisfy the explicit compatibility table below. |
| `mobility.edge.level_mismatch` | Incorrect endpoint levels | `level_from` or `level_to` differs from the referenced node's declared level. |
| `mobility.edge.level.connector_missing` | Unrepresented level change | An edge changes level without an explicit ramp, stairs, lift or vertical-link connector. |
| `mobility.turn.reference_unresolved` | Invalid turn references | Incoming edge, via node or outgoing edge does not resolve. |
| `mobility.turn.sequence_disconnected` | Disconnected directed turn | Incoming edge does not end at the via node, or outgoing edge does not start there. |
| `mobility.crossing.reference_unresolved` | Invalid crossing references | Crossing features or a declared connector reference do not resolve. |
| `mobility.crossing.connector_missing` | Missing physical connector | A crossing claims a physical connection but does not identify a connector. |
| `mobility.transfer.reference_unresolved` | Invalid transfer references | Transfer endpoints or pathway edge IDs do not resolve. |
| `mobility.transfer.pathway_disconnected` | Disconnected transfer path | Listed pedestrian edges do not form an ordered path between declared endpoints. |
| `mobility.transfer.pathway_mode_invalid` | Invalid transfer pathway mode | A transfer pathway references an edge that is not pedestrian. |
| `mobility.service.facility_invalid` | Invalid service facilities | A scheduled service endpoint does not resolve to a suitable berth or terminal facility node. |
| `mobility.period.invalid` | Invalid effective period | A date is malformed or the start date is later than the end date. |

### Warnings

| Finding code | Rule | Meaning |
|---|---|---|
| `mobility.access.unknown` | Unknown access | Preserve the record, but never treat it as permission. A routing component must exclude it or defer the decision. |
| `mobility.access.conditional` | Conditional access | Preserve the condition reference. Do not evaluate it without an approved authoritative rule and evidence. |
| `mobility.verification.unverified` | Unverified record | The record has not completed a verification review. |
| `mobility.verification.disputed` | Disputed record | The record has an unresolved dispute. |
| `mobility.verification.stale` | Stale record | The record is marked stale. The validator does not decide whether a source is still current. |
| `mobility.verification.unknown` | Unknown verification | Verification status is unknown. |
| `mobility.transfer.accessibility.unknown` | Unknown accessibility | Do not describe the transfer as step-free or accessible. |
| `mobility.transfer.duration.estimated` | Estimated transfer time | The duration is a CMR estimate, not a published or guaranteed interchange time. |

### Informational context

| Finding code | Rule | Meaning |
|---|---|---|
| `mobility.network.state.historical` | Historical bundle | The bundle represents a historical state and must not be presented as current. |
| `mobility.network.state.planned` | Planned bundle | The bundle represents a plan, not an operational network. |
| `mobility.network.state.hypothetical` | Hypothetical bundle | The bundle is a scenario, not an existing network. |
| `mobility.service.scheduled_only` | Scheduled service | A ferry or flight record describes a scheduled relationship, not a geometric edge, confirmed booking or real-time operation. |

## Mode compatibility

| Edge mode | Allowed endpoint node modes |
|---|---|
| road | road, facility |
| pedestrian | pedestrian, facility, rail |
| cycling | cycling, facility |
| rail | rail |

A compatibility match confirms only that the declared types are allowed by this contract. It does not prove a real connection, public access, legal permission or route suitability.

## Turn and transfer semantics

- A turn restriction must reference directed edges in the exact incoming, via-node, outgoing sequence.
- A turn restriction does not prove that the underlying edges are otherwise legal or operational.
- A transfer pathway is an ordered list of pedestrian edges. Each edge must connect to the next, starting at the declared origin and ending at the declared destination.
- An empty pathway list is retained as an explicit relationship with no verified physical path. It must not be interpreted as a traversable pedestrian connection.
- Transfer accessibility remains a declared source attribute. The validator checks the enum and reports unknown values; it does not certify accessibility.
- A ferry or flight remains a scheduled service. No route geometry or travel-time estimate is inferred from its endpoints.

## Stable finding identity and ordering

Each finding uses the shared `Finding` model:
- `code` is one of the stable identifiers in the rule catalogue.
- `severity` is exactly `error`, `warning` or `info`.
- `location` identifies the fixture path and entity collection or ID.
- `finding_id` is deterministic: `mobility:<finding-code>:<entity-id-or-fixture-path>`.

Sort findings by fixture path, severity order (error, warning, info), code and finding ID. Do not include timestamps, random values or machine-specific absolute paths in finding identity or output.

## Exit behaviour

| Exit code | Meaning |
|---|---|
| 0 | All fixtures parsed and no error findings were produced. Warnings and informational findings may be present. |
| 1 | At least one fixture produced an error finding. |
| 2 | Invocation, manifest, profile or fixture-path boundary is invalid and validation cannot safely proceed. |

The JSON result must include the manifest path as a repository-relative scope, fixture counts, per-severity counts and all findings. It must not label a bundle as safe, routable, legally accessible or operational.

## Fixture corrections and coverage

Unknown access is valid uncertainty in the data model. It must produce `mobility.access.unknown` as a warning and mark the fixture outcome as `review`, not reject the bundle. The existing Phase 6A manifest and fixture expectation have been corrected accordingly.

The mixed-temporal-state fixture adds a node-level `network_state` field. Version 1 allows temporal state only at bundle level. The expected error is therefore `mobility.schema.root_invalid`, not a semantic inference about a second network state.

The ferry-as-edge fixture should produce `mobility.edge.mode.unsupported`. This is a contract error, not a detected ferry service. Scheduled ferry and flight relationships remain valid only in `scheduled_services`.

Phase 6B must add synthetic cases for every implemented rule family, including unresolved references, duplicate IDs, invalid turn sequences, disconnected transfers, reversed dates and source-reference failures. Each case must assert exact finding code, severity, location and exit behaviour.

## Explicit exclusions

The validator will not compute geometric intersections, graph topology or connected components; infer connections from coordinate proximity; transform coordinates; calculate positional accuracy; determine public rights of way, legal access, operator permission or safety; infer that missing turn restrictions permit a movement; verify service operation, timetable freshness or boarding eligibility; certify accessibility or interchange feasibility; generate routes, costs, travel times or production network data; upgrade source evidence, licence status or verification status; or modify canonical records.

Any future topology or routing analysis requires a separate method, thresholds, evidence and approval.

## Implementation acceptance criteria

Implementation may begin only after this proposal is reviewed and its exact scope is approved.

- Reuse the shared audit package, `AuditResult`, `Finding` and deterministic JSON serialization.
- Use Python standard library only.
- Keep the command read-only and synthetic-fixture-only.
- Reject manifest paths that resolve outside the fixture directory.
- Validate the rule catalogue and test every implemented rule with positive and negative fixtures.
- Test exact finding codes, severities, locations, stable IDs, ordering and exit codes.
- Test repeated runs produce byte-identical JSON output.
- Keep existing data, research, documentation, requirements and context commands unchanged.
- Add no routing engine, geospatial dependency, external connection or real dataset.
- Document false-positive risks, unvalidated claims and future gates.

## Approval boundary

This document is a proposal for the Phase 6B validator. It does not approve implementation. Once the owner approves this exact rule catalogue, command boundary and acceptance criteria, a separate implementation pull request may proceed. Any additional rule, dependency, data source, network operation or product capability requires separate scope review.
