# Milestone 27-09: Minimum Quality Checks

**Status:** Approved by the project owner on 1 January 2027, with all six recommendations. Milestone 27-09 is closed. See DEC-030 in the [decision log](decision-log.md).

**Version:** 1

**Tasks:** CMR-0081 to CMR-0084, CMR-0087 and CMR-0090 in the [27-09 task list](milestones/2027-H1-parents-02.md#parent-27-09). CMR-0085, CMR-0086, CMR-0088 and CMR-0089 wait for something that runs.

**Prepared:** 1 January 2027 by Claude Code, from repository documents only.

This document defines the smallest set of automatic checks for the first Wiki data and articles. The checks follow the [data slice](27-07-data-slice.md) (rules R1 to R26) and the [editorial rules](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#11-articles-of-the-first-wiki) (E1 to E24). It defines checks. It adds no check code to the repository.

**A check can find a mistake, but it cannot prove that a fact is true.** Only a person can compare a claim with its source.

## 1. Result

- **Checks:** 28, each with a pass rule and a result.
- **Examples:** [good and bad examples](27-09-good-and-bad-examples.md) for every check. All 41 planted mistakes were caught, and the good data passed.
- **Too old:** a review period for each kind of fact (section 4). This closes gap DG16.
- **New risk:** text that must be removed for privacy reasons is hard to remove from a public Git repository (section 6). 27-10 must consider it before it decides where articles are stored.

## 2. What quality means (CMR-0081)

| Measure | Question | How it is measured | What it does not say |
|---|---|---|---|
| Correctness | Does the claim say what its source says? | Share of claims that a person compared with the source | That the source is right |
| Completeness | Are the required facts there? | Required facts with a value, and those that say "Unknown" | That everything in the real world is covered |
| Consistency | Do the records agree with each other and with the rules? | Number of problems found by the checks | That the facts are true |
| Freshness | Was the fact checked recently enough? | Share of claims inside their review period | That nothing has changed since then |
| Origin and rights | Do we know where it comes from, and may we use it? | Share of claims with a source, a place in it and a rights decision | That the licence was read correctly |
| Confidence | Not measured | No number. The evidence word and the reason are shown (DEC-019). | |

Each measure is reported alone. There is no total score, because a good result in one could hide a bad result in another.

## 3. The checks (CMR-0083)

**Results**

- **Stop:** the record or article cannot be accepted, imported or published.
- **Look:** a person decides. It may be correct.
- **Notice:** readers or editors see a message. Nothing stops.

### Structure

| ID | Passes when | Rule | Result |
|---|---|---|---|
| K1 | Every thing has a type from the list | R1 | Stop |
| K2 | Every thing has the parts that R1 requires: a name, a municipality and a state, or a level for areas | R1 | Stop |
| K3 | A number has a unit. A population has a date and an area. | R18 | Stop |
| K4 | Evidence and state use only the words in Data Standards | R26 | Stop |

### Identifiers

| ID | Passes when | Rule | Result |
|---|---|---|---|
| K5 | An identifier has the right form and is used once | R2 | Stop |
| K6 | An old identifier points to a thing that exists | R2 | Stop |
| K7 | No two things of one type share an official name | R2 | Look |

The form in K5 follows the proposal that 27-10 decides.

### References and relationships

| ID | Passes when | Rule | Result |
|---|---|---|---|
| K8 | Every thing and source that a claim names exists | R10, R13 | Stop |
| K9 | A relationship joins allowed types and is stored once | R6, R7 | Stop |
| K10 | An area has one higher area, and no area is inside itself | R8 | Stop |
| K11 | Positions in a list are used once. Distances do not go down. | R9 | Stop for positions, look for distances |

### Origin and evidence

| ID | Passes when | Rule | Result |
|---|---|---|---|
| K12 | A claim has a source and the place in it, or is "Unverified" or "Unknown" | R12, R14 | Stop |
| K13 | Every source has a rights decision | R13 | Stop |
| K14 | A Verified claim names a person and a date. The person is not an AI tool. | R15, E20 | Stop |
| K15 | A Disputed claim has two or more positions, each with a source, and a reason | R16 | Stop |
| K16 | No calculated value is stored | R17 | Stop |
| K28 | One fact does not have two values for the same time, unless it is Disputed | R11, R16 | Stop |

### Dates and states

| ID | Passes when | Rule | Result |
|---|---|---|---|
| K17 | Every date exists, has an allowed form and is not empty | R20, R21 | Stop |
| K18 | An end is not before its start | R22 | Stop |
| K19 | No source was read before it was published. No claim was checked before its source was read. No check is in the future. | R19 | Stop |
| K20 | Each change of state is allowed, and the states have no gap or overlap | R26 | Stop for a change that is not allowed, look for a gap |
| K21 | The claim is inside its review period | Section 4 | Notice |

### Versions

| ID | Passes when | Rule | Result |
|---|---|---|---|
| K22 | Versions are in order. Each one has its details and can be shown again. | R23, R25 | Stop |

### Articles

| ID | Passes when | Rule | Result |
|---|---|---|---|
| K23 | The required parts are there, or say "Unknown" | E5, E6 | Stop |
| K24 | Every factual statement uses a claim, and no claim is without a source | E8, E10 | Stop. In an article that already needs correction, a notice for a claim that lost its source (DEC-038). |
| K25 | The title is used once in its language, and every link works | E7, E19 | Stop |
| K26 | The notice and the "Disputed" word match the claims | Finding F7 | Stop |
| K27 | A picture has all its details, and an illustration is not evidence | E13, E14 | Stop |

**When they run**

| Moment | Checks |
|---|---|
| Before an article goes to review, and again before it is published | All |
| During an import (27-15) | K1 to K22 and K28 |
| Once a month | K8, K21 and K25, on everything published |

A draft can have problems. They are listed, and they stop only the next step.

**What no check finds:** a wrong number that looks right, a source that is wrong, a bad translation, or a sentence that says more than its claim. The reviewer looks for these.

## 4. When information is too old (CMR-0081 and CMR-0084)

| Kind of fact | Check again after |
|---|---|
| State in time, and who manages it | 12 months |
| Names, codes, relationships, lists, length, platforms and what it crosses | 24 months |
| Population, area and level | 24 months, to see whether a newer official edition exists |
| A fact that has ended, or a past event | No period. Only when a source changes or somebody reports a mistake. |

- The period starts on the day of the last check. The day exactly 12 or 24 months later is still inside it.
- "Too old" is worked out each time and never stored.
- An old check does not change the evidence word. Readers see "Last checked on" with the date, and a notice that a new check is due.
- A claim can be checked early if its source changes.

**These periods are judgements, not measurements.** No source was found that gives a better figure. The first real articles will show how much work they cause.

## 5. When something goes wrong (CMR-0084)

| Problem | What CMR does | What the reader sees |
|---|---|---|
| A fact is missing | Records "Unknown" | "Unknown", never an empty space or zero |
| A check is overdue | Lists it for the next review | The date of the last check, and a notice |
| Two sources disagree | Stops the article until the claim is "Disputed" or settled | Both positions and the reason |
| A source website does not answer | Keeps the claim. Looks again at the next monthly run. After two failures, a person decides. | The reference and the date when it was read |
| A source is withdrawn | The claim becomes "Provisional", "Unverified" or "Unknown" (R26) | The new word. If no source is left, E10 applies. |
| An imported file is damaged or has one record that fails a "stop" check | Imports nothing from the file. The earlier data stays. A report names each problem. | No change |
| A published article later fails a "stop" check | The article changes to "needs correction" | A notice. A harmful statement is hidden at once (E23). |
| A check itself fails to run | Counts as not passed | No change |

## 6. Privacy and security review (CMR-0087)

This review covers a local, small Wiki with text and made-up or approved public data. It has no accounts, public contributions or website. A public release needs a new review.

| Risk | What reduces it | State |
|---|---|---|
| Names or private details of people get into the text, for example from old documents | The slice stores no personal data. The reviewer looks for it. Automatic checks cannot find it reliably. | Reduced |
| A reviewer's name becomes public | The reviewer chooses a role or a name. Never an email address. | Reduced |
| A picture shows a face or a number plate | There are no pictures in the slice. E14 requires a check first. | Reduced |
| **Removed text stays in old copies.** Deleting a file from Git does not delete it from the history or from other people's copies. | Keep article text and review records out of the public repository until 27-10 decides where they are stored. Backups need a removal step too. | **Open, 27-10** |
| A source file contains harmful code or formulas | Treat every file as plain data. Never run anything from it. Show its text only as text. Limit the size. | Open, 27-15 |
| A source contains instructions meant for an AI tool | Claude Code treats source text as data, and a person reviews every claim | Reduced |
| A link leads to a harmful page | Only reviewed sources are linked. The page shows where the link goes. | Reduced |
| A report from a check copies private text | Reports give the identifier and the check, and not the text | Rule for 27-13 and 27-15 |
| Somebody changes data without review | Every version has an author, reviewer and reason (K22). Access rights need a real system. | Open, 27-16 |
| Passwords or keys are stored with the data | The first work needs none | Reduced |

**How long records are kept:** versions stay as long as the article exists. Text removed under E24 is not kept. Any other period is decided before the first public release.

## 7. Existing tools

The repository already has [data checks for shapes and datasets](../development/DATA_QUALITY_AND_GEOSPATIAL_TOOLKIT.md) and a [network check](../development/NETWORK_MOBILITY_VALIDATOR.md). They test map shapes and networks. They do not know about claims, sources, versions or articles, so they do not replace these checks.

One difference must be settled before they are used on Wiki data. The existing tool accepts "stale" and "unavailable" as evidence words. Data Standards does not have them (DEC-019). This document changes no tool.

## 8. Quality decision (CMR-0090)

| Question | Answer today |
|---|---|
| Do the rules of 27-07 and 27-08 have checks? | Yes, where a computer can test them. R3, R4, R5 and R24, and most writing rules, need a person. |
| Do the checks find planted mistakes? | Yes, all 41, in a temporary test with made-up data |
| Is the quality of real data known? | **No.** No real data was checked. |
| Can 27-13 and 27-15 use this list? | Yes, as their list of required checks |

**Limits**

- The examples and the test script have the same author. An independent mistake in a rule could stay hidden.
- K24 can test that a statement uses a claim. It cannot test that the words match it.
- Speed and large amounts of data were not tested.
- Map shapes are out, as in the slice.

## 9. Decisions by the project owner

The owner accepted every recommendation (DEC-030).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Accept the 28 checks and their results as version 1? | Yes, or with changes | Yes. Later work can add checks. |
| Q2 | Accept the review periods in section 4? | Yes, shorter, or longer | Yes, for the first articles. Look again when real review time is known. |
| Q3 | What happens if one record in an imported file fails? | (a) Import nothing from the file. (b) Import the good records only. | (a). The first imports are small, and a half import is harder to understand. |
| Q4 | Keep article text and review records out of the public repository until 27-10 decides where they are stored? | Yes, or no | Yes. Removed text would otherwise stay in the Git history. Made-up examples can stay. |
| Q5 | Keep the good and bad examples as the required tests for 27-13 and 27-15? | Yes, or write new ones | Yes. New cases can be added. |
| Q6 | Close 27-09 and start 27-10, the decision records? | Yes, or keep 27-09 open | Yes. 27-10 is documentation only. |

An answer approves no check code, real data, import, prototype or publication.

## 10. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0081 | Each measure is defined and explained | Approved, sections 2 and 4 |
| CMR-0082 | Versioned examples that lead back to the rules | Approved, in the examples |
| CMR-0083 | Repeatable checks that fail on planted mistakes | Approved as a specification, section 3. The temporary test passed. Repository code waits for 27-13 and 27-15. |
| CMR-0084 | Each failure has a safe and clear result | Approved as a specification, section 5 |
| CMR-0087 | A review with measures and open risks | Approved, section 6 |
| CMR-0090 | A quality decision that leads back to evidence | Approved, section 8 |
| CMR-0085, CMR-0086, CMR-0088, CMR-0089 | Something that runs | Not started. Planned with 27-15, 27-17 and 27-19. |
