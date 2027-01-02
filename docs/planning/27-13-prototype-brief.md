# Milestone 27-13: Second Wiki Prototype Brief

**Status:** Approved by the project owner on 1 January 2027, before any code was written. See DEC-036 in the [decision log](decision-log.md). A later change to DEC-036 replaces Narrator with NVDA for D12 and Q5. Milestone 27-13 was closed on 2 January 2027 (DEC-039).

**Version:** 1

**Task:** CMR-0121 in the [first-quarter tasks](27-03-first-quarter-tasks.md). This brief also plans CMR-0122 to CMR-0130.

**Prepared:** 1 January 2027 by Claude Code. **Owner:** CMR project owner.

## 1. Purpose

The [first prototype](../../prototypes/wiki-reader/README.md) showed that readers can see the source of each statement in short articles. It did not test the rules that were approved later. This second prototype answers four questions:

1. Can pages be built ahead of time and read without scripts ([ADR-0005](../architecture/adr-0005-article-pages.md))?
2. Do the approved templates, states and checks work together in real code ([27-08](27-08-article-families.md), [27-09](27-09-quality-checks.md))?
3. Does a long article stay readable, with many more statements than the 20 tested before?
4. Can a person who uses a screen reader or only a keyboard do the same tasks?

A mockup cannot answer these, because they depend on built pages, running checks and real reading tools.

## 2. Scope

| Included | Not included |
|---|---|
| Made-up articles in Portuguese, at least one for each of the seven templates, and one for a closed thing | Real places, sources or people. The eight real drafts stay outside the repository. |
| One made-up article with at least 60 statements | Pictures and maps |
| Pages built ahead of time | A server, a database or an editor |
| A list of all things, including those without an article | Search by typing. 27-14 tests it. |
| A page to choose between two things with one name | Accounts, comments and error reports from readers |
| History, and a comparison of two versions | English version and final visual design |
| The checks K1 to K28, run before the pages are built | Checks that run every month |

The made-up articles start from the [27-08 examples](27-08-example-articles.md), translated into Portuguese. Their origin is CMR, under the documentation licence (CMR-0122).

## 3. Pass criteria

| ID | Criterion | Task | Checked by |
|---|---|---|---|
| D1 | With scripts turned off, a reader can read an article, its sources and its links. | 0123 | Test and browser |
| D2 | When one shared statement changes, every page that shows it changes after the next build. | 0123 | Test |
| D3 | Each template shows its required parts, or "Unknown". | 0123 | Test |
| D4 | The long article has a list of its sections. It has no sideways scrolling at 320 pixels wide. | 0123 | Test and browser |
| D5 | Every link leads to a page. A thing without an article is plain text in articles. The list says that it has no article yet. | 0124 | Test |
| D6 | A reader can choose between two things with the same name. | 0124 | Test and owner |
| D7 | Every statement opens its source, with the place in it. Each evidence word is shown and explained. | 0125, 0127 | Test and owner |
| D8 | Two versions can be compared, with the reason for the change. | 0126 | Test and owner |
| D9 | A correction, a dispute, an overdue check and "needs correction" are shown in words, not only in colour. | 0127 | Test and owner |
| D10 | The checks report nothing for the good examples and the 7 borderline ones, and report all 41 bad ones. A "stop" result prevents the build. | 0127 | Test |
| D11 | All tasks work by keyboard. The automatic accessibility check finds no problem. Text can be enlarged to 200%. | 0128 | Test and browser |
| D12 | The owner completes five tasks with the Windows screen reader. | 0128 | Owner |
| D13 | The built pages contact no other computer. Every page says that it is experimental and made up. | 0129 | Test and browser |
| D14 | The packages have no serious known weakness without an answer. | 0129 | `npm audit` |

The prototype succeeds if it answers the four questions, even when a criterion fails. Failures are recorded, not hidden.

**The five tasks for D12:** find an article in the list, hear its introduction, open one source, return to the text, and find out why a statement is disputed.

## 4. Workspace and packages

- **New folder:** `prototypes/wiki-articles/`. The first prototype stays as it is.
- **Why not extend the first one:** it builds pages in the browser and uses an older content model. Small parts may be copied after a check, each with a note. This is the trigger of RISK-011, so the experimental label stays.
- **Technology:** TypeScript, React and Vite, as in [ADR-0006](../architecture/adr-0006-tools-and-versions.md). React can already build pages ahead of time, so no new package is needed.
- **Packages:** the same 11, in the same exact versions, as in the [first brief](wiki-prototype-brief.md), section 4. Install scripts stay off.
- **Storage:** the first prototype's packages use 124 MB on this laptop. Allow up to 400 MB. About 221 GB is free.
- **Network:** used only for the packages and for `npm audit`. The audit sends the list of packages to the npm registry, and no CMR data.
- **Code licence:** Apache-2.0, as for the first prototype. DEC-008 asks the owner to confirm it again before the first product code. This is a prototype and not product code, but Q3 confirms it now.

## 5. Prototype conditions

| Condition from the [supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) | How it is met |
|---|---|
| 1. Purpose, owner, scope and criteria | Sections 1 to 3 |
| 2. Needed to test an assumption | Section 1. It tests ADR-0005 and a part of assumption A6. |
| 3. Workspace, packages and storage | Section 4 |
| 4. Made-up data only | Section 2 |
| 5. Local and isolated | It runs on this laptop only. Section 4 lists the network use. |
| 6. No effect on other systems or data | Everything stays in its own folder. The real drafts are not read. |
| 7. Tests, limits, clean-up and rollback | Section 6 |
| 8. Labelled experimental | D13 and the README of the folder |

They are met when the owner approves this brief.

## 6. Tests, limits and clean-up

- **Tests:** automatic tests for the criteria, then a check in a browser, then the owner's review. The 139 repository tests, the documentation audit and the 130 tests of the first prototype must still pass.
- **Limits:** the result says nothing about real content, speed with many articles, security or public use. One person with one screen reader is a small test.
- **Clean-up:** packages and built pages can be made again. They are deleted only with the owner's approval.
- **Rollback:** remove the folder. Nothing else depends on it.
- **Stop rule:** stop and ask if the work needs another package, a server or real data, if `npm audit` finds a serious weakness, or after two hours of Claude Code time.

| Estimate | Claude Code (min) | Owner (min) |
|---|---|---|
| Brief, prototype and results | 35–70 | 40–60 |
| With 50% contingency | 53–105 | 60–90 |

The range for Claude Code is the one in the [estimate register](estimate-register.md). The owner's range there is 30–45 minutes. It is higher here because of the screen reader test.

## 7. Decisions by the project owner

The owner accepted every recommendation (DEC-036).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Accept the purpose, scope and criteria? | Yes, or change some | Yes |
| Q2 | Which content does it use? | (a) Made-up articles only. (b) Also the real drafts, kept outside the repository. | (a). The code will be public, and the real drafts are mostly unchecked. Made-up articles can also contain every kind of problem. |
| Q3 | Use a new folder, the same 11 packages and Apache-2.0? | Yes, or extend the first prototype | Yes |
| Q4 | May Claude Code download the packages and run `npm audit`? | Yes, or no | Yes |
| Q5 | Who does the screen reader test? | (a) The owner, with Narrator, which is part of Windows, and a short guide. (b) Nobody. D12 is then "not tested". | (a). About 10 minutes. Claude Code cannot hear the result. |
| Q6 | Build it after this approval, and keep it uncommitted until the owner has reviewed it? | Yes, or only approve the brief | Yes |

An answer approves no Wiki application, real data, deployment, public access or release.
