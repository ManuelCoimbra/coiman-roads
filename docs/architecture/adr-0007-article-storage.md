# ADR-0007: Where article text and review records are stored

**Status:** Accepted, to be confirmed by test

**Date:** 1 January 2027

**Answers:** DEC-030

## Context

Text must sometimes be removed from every version, for privacy or legal reasons (E24). Git keeps old versions, and other people may have copies of a public repository. Real article text therefore stays out of it for now (DEC-030).

## Requirements and criteria

- Text can really be removed.
- The text survives if the laptop fails (RISK-010).
- No new service or cost.

## Options

| Option | For | Against |
|---|---|---|
| A. The public repository | Free history and backup. | Removed text stays in the history and in copies. |
| B. A private repository | Backup outside the laptop. | Still keeps removed text. A company outside CMR holds drafts. |
| **C. The database, with backups on a separate device** | Text can be removed. One owner of the data, as in ADR-0004. | Backups are CMR's own work. |

## Decision

**C.** The PostgreSQL database owns article text and review records. Until it exists, real drafts are kept in a local folder outside the repository.

## Consequences

- Two backups are kept on a device that is not the laptop. After a removal, a new backup is made, and the owner deletes the older ones. Nothing deletes a backup automatically.
- The public repository holds code, rules, made-up examples and decisions, but no real article text.
- A review result can be reported in the repository as numbers, without names or text.
- **Without a second device, a laptop failure loses this work.** Each article that exists only on the laptop has this risk.

## What would change this

Several people need to edit, or hosting is decided (TD9).

## Test

27-15: make a backup, restore it to an empty database and compare. Remove a text and check the database and the new backup.

## Approval

Approved by the CMR project owner on 1 January 2027. See DEC-031 in the [decision log](../planning/decision-log.md). Approval of this record does not approve an installation, a test, real data or implementation.
