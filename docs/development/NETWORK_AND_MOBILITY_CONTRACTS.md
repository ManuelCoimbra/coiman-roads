# Network and Mobility Contracts

**Status:** Phase 6A contract and synthetic-fixture baseline.
**Owner:** Shared Audit Toolkit, Network and Mobility Validation.
**Implementation status:** Contract definition only. No network validator or routing engine is implemented by this phase.

## Purpose and authority

This document defines the first versioned contract for representing mode-specific network relationships and the synthetic fixtures used to review it. It derives from the [CMR Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md), [Routing and Journey Engine](../ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md) and [Shared Audit Toolkit Architecture](SHARED_AUDIT_TOOLKIT_ARCHITECTURE_AND_DELIVERY_PLAN.md).

It does not replace those domain specifications. It does not establish real-world network coverage, geographic accuracy, legal access, safety or operational readiness.

## Phase boundary

Phase 6A delivers:
- A versioned JSON Schema for a bounded network bundle.
- Explicit contracts for nodes, directed edges, turn restrictions, crossings, transfers, scheduled services, provenance and temporal state.
- Synthetic positive and negative fixtures for road, pedestrian, cycling, rail and multimodal relationships.
- A fixture manifest and standard-library integrity tests.
- A record of known limitations and the acceptance gate for Phase 6B.

Phase 6A does not deliver:
- A graph validator, route planner or routing engine.
- Geographic datasets, real-world sample imports or external service connections.
- Coordinate transformation, topology computation or positional accuracy assessment.
- Legal access interpretation or safety certification.
- Thresholds for production routing or Navigation acceptance.

Phase 6B must be separately scoped and approved after review of these contracts and fixtures. It may add read-only validation only for explicitly approved rules. It must not infer legal access or operational suitability.

## Core model

### Network bundle and temporal state

Each bundle has one `network_state`: `current`, `historical`, `planned` or `hypothetical`. Do not mix states in one bundle. Use separate bundles and explicit relationships when comparing versions.

The bundle carries an effective period and provenance references. The bundle period applies to its nodes and edges unless a relationship type, such as a turn restriction or transfer, defines its own effective period. Use separate bundle snapshots when individual network elements belong to different temporal states. A date range describes the period represented, not proof that the network was active or legally valid. Preserve unknown dates as unknown. Do not silently substitute retrieval dates for observation or effective dates.

### Nodes

A node has a stable identifier, a typed role, a mode, a level, a position in the fixture's local synthetic coordinate space, an access state, verification state and source reference.

Node identity represents an actual graph connection point or facility endpoint. Two nodes that happen to occupy the same or nearby coordinates are not connected unless an explicit valid network relationship connects them.

### Directed edges

An edge is a directed traversal arc from one node to another. Reverse travel requires a separate edge with its own stable identifier. This avoids ambiguous one-way and two-way interpretation.

The initial surface-network modes are:
- `road`
- `pedestrian`
- `cycling`
- `rail`

Each edge identifies its mode, endpoint nodes, level transition, access state, verification state and source. It inherits the bundle's temporal state and effective period. A graph edge may connect only endpoints that are valid for that mode and relationship.

Ferries and flights are not geometric edges. They are scheduled service relationships, described below. Other public transport services require an explicit service model and must not be forced into road or rail edge semantics.

### Levels, crossings and grade separation

Keep separate node identities for facilities or paths at different levels. A bridge, tunnel or other grade-separated crossing does not create a junction merely because two geometries intersect in plan view.

A crossing record describes the relationship between two crossing features, including crossing type, relative levels and whether a physical connection exists. A connection between levels requires an explicit connector or transfer path with its own access and provenance. Do not infer a ramp, stair, lift, crossing or public right of way from proximity.

### Turn restrictions

A turn restriction references an incoming directed edge, a via node and an outgoing directed edge. It records whether the movement is prohibited or is the only permitted movement, its effective period and provenance.

