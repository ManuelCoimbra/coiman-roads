# ADR-0005: How article pages are built

**Status:** Accepted, and confirmed by test on 2 January 2027 (DEC-039)

**Date:** 1 January 2027

**Answers:** TD5

## Context

The baseline names React and Vite, but not where pages are built. The prototype builds them in the reader's browser, so it shows nothing when scripts do not run.

## Requirements and criteria

- The text, sources and links can be read before any script runs.
- Long articles open quickly.
- A corrected or removed text disappears from the page at once.

## Options

| Option | For | Against |
|---|---|---|
| A. In the browser | Already tried. | Nothing to read without scripts. |
| B. On the server, at each visit | Always current. | Every visit depends on the backend and the database. |
| **C. Ahead of time, when something is published** | Readable without scripts. Keeps working if the backend stops. | Pages must be built again after a change. |

## Decision

**C for published articles.** The same React parts build a complete page when an article is published. Search, comparison of versions and the editor may use scripts.

## Consequences

- Publishing, correcting or hiding a text builds the page again, together with every page that shows the same claim.
- The notice that a check is due depends on the date. All pages are therefore built again at least once a month, in the monthly run.
- Opening a source in place must also work as a plain link.

## What would change this

Building again takes too long, or related pages are often forgotten. Then B is the next choice.

## Test

27-13: turn scripts off and read an article, its sources and its links. Change one shared claim and check both pages.

**Result:** passed. All article pages of the [second prototype](../../prototypes/wiki-articles/README.md) can be read without scripts, with their sources and links. One changed claim changed every page that shows it. 32 pages were built in less than half a second. The time for many pages is not measured.

## Approval

Approved by the CMR project owner on 1 January 2027. See DEC-031 in the [decision log](../planning/decision-log.md). Approval of this record does not approve an installation, a test, real data or implementation.
