# ADR-0002: How versions are stored

**Status:** Accepted, to be confirmed by test

**Date:** 1 January 2027

**Answers:** TD2, gap DG19 and finding F5

## Context

Every earlier version of an article can be shown, except for text removed under rule E24. The data slice compares three ways to store versions (DEC-028).

## Requirements and criteria

- An earlier version can be rebuilt exactly.
- A mistake is easy to find.
- Text can be removed from every version when E24 applies.

## Options

| Option | For | Against |
|---|---|---|
| A. Only the differences inside each claim | Least space. | One damaged step breaks the later versions. Removing text means changing a chain. |
| B. A full copy of everything each time | Simplest to read. | Repeats everything for a one-word change. |
| **C. A full copy of each claim that changed** | Each claim can be read and removed alone. | Each version needs a list of the claims it uses. |

## Decision

**C.** A stored claim version is not edited. A change adds a new one. Removal under E24 is the only exception, and it leaves a note.

## Consequences

- Each version lists the claim versions it uses.
- The day of each change is stored too. 27-13 showed that the list alone cannot rebuild an old page exactly when articles share claims (DEC-038).
- Comparing two versions means comparing two lists.
- It uses more space than A. The amounts are small for text.

## What would change this

The test cannot rebuild a version exactly, or the lists become hard to manage.

## Test

27-15: import one source, change records, rebuild every version and compare. Remove one text and check that no version shows it.

## Approval

Approved by the CMR project owner on 1 January 2027. See DEC-031 in the [decision log](../planning/decision-log.md). Approval of this record does not approve an installation, a test, real data or implementation.
