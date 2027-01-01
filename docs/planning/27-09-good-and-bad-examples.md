# Milestone 27-09: Good and Bad Examples

**Everything on this page is made up.** It shows what each check in [minimum quality checks](27-09-quality-checks.md) must accept and must catch.

**Status:** Approved by the project owner on 1 January 2027 (DEC-030).

**Version:** 1

**Prepared:** 1 January 2027 by Claude Code.

## 1. How the examples were tested

A small temporary script, outside the repository, ran all 28 checks on each example. It used 1 January 2027 as today. The script is not a CMR tool and is not kept. 27-13 and 27-15 must repeat these tests with their own code.

| Group | Examples | Result |
|---|---|---|
| Good | The made-up data from [27-07](27-07-made-up-examples.md) and the articles from [27-08](27-08-example-articles.md), with one made-up picture record. Three claims were checked twice, and the test needed a date for the second check: 15 January 2026 for A14, and 22 January 2026 for A6 and A7. | No check reports anything |
| Borderline | 7 cases that are only just allowed | No check reports anything |
| Bad | 41 cases with one planted mistake each | The expected check reports every one |

## 2. Borderline examples, which must pass

| ID | Case | Check at its limit |
|---|---|---|
| G1 | A state was last checked exactly 12 months ago | K21 |
| G2 | A count has the same first and last day | K18 |
| G3 | A name starts and ends in the same year | K18 |
| G4 | A source was published on the day it was read | K19 |
| G5 | A date is 29 February 1952, in a leap year | K17 |
| G6 | The platforms were counted 23 months ago | K21 |
| G7 | A state that ended in 1952 was last checked in 2020 | K21 |

## 3. Bad examples, which must be caught

Each one changes one thing in the good data.

| ID | Planted mistake | Must be caught by | Also reported by |
|---|---|---|---|
| B1 | A thing has the type "Ferry" | K1 | none |
| B2 | Apeadeiro do Fim has no name | K2 | none |
| B3 | The length of the bridge is "212", without a unit | K3 | none |
| B4 | A population has no area | K3 | none |
| B5 | The evidence word is "Probably" | K4 | none |
| B6 | Two things have the same identifier | K5 | none |
| B7 | An identifier contains the letter "o" | K5 | none |
| B8 | An old identifier points to one that does not exist | K6 | none |
| B9 | A second bridge has the same official name | K7 | none |
| B10 | A claim names source S99 | K8 | none |
| B11 | A bridge carries a town | K9 | none |
| B12 | The same relationship is stored twice | K9 | none |
| B13 | A parish is part of two higher areas | K10 | none |
| B14 | Two areas are each part of the other | K10 | none |
| B15 | Two exits have position 2 | K11 | none |
| B16 | The distance goes down from 3.4 to 1.2 km | K11 | none |
| B17 | A Provisional claim has no source | K12 | none |
| B18 | A source is named without a place in it | K12 | none |
| B19 | A source has no rights decision | K13 | none |
| B20 | A Verified claim names no reviewer | K14 | none |
| B21 | The reviewer is "Claude Code" | K14 | none |
| B22 | A Disputed claim has one position | K15 | none |
| B23 | The change in population is stored as a claim | K16 | none |
| B24 | A date is 30 February 1952 | K17 | none |
| B25 | A date is empty | K17 | K20 |
| B26 | A name ends in 1880 and starts in 1890 | K18 | none |
| B27 | A source was read before it was published | K19 | none |
| B28 | A claim was checked on 7 January 2028 | K19 | none |
| B29 | A removed bridge is in use again | K20 | none |
| B30 | Two states leave a gap of a year | K20 | none |
| B31 | A state was last checked on 31 December 2025 | K21 | none |
| B32 | Version 2 has no reason | K22 | none |
| B33 | Version 3 comes directly after version 1 | K22 | none |
| B34 | A road article has no points in order | K23 | none |
| B35 | An article shows the market story, which has no source | K24 | none |
| B36 | A link leads to an article that does not exist | K25 | none |
| B37 | Two articles are called "Amostra" | K25 | none |
| B38 | The notice says "disputed", but no claim is | K26 | none |
| B39 | A picture has no description | K27 | none |
| B40 | An illustration is used as evidence | K27 | none |
| B41 | Two lengths, 212 m and 230 m, at the same time | K28 | none |

Sometimes one mistake also breaks a second rule. The last column shows that.
