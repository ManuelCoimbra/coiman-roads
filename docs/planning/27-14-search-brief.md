# Milestone 27-14: Wiki Search Brief

**Status:** Approved by the project owner on 1 January 2027, before any code was written. See DEC-037 in the [decision log](decision-log.md). A later change to DEC-037 lets the code start before the screen reader test of 27-13. DEC-038 changes M4: "e" before a number is part of a code. It also adds the parish or the nearest place to results that look the same. Milestone 27-14 was closed on 2 January 2027 (DEC-039).

**Version:** 1

**Tasks:** CMR-0131 in the [first-quarter tasks](27-03-first-quarter-tasks.md). Section 3 also gives the rules for CMR-0132 and CMR-0134. The rest of the brief plans CMR-0133 and CMR-0135 to CMR-0140.

**Prepared:** 1 January 2027 by Claude Code. **Owner:** CMR project owner.

## 1. Purpose

The [first prototype](../../prototypes/wiki-reader/README.md) already finds five articles by name, old name and code. It has no similar names, no things without an article and no speed test. This test answers three questions:

1. Can a reader tell similar names apart and choose the right one?
2. Are simple matching rules enough for the pilot, without a separate search engine? This is decision TD7 in the [technology review](27-06-technology-review.md).
3. Does search stay fast when the Wiki grows far beyond the 20 pilot articles?

A mockup cannot answer these, because they depend on real searches, real order and measured time.

## 2. Scope

| Included | Not included |
|---|---|
| All seven types of thing, with or without an article | Addresses, coordinates, "near me" and external search services |
| Current names, old names, other names and codes | Words inside the text of articles |
| Type and municipality as extra words, such as "ponte amostra" | Filters, sponsored results and personal results |
| Messages for an empty, unclear or very long search, or one without a result | Search history. No search is stored or sent. |
| The made-up content of 27-13, and generated names for the speed test | Real names and the real drafts |
| Portuguese | English page. English names are found if they have a source. |

**Reader tasks:** find a thing by a name I know, by an old name, by a code, or by only a part of the name. Choose between similar names. Understand why there is no result.

## 3. Rules

### Matching (CMR-0132)

| ID | Rule | Example with made-up names |
|---|---|---|
| M1 | Capital letters and accents do not matter. | "estacao" finds "Estação de Vila Amostra" |
| M2 | In codes, spaces and hyphens do not matter. Zeros stay. | "ex12" and "EX-12" find `EX 12`. "904" does not find `0904`. |
| M3 | Every word must match the start of a word, in any order. | "exemplo são" finds "Ponte de São Exemplo" |
| M4 | Small words do not matter: "de", "da", "do", "das", "dos", "e". | "ponte são exemplo" finds "Ponte de São Exemplo" |
| M5 | Old names and other names count. The result says which one matched. | "Amostra-Rio" finds the station, with "Antes: Amostra-Rio" |
| M6 | The type and the municipality count, but less than a name. | "túnel amostra" finds both tunnels |
| M7 | A name without a source is not found. | "Sample Town" finds nothing |
| M8 | If nothing is found, one typing mistake is allowed for words of five letters or more. It is shown as a suggestion and never as a result. | "Amsotra" gives "Será que procura: Amostra?" |

### Results and order (CMR-0134)

Each result shows the name, type and municipality. A thing that is closed, removed or never opened says so. The result also shows the matched old name or code, and says when there is no article yet.

1. The whole name or code is the same.
2. A name starts with the search.
3. All words are in a name.
4. Words are also in the type or the municipality.

At each step, a current name comes before an old one. After that, a thing with an article comes before one without, and then the order is alphabetical. At most 20 results are shown, with the total number.

These rules are a small part of the [search specification](../SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md), which stays the owner of the full requirements.

## 4. Pass criteria

