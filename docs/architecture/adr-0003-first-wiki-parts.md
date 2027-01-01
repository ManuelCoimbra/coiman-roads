# ADR-0003: Parts of the first Wiki

**Status:** Accepted, to be confirmed by test

**Date:** 1 January 2027

**Answers:** TD3

## Context

The [technology baseline](../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) names a web application, a backend and a database. The first Wiki must write, review, correct and publish articles (27-08), with one local user (A13).

## Requirements and criteria

- It covers writing and review, and not only reading.
- It has the fewest parts that one person can run and repair (RISK-014).

## Options

| Option | For | Against |
|---|---|---|
| A. Ready-made pages, no backend | Fewest parts. | No review steps, versions or checks inside the Wiki. |
| **B. One web application, one backend, one database** | Covers the whole workflow. Follows the baseline. | Three parts to update. |
| C. Start with A and add B later | Quick start. | The editing part is built twice. |

## Decision

**B.** One React application, one NestJS backend and one PostgreSQL database. All run on one computer. Nothing else is added without a new record.

## Consequences

- The backend is one program with separate modules. It has no message queue, cache or separate search engine.
- The checks from [27-09](../planning/27-09-quality-checks.md) run in the backend, so nobody can skip them.
- Sign-in (TD8) and hosting (TD9) stay open. Until they are decided, the Wiki is not reachable from other computers.

## What would change this

27-11 or 27-12 limits the first workflow to reading. Then A is enough.

## Test

27-16, first step: one article goes from draft to published through all three parts.

## Approval

Approved by the CMR project owner on 1 January 2027. See DEC-031 in the [decision log](../planning/decision-log.md). Approval of this record does not approve an installation, a test, real data or implementation.
