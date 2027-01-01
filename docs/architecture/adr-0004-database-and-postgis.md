# ADR-0004: Database, and when to add PostGIS

**Status:** Accepted, to be confirmed by test

**Date:** 1 January 2027

**Answers:** TD4

## Context

The baseline chooses PostgreSQL with PostGIS, which adds map shapes. The data slice has no shapes, and the Wiki must work without a map.

## Requirements and criteria

- It stores every record of the slice.
- Shapes can be added later without changing existing records.

## Options

| Option | For | Against |
|---|---|---|
| A. PostgreSQL with PostGIS now | Ready for maps. | One more part to install and update, with no use yet. |
| **B. PostgreSQL now, PostGIS when CMR first stores a shape** | Fewer parts. | One later step to add it. |
| C. Another database for the first work | Could be lighter. | Leaves the baseline, and the data must move later. |

## Decision

**B.** PostgreSQL 18 first. PostGIS is added when CMR approves the first stored shape.

## Consequences

- PostgreSQL stays the only owner of the data, as in the baseline.
- Shapes will go in their own table, linked by identifier.
- Version 19 is newer, but its first release is only six weeks old. Version 18 is supported until 14 November 2030.
- The query library and the tool for database changes are chosen after the test.

## What would change this

The test needs shapes, or adding PostGIS changes existing records.

## Test

27-15: import the slice into PostgreSQL alone. Then add PostGIS to a copy and check that no record changed. This needs a PostGIS version for PostgreSQL 18, which was not checked.

## Approval

Approved by the CMR project owner on 1 January 2027. See DEC-031 in the [decision log](../planning/decision-log.md). Approval of this record does not approve an installation, a test, real data or implementation.