| ID | Criterion | Task | Checked by |
|---|---|---|---|
| H1 | At least 40 searches with expected results are written before the search code. Each rule has at least two, and at least ten expect no result or only a suggestion. | 0133 | Test |
| H2 | Every expected first result is first. Failures are listed. | 0136 | Test |
| H3 | Two things with one name can be told apart from the result alone. | 0134 | Test and owner |
| H4 | An empty, unclear or very long search, and one without a result, give a clear message and a next step. | 0137 | Test and owner |
| H5 | Everything works by keyboard. A screen reader hears the number of results. Text can be enlarged to 200%. | 0138 | Test, browser and owner |
| H6 | 95 of 100 searches take less than 50 milliseconds, with 20 and with 2,000 things. 10,000 things are measured without a limit. | 0139 | Measurement |
| H7 | The size of the search file is recorded for 20, 2,000 and 10,000 things. | 0139 | Measurement |
| H8 | No search leaves the computer or is stored. | 0135 | Test and browser |
| H9 | Without scripts, the search page leads to the list of all names. | 0135 | Test |

The limit of 50 milliseconds is a judgement. It is short enough to feel immediate.

The test succeeds if it answers the three questions, even when a criterion fails.

## 5. How it is built

- **Where:** a search page is added to `prototypes/wiki-articles/`, the [27-13 prototype](../../prototypes/wiki-articles/README.md). It uses the same made-up content and pages.
- **How:** the build writes one small file with names, codes, types and municipalities. The search runs in the reader's browser. Article pages stay without scripts.
- **Why in the browser:** it needs no server or database, and no search is sent. [ADR-0005](../architecture/adr-0005-article-pages.md) allows scripts for search.
- **Packages:** the same 11 as in 27-13. No download is needed.
- **Storage:** a few megabytes for generated test names, which are not stored in Git. Free space is about 221 GB.
- **Licence:** Apache-2.0, as the rest of the prototype.
- **Order:** the code starts before the screen reader test of 27-13 (change to DEC-037). The article pages do not change, so the owner still tests the pages that were reviewed.

**What it cannot say:** whether the search built into PostgreSQL is good enough, because there is no database before 27-15. TD7 gets one of two answers: "no search engine is needed for the pilot", or "test the database search in 27-15".

## 6. Prototype conditions

| Condition from the [supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) | How it is met |
|---|---|
| 1. Purpose, owner, scope and criteria | Sections 1, 2 and 4 |
| 2. Needed to test an assumption | Section 1. It tests TD7. |
| 3. Workspace, packages and storage | Section 5 |
| 4. Made-up data only | Section 2 |
| 5. Local and isolated | It runs on this laptop only and needs no network. |
| 6. No effect on other systems or data | Everything stays in the prototype folder. |
| 7. Tests, limits, clean-up and rollback | Sections 4, 5 and 7 |
| 8. Labelled experimental | Every page keeps the label of 27-13. |

They are met, because the owner approved this brief.

## 7. Limits, clean-up and estimate

- **Limits:** made-up names say little about real spelling, real readers or phones. The speed is measured on one laptop.
- **Clean-up:** the search file and the generated names can be made again.
- **Rollback:** remove the search page and its files. The article pages do not depend on them.
- **Stop rule:** stop and ask if the work needs another package, a server, a database or real data, or takes more than two hours of Claude Code time.

| Estimate | Claude Code (min) | Owner (min) |
|---|---|---|
| Brief, search and results | 35–70 | 30–45 |
| With 50% contingency | 53–105 | 45–68 |

These are the figures in the [estimate register](estimate-register.md).

## 8. Decisions by the project owner

The owner accepted every recommendation (DEC-037).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Accept the purpose, scope and criteria? | Yes, or change some | Yes |
| Q2 | Accept the matching rules M1 to M7 and the order? | Yes, or change some | Yes |
| Q3 | What happens with a typing mistake (M8)? | (a) Only a suggestion, when nothing is found. (b) Mixed with the results. (c) Nothing. | (a). Readers get help, and a guess never looks like an answer. |
| Q4 | Does search look inside the text of articles? | (a) No, only names, codes, type and municipality. (b) Yes. | (a) for the pilot. With 20 articles, names are enough, and results stay easy to explain. |
| Q5 | Where is it built? | (a) In the 27-13 prototype. (b) In a new folder. | (a). It avoids a second copy of the same content. |
| Q6 | When does the code start? | (a) After your screen reader test. (b) Now. | (a). The pages that you test stay the same. |

An answer approves no Wiki application, real data, other package, deployment, public access or release.