A missing restriction is unknown unless the source or approved profile establishes completeness for that restriction class. Absence of a record is not proof that a turn is permitted.

### Access and eligibility

Physical connectivity, public access, legal permission, operator permission and operational availability are separate facts.

Access values are:
- `permitted`
- `prohibited`
- `conditional`
- `unknown`

Unknown access must never be treated as permission. Conditional access requires a separately represented condition and authoritative evidence before a future routing component can evaluate it. A synthetic fixture may state an expected rejection or deferral; that expectation is not a production route decision.

### Transfers

A transfer is an explicit relationship between nodes or facilities, often across modes. It identifies the origin and destination, modes, any pedestrian pathway edges, access state, accessibility status, published minimum interchange time when available, CMR estimate when separately modelled, effective period and source.

Keep physical pathway connectivity separate from service interchange, ticket protection and confirmed passenger booking. Do not infer a valid passenger transfer from nearby station, platform, terminal, berth or stop coordinates.

Accessibility values must distinguish `step_free`, `steps`, `partial` and `unknown`. Unknown accessibility is not step-free.

### Scheduled services

A scheduled service connects facilities through a service record. The initial contract includes ferry and flight service types. It records service identity, origin and destination facilities, schedule reference, operating calendar, time zone and provenance.

A ferry or flight service must not be represented as a road edge, a surface-network edge or an assumed geometric path. A service relationship does not establish a passenger's booking, ticket validity, boarding eligibility or real-time operation.

### Provenance and verification

Every node, edge, restriction, crossing, transfer and scheduled service references a source record. The source record identifies the source type, source identifier, licence status and retrieval time. These fields preserve provenance; they do not certify reuse rights.

Verification states are `unverified`, `provisional`, `verified`, `disputed`, `stale` and `unknown`. A `verified` label is a review state, not a claim that the network is safe or legally accessible.

## Synthetic fixture catalogue

All fixture coordinates, identifiers, schedules and source records are invented. They are not real locations, services, routes or legal restrictions.

The manifest at `tests/fixtures/network/manifest.json` lists:
- Positive examples for road, pedestrian, cycling, rail and transfers.
- Non-acceptance examples for a cross-level edge without a connector, unknown access requiring review, ferry service represented as a geometric edge, and a node-level temporal-state field that is not part of schema version 1.

Non-acceptance fixtures document contract errors and review conditions for a future validator. Unknown access is valid uncertainty and must produce a review warning, not a rejected bundle. The ferry-as-edge and unsupported node-level temporal-state examples violate the contract shape. The manifest records expected findings; no current command emits them.

## Phase 6A acceptance criteria

- The schema is versioned and rejects unknown top-level and entity fields.
- Every fixture is synthetic and clearly marked.
- Positive fixtures cover road, pedestrian, cycling, rail and explicit transfers.
- Negative fixtures cover the four semantic or structural failure classes listed in the manifest.
- Each fixture has stable identifiers and explicit expected outcome metadata in the manifest.
- Standard-library tests verify manifest completeness, JSON readability, fixture marking and identifier uniqueness within each entity collection.
- Documentation states that tests do not validate real topology, geographic truth, legal access or operational status.
- No validator, routing engine, external dependency, real dataset or service integration is introduced.

## Phase 6B entry gate

Before Phase 6B, review the contract and every fixture. Approve the exact checks, severity levels, stable finding IDs, profile boundaries and exit behaviour. Define which rules are structural and which require authoritative source evidence or human review.

The first validator should remain read-only, deterministic and dependency-light. It must report uncertainty explicitly. It must not generate routes, promote evidence, infer access or modify canonical data.

## Known limitations

This baseline does not define a universal public-transport model, timetable ingestion, service calendars beyond fixture representation, route-cost rules, turn-cost calculations, geometry algorithms, topology tolerances, accessibility certification or production acceptance thresholds. These require separate domain decisions and evidence.
