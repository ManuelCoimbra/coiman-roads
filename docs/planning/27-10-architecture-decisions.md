# Milestone 27-10: First Architecture Decisions

**Status:** Approved by the project owner on 1 January 2027, with all five recommendations. Milestone 27-10 is closed. See DEC-031 in the [decision log](decision-log.md).

**Tasks:** CMR-0091 to CMR-0100 in the [27-10 task list](milestones/2027-H1-parents-02.md#parent-27-10). The short form from DEC-009 and DEC-016 applies, so this record states only what is new.

**Prepared:** 1 January 2027 by Claude Code. The versions in ADR-0006 come from public web pages, read on the same day. The rest comes from repository documents.

The CMR project owner owns every item. The review date is 29 January 2027, unless another date is given.

## 1. Result

The owner approved seven decision records. Each one is a short file of its own.

| Record | Recommendation | State |
|---|---|---|
| [ADR-0001](../architecture/adr-0001-identifier-form.md) Identifier | A short random code, such as `7kq2m-x9d4t` | Accepted |
| [ADR-0002](../architecture/adr-0002-version-storage.md) Versions | A full copy of each claim that changed | To be confirmed in 27-15 |
| [ADR-0003](../architecture/adr-0003-first-wiki-parts.md) Parts of the Wiki | One web application, one backend and one database, on one computer | To be confirmed in 27-16 |
| [ADR-0004](../architecture/adr-0004-database-and-postgis.md) Database | PostgreSQL 18 now. PostGIS when CMR first stores a shape. | To be confirmed in 27-15 |
| [ADR-0005](../architecture/adr-0005-article-pages.md) Article pages | Built when an article is published, and readable without scripts | To be confirmed in 27-13 |
| [ADR-0006](../architecture/adr-0006-tools-and-versions.md) Tools | A fixed set, with rules for updates and licences | Accepted |
| [ADR-0007](../architecture/adr-0007-article-storage.md) Article text | In the database, with two backups on a separate device. Never in the public repository. | To be confirmed in 27-15 |

They follow the approved [technology baseline](../TECHNOLOGY_STACK_AND_FRAMEWORKS.md). ADR-0004 only delays one part of it, PostGIS. Nothing was installed or tested.

## 2. Boundary (CMR-0091)

**In:** the six decisions TD1 to TD6 from the [technology review](27-06-technology-review.md), and the storage question from DEC-030.

**Out:** search (TD7), sign-in (TD8), hosting (TD9), maps, routing, mobile and desktop. They wait, as agreed in DEC-026.

Only the CMR project owner can approve a record. An approval covers the choice. It does not cover an installation, a test or an implementation.

## 3. Assumptions, dependencies and risks (CMR-0092 to CMR-0094)

| ID | Assumption | State |
|---|---|---|
| A6 | The baseline suits a small Wiki pilot | Partly tested. 27-13, 27-15 and 27-16 test the rest. |
| A13 | The first Wiki work has one local user | Unverified. ADR-0003 and ADR-0007 depend on it. |
| A14, new | The owner has a device, such as an external disk, for backups | **Unknown.** See Q3. |

| Record | Depends on | Used by |
|---|---|---|
| ADR-0001, ADR-0002 | 27-07, done | 27-15 |
| ADR-0003 | 27-08, done, and the scope in 27-11 and 27-12 | 27-16 |
| ADR-0004, ADR-0007 | ADR-0002 | 27-11, 27-15 and 27-16 |
| ADR-0005 | 27-08, done | 27-13 |
| ADR-0006 | None | 27-13 to 27-16 |

**New risk, added as RISK-015.** The ratings are judgements.

| Field | Value |
|---|---|
| Risk | Real article drafts exist only on the laptop, because they stay out of the public repository. If the laptop fails, they are lost. |
| Likelihood | Low |
| Impact | Medium |
| Detection | No backup was made after the last change to a draft. |
| Mitigation | Copy the drafts to a second device after each working day. Test that a backup can be restored in 27-15. |
| Trigger | The first real draft is written and no second device is named. |

RISK-008, RISK-011 and RISK-014 still apply.

## 4. Tests that the records ask for (CMR-0095 and CMR-0096)

| Milestone | Must show |
|---|---|
| 27-13 | An article, its sources and its links can be read without scripts. One changed claim appears on every page that shows it. The packages have no serious known weakness without an answer. |
| 27-15 | Identifiers are unique. Every version can be rebuilt. Removed text does not come back. A backup can be restored. PostGIS can be added to a copy without changing records. |
| 27-16, first step | One article goes from draft to published through all three parts. |

Each test needs its own approval and the eight prototype conditions. If a test fails, the record changes before more work depends on it.

## 5. Checkpoint (CMR-0098)

| Expected | Result |
|---|---|
| Decision records with alternatives | Seven records, each with two or three options |
| Open risks | Section 3, and "What would change this" in each record |
| Validation tasks | Section 4 |

**Differences from the plan**

1. One record was added, for article storage (DEC-030).
2. Milestones 27-06 to 27-10 were done on one day, 1 January 2027. Their actual times were not recorded, so the estimates are still unchecked.

**Blocked:** no 27-10 task. **Deferred:** none.

## 6. Blockers (CMR-0099)

| Item | State now | Next action | Review date |
|---|---|---|---|
| PB7: which maps need the Maps approval | Decided (Q4): every map of a real place | None | Done |
| BL1: 27-15 with real data | Unchanged | Approve the exact download before 27-15 | 29 January 2027 |
| BL2: 27-13 and 27-14 prototypes | Partly better. The technology and the tests are named. | Approve the pilot scope in 27-11, then write the two briefs | 29 January 2027 |
| BL3: 27-16 implementation | Better. Gate 2 has its data model and decisions, but not the interfaces or the tests. | Check all ten gates in 27-12 | 29 January 2027 |
| BL4: legal, clinical and safety claims | Unchanged | Keep them out of first-quarter work | 29 January 2027 |
| PB8 and PB9 | Open | Set a date for each at the monthly review | 29 January 2027 |

## 7. Next work and capacity (CMR-0097)

27-11 chooses the pilot articles. It now also has one real article of each of the seven types on paper, to test A11 (DEC-028). The first estimate did not include this.

| 27-11 | Claude Code (min) | Owner (min) |
|---|---|---|
| Baseline in the [estimate register](estimate-register.md) | 25–40 | 40–75 |
| Seven real articles on paper | 35–60 | 70–140 |
| **Total** | **60–100** | **110–215** |
| With 50% contingency | 90–150 | 165–323 |

These are estimates by Claude Code, without measured times behind them. They assume 5 to 9 minutes of drafting and 10 to 20 minutes of checking for each short article. With contingency, the owner's part is 2.8 to 5.4 hours, so it may not fit in one week of four hours. Limits on the use of Claude Code can stop work at any time (RISK-009). The monthly review on 29 January 2027 needs 20 to 30 minutes more.

**What 27-11 needs from real sources:** reading official web pages for a few facts, with a reference to each. The boundary, station and other files are not downloaded. The owner approves the list of articles and sources before any article is written.

## 8. Decisions by the project owner (CMR-0100)

The owner accepted every recommendation (DEC-031). No backup device has been named yet, so RISK-015 stays open.

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Approve the seven decision records? | All, some, or none | All. Five of them keep a test that can change them. |
| Q2 | Add the risk in section 3 as RISK-015, and the new 27-11 estimate to the register? | Yes, or no | Yes |
| Q3 | Where are real drafts kept until the database exists? | (a) In a folder outside the repository, with a copy on a second device that you choose. (b) On the laptop only. | (a). Please name the kind of device when you have one. Without it, RISK-015 stays open. |
| Q4 | PB7: which maps need the approval for Maps? | (1) Every map of a real place. (2) Simple locator maps in the Wiki are exempt. (3) Each area decides. | (1), as in the [product boundaries](27-02-product-boundaries.md). The pilot then has no real maps. Option 2 stays as the fallback. |
| Q5 | Close 27-10 and start 27-11? | Yes, or keep 27-10 open | Yes. The first step is a list of articles and sources for you to approve. |

An answer approves no installation, prototype, test, download, real data, spending, implementation or release.

## 9. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0091 | A scope note with inclusions, exclusions and approval authority | Approved, section 2 |
| CMR-0092 | An owner and review date for each assumption | Approved, section 3 |
| CMR-0093 | Each dependency with its status | Approved, section 3 |
| CMR-0094 | A risk entry with an owner and trigger | Approved, section 3 |
| CMR-0095 | A record of each decision | Approved, the seven records |
| CMR-0096 | Tasks with measurable outputs | Approved, section 4 |
| CMR-0097 | An estimate with assumptions, limits, contingency and competing work | Approved, section 7 |
| CMR-0098 | A dated checkpoint | Approved, section 5 |
| CMR-0099 | An owner, next action and review date for each blocker | Approved, section 6 |
| CMR-0100 | A recorded approval or rejection | Approved, DEC-031 |
