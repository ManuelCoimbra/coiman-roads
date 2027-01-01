# ADR-0001: Form of the CMR identifier

**Status:** Accepted

**Date:** 1 January 2027

**Answers:** TD1 and gap DG3

## Context

Every thing, claim, source and article needs an identifier that never changes. The [data slice](../planning/27-07-data-slice.md) proposes a form (DEC-028).

## Requirements and criteria

- It carries no facts and is never used again.
- A person can copy it without mistakes.
- One person can run the register that gives it out.

## Options

| Option | For | Against |
|---|---|---|
| A. Long random code (UUID) | A common standard. Any computer can create one alone. | 36 characters. Hard to copy by hand. |
| B. Running number | Short. | Shows the order of creation. Needs one place that counts. |
| **C. Short random code**, such as `7kq2m-x9d4t` | Short and without meaning. | Each new code must be compared with the register. |

## Decision

**C.** Ten random characters, written as two groups of five. They come from the digits and the letters without i, l, o and u. CMR stores small letters and also accepts capitals.

## Consequences

- One register gives out every identifier and refuses one that exists. In the database, a uniqueness rule does this.
- There are about 1.1 million billion possible codes. With one million in use, a typing mistake almost never gives another valid code, so no check character is needed.
- The code does not show the type of thing. Lists must show the name and type beside it.
- The codes need a secure random generator, and they never come from an outside source.

## What would change this

CMR must create identifiers on computers that cannot reach the register.

## Test

27-15: create identifiers during the import, and run check K5.

## Approval

Approved by the CMR project owner on 1 January 2027. See DEC-031 in the [decision log](../planning/decision-log.md). Approval of this record does not approve an installation, a test, real data or implementation.
