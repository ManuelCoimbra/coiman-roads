# ADR-0006: Supported tools and versions

**Status:** Accepted

**Date:** 1 January 2027

**Answers:** TD6

## Context

CMR needs a small, fixed set of tools, so that one person can keep them safe and up to date.

## Requirements and criteria

- Each tool has a supported version, an acceptable licence and a reason.
- A build gives the same result twice.

## Options

| Option | For | Against |
|---|---|---|
| **A. A fixed set with rules for updates** | Predictable. Few surprises. | Needs a regular look. |
| B. Decide each time | No work now. | The set grows without a decision (RISK-014). |

## Decision

**A.** The set is below. Exact versions are written in a lock file.

| Tool | Version | Licence | Reason | Support or latest version |
|---|---|---|---|---|
| Node.js | 26 | MIT | Runs the backend and the build. The laptop already has it. | Long-term support until 30 April 2029 [1] |
| npm | Comes with Node.js | Artistic-2.0 | Installs packages. No second tool is needed. | With Node.js |
| TypeScript | 7 | Apache-2.0 | Language of the baseline | 7.1.2 [2] |
| React | 19 | MIT | Pages | 19.3.1 [2] |
| Vite | 8 | MIT | Build | 8.4.6 [2] |
| Vitest and Testing Library | 5 and 16 | MIT | Tests | Vitest 5.1.2 [2] |
| axe-core | 4 | MPL-2.0 | Accessibility tests only. It is not part of the product. | 4.14.1 [2] |
| NestJS | 12 | MIT | Backend, from 27-16 | 12.8.0 [2] |
| PostgreSQL | 18 | PostgreSQL License | Database, from 27-15 | 18.7, until 14 November 2030 [3] |
| Python | 3.12 | PSF License | Existing checks, and the import in 27-15 | Already used. Security fixes until 31 October 2028 [4] |

**Licences that need no new question:** MIT, BSD, ISC, Apache-2.0, PostgreSQL License, PSF License and Artistic-2.0. MPL-2.0 is accepted for test tools. Any other licence goes to the owner first. This is a working rule, not legal advice.

**Sources, read on 1 January 2027:** [1] [Node.js release schedule](https://github.com/nodejs/Release). [2] [npm registry](https://www.npmjs.com/), version and licence of each package, and of npm. [3] [PostgreSQL versions](https://www.postgresql.org/support/versioning/). [4] [endoflife.date](https://endoflife.date/python), which is not an official source. The licences of Node.js and Python come from general knowledge and were not checked again.

## Consequences

- A new tool needs a reason, a licence check and a line in this record.
- Updates are looked at in the monthly review. A fix for a serious known weakness does not wait.
- A new main version is used only when it is supported and there is a reason.
- The check for known weaknesses is `npm audit`. It sends the list of packages to the npm registry, and no CMR data.

## What would change this

A tool loses support, changes its licence or has a weakness without a fix.

## Test

None before use. 27-13 runs the check for known weaknesses before any package is reused.

## Approval

Approved by the CMR project owner on 1 January 2027. See DEC-031 in the [decision log](../planning/decision-log.md). Approval of this record does not approve an installation, a test, real data or implementation.
