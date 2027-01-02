# Milestone 27-08: Article Families and Editorial Rules

**Status:** Approved by the project owner on 1 January 2027, with all eight recommendations. Milestone 27-08 is closed. See DEC-029 in the [decision log](decision-log.md).

**Version:** 1

**Tasks:** CMR-0071 to CMR-0075 and CMR-0080 in the [27-08 task list](milestones/2027-H1-parents-02.md#parent-27-08). CMR-0076 to CMR-0079 wait for an application or real articles.

**Prepared:** 1 January 2027 by Claude Code, from repository documents only. The [example articles](27-08-example-articles.md) are made up.

**Moved on 2 January 2027:** rules E1 to E24 are now in section 11 of the [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#11-articles-of-the-first-wiki), which owns them (DEC-039). This page keeps the record of the milestone.

This work says which articles the first Wiki can have, what each one contains, and how it is written, checked, published and corrected. It builds on the [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) and uses the types and rules (R1 to R26) of the [first data slice](27-07-data-slice.md).

## 1. Result

- **Articles:** five families with seven templates, one for each type of thing in the slice.
- **Rules:** 24 editorial rules, E1 to E24.
- **Two points found on the way:** one rule of the slice needed an exception (rule E24), and a tunnel that never opened belongs to What If? and not to the Wiki (E3).
- **Publication today:** defer. No real article exists (section 9).

## 2. Article families (CMR-0071)

These rules moved to the [Wiki specification, section 11.1](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#111-article-families).

## 3. Structure of an article (CMR-0072)

These rules moved to the [Wiki specification, section 11.2](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#112-structure-of-an-article).

## 4. What readers see (CMR-0072)

These rules moved to the [Wiki specification, section 11.3](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#113-what-readers-see).

## 5. Links between articles (CMR-0074)

These rules moved to the [Wiki specification, section 11.4](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#114-links-between-articles).

## 6. Review and correction

These rules moved to the [Wiki specification, section 11.5](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#115-review-and-correction).

## 7. Sources for the examples (CMR-0073)

Every factual statement in the example articles names its claim, source and place. The sources are made up and come from 27-07, with one addition for the tunnel. One of them, S8, has no known publication date, so it shows the date when it was read.

No real source was collected, because 27-08 has no real articles. The real candidates, their licences and their limits are in the [27-05 evaluations](27-05-source-evaluations.md). 27-11 links them to real articles.

## 8. The reader's path (CMR-0075)

The [existing prototype](../../prototypes/wiki-reader/README.md) already shows the path from search to article, source and related article. Its 130 tests passed again on 1 January 2027. One of them checks that no link leads to a missing page.

| Reader's task | Evidence |
|---|---|
| Find an article by name, old name or code | Passed in the prototype, C5 |
| Open the source of a statement, and return to the search | Passed, C1 |
| Go to a related article | Passed, no link without a page |
| See what changed and why | Passed, C3 |
| Understand a dispute | Passed, C4 |
| Find nothing, and continue | Passed, C5 |
| Find a thing that has no article | Passed in [27-13 and 27-14](../../prototypes/wiki-articles/README.md) |
| Choose between two things with one name | Passed in [27-13 and 27-14](../../prototypes/wiki-articles/README.md) |

**Differences from these rules:** the prototype shows claims without a source, has an article state called "disputed", has no tunnel, line or area articles, and includes a ferry. It was a test of ideas, so it does not change. 27-13 follows these rules.

## 9. Publication evidence (CMR-0080)

Before an article is published, its record must show:

| Question | Needed for "go" |
|---|---|
| Coverage | Required parts are complete or say "Unknown" |
| Source quality | Every claim has a source with a recorded rights decision. The number of claims by evidence word is known. |
| Review | A person compared every claim with its source. Name or role, and date. |
| Languages | Which versions exist and when each was reviewed |
| Corrections | Readers have a way to report a mistake, and somebody answers |
| Limits | What the article does not cover |
| Permission | The licence of the text is decided, and the owner approved publication |

**Result today: defer.** There is no real article, no way to report a mistake, no licence for article text and no approval to publish. None of this blocks 27-09 or 27-10.

## 10. Decisions by the project owner

The owner accepted every recommendation (DEC-029).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Accept the five families, seven templates and their contents? | Yes, or with changes | Yes. 27-11 tests them with real articles on paper. |
| Q2 | How are things from the past treated? This changes the plan in 27-04, which kept a "historical subject" template. | (a) Their normal template, with dates. (b) A separate template. | (a). A removed bridge has the same facts as a working one. |
| Q3 | May a claim without a source be published? | (a) No. (b) Yes, marked "No source". | (a). It is the safer rule for a new Wiki. |
| Q4 | How is a correction shown? | (a) A word beside the claim that opens the earlier wording. (b) Only in the history. | (a), for corrections that change the meaning |
| Q5 | May text be removed from old versions for privacy or legal reasons? | (a) Yes, as an exception to R25. (b) No. | (a). Without it, a privacy mistake would stay public. |
| Q6 | Tell readers when AI tools helped to write an article? | Yes, or no | Yes. It is honest, and it says that a person reviewed the text. |
| Q7 | When is the licence of article text decided? | In 27-11, or now | In 27-11, before the first real article. CC BY 4.0, used for the documentation, is the first candidate. |
| Q8 | Close 27-08 and start 27-09, the quality checks? | Yes, or keep 27-08 open | Yes. 27-09 is planned as definitions only. |

The rules stayed here until 27-13 had tested them. They are now in the Wiki specification.

An answer approves no real article, source use, publication, prototype or implementation.

## 11. Limits

- No real article was written. Assumption A11 is still unverified.
- The size of an article and the time to review it are not known. 27-11 should measure both.
- The legal side of E22 and E24 was not researched. They are editorial rules, not legal advice.
- When information is too old is decided in 27-09 (gap DG16).

## 12. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0071 | A matrix of mandatory, optional and excluded content | Approved, section 2 |
| CMR-0072 | A content specification with an example for each type | Approved, sections 3, 4 and 6, and the examples |
| CMR-0073 | Every sample claim links to dated source evidence | Approved, section 7. Made-up sources only. |
| CMR-0074 | Relationship examples pass uniqueness and broken-link checks | Approved, section 5. A temporary script checked the examples. |
| CMR-0075 | A testable prototype without dead ends | Approved, section 8. 27-13 and 27-14 tested the two new tasks. |
| CMR-0080 | Evidence for a go, defer or reject decision | Approved, section 9. Result: defer. |
| CMR-0076 to CMR-0079 | An application or real articles | Not started. Combined with 27-16. |
