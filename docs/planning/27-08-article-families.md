# Milestone 27-08: Article Families and Editorial Rules

**Status:** Approved by the project owner on 1 January 2027, with all eight recommendations. Milestone 27-08 is closed. See DEC-029 in the [decision log](decision-log.md).

**Version:** 1

**Tasks:** CMR-0071 to CMR-0075 and CMR-0080 in the [27-08 task list](milestones/2027-H1-parents-02.md#parent-27-08). CMR-0076 to CMR-0079 wait for an application or real articles.

**Prepared:** 1 January 2027 by Claude Code, from repository documents only. The [example articles](27-08-example-articles.md) are made up.

This document says which articles the first Wiki can have, what each one contains, and how it is written, checked, published and corrected. It builds on the [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) and uses the types and rules (R1 to R26) of the [first data slice](27-07-data-slice.md).

## 1. Result

- **Articles:** five families with seven templates, one for each type of thing in the slice.
- **Rules:** 24 editorial rules, E1 to E24.
- **Two points found on the way:** one rule of the slice needed an exception (section 6), and a tunnel that never opened belongs to What If? and not to the Wiki (E3).
- **Publication today:** defer. No real article exists (section 9).

## 2. Article families (CMR-0071)

| Family | Templates | Type in the slice |
|---|---|---|
| Roads | Road | Road |
| Crossings | Bridge, tunnel | Bridge, tunnel |
| Railways | Railway line | Railway line |
| Stations | Station | Station |
| Places | Settlement, administrative area | Settlement, administrative area |

- **E1.** An article is about one thing. A thing has at most one article, which can exist in several languages. A thing does not need an article.
- **E2.** A thing from the past uses the template of its type. Its first sentence says that it is closed or removed, and when. There is no separate "historical subject" template in this version.
- **E3.** A thing that never opened has no Wiki article. What If? owns its record (PB2). A list can still name it, such as an exit that never opened.
- **E4.** A town and a municipality with the same name are two things, with two articles that link to each other.

**Area:** the articles cover things in the [approved test area](27-04-extent-and-sources.md), including things that cross its boundary. 27-11 chooses the articles.

### What each article contains

Every article needs these parts: title, type, introduction, key facts, at least one section, sources, date of the last review, and history of versions.

| Template | Must have | Can have |
|---|---|---|
| Road | State, municipality, points in order, start and end | Code, length, who manages it, bridges and tunnels on it, history |
| Bridge, tunnel | State, municipality, what it carries | Length, what it crosses, what it replaced, history |
| Railway line | State, municipality, stations in order | Length, who manages it, history |
| Station | State, municipality, its line | Code, platforms, who manages it, places it serves, neighbours in the list, history |
| Settlement | Municipality | Population by date, stations that serve it, other names, history |
| Administrative area | Level, the area above it, edition of the boundaries | Code, area, population by date, areas inside it, history |

- **E5.** If a required fact is not known, the article says "Unknown". It is never left out without a word.
- **E6.** An article needs at least one sourced statement beyond its name, type and place. Otherwise the thing stays a record without an article.

**Out of this version:** junctions, stops, operators, routes, airports, ports, public services and projects as articles, literary references, real maps, and timetables, fares or alerts. The Wiki specification keeps its full list for later.

## 3. Structure of an article (CMR-0072)

| Order | Part | Rule |
|---|---|---|
| 1 | Title | The official name in use, or the last one. |
| 2 | Notice | Counts the statements by evidence word. It is calculated. |
| 3 | Introduction | One to three sentences: what it is, where it is and its state. |
| 4 | Key facts | The same claims as in the text, stored once (R11). |
| 5 | Sections | Description, ordered list or population, history. An empty section is not shown. |
| 6 | Related articles | Worked out from relationships. |
| 7 | Sources | Each source once, with publisher, date, licence and date read. |
| 8 | Review and versions | Date of the last review, and a link to every version. |

- **E7.** Two articles in one language never have the same title. If two things share a name, the type is added, such as "Amostra (municipality)".
- **E8.** The text states only what its claims say. Opinions, guesses and advice to travellers are not allowed.
- **E9.** Every meaning that colour or a symbol shows is also written in words.

## 4. What readers see (CMR-0072)

| Case | In the article |
|---|---|
| Verified | A source number. The source opens in place and shows the evidence word. |
| Provisional | The same, with the word "Provisional" |
| Disputed | The word "Disputed", every position with its source, and why it is not settled |
| Unknown | "Unknown", and the reason if there is one |
| Without a source | In a draft only: "No source". See E10. |
| Calculated | The word "Calculated" and the numbers it comes from |
| Corrected | The word "Corrected". It opens the earlier wording, the date and the reason. |
| "Cite only" source | The reference and CMR's own words. No copied text, tables or pictures. |

- **E10.** A claim without a source is not published (finding F3). If a published claim loses its source, it is marked "No source" at once, and the article changes to "needs correction".
- **E11.** One source for a whole list can be shown once above it. A row with another source shows its own.
- **E12.** "Corrected" is shown when the meaning was wrong. It stays until the claim changes again. A spelling correction appears only in the history (finding F6).

### Pictures (gap DG12, finding F10)

- **E13.** A picture is shown only with all of these: creator, rights holder, licence, source, date if known, permitted uses, caption, a description for people who cannot see it, and a [label](../DATA_STANDARDS.md#label-for-pictures-signs-and-reconstructed-shapes) that says how it was made.
- **E14.** An illustration or a reconstruction is never used as evidence for a claim. A photograph is checked for faces, number plates and other private details first.

An article does not need a picture.

## 5. Links between articles (CMR-0074)

| Link | From | To | Comes from |
|---|---|---|---|
| Up | Parish, municipality | The area above it | "is part of" |
| Place | Road, crossing, line, station, settlement | Municipality, or parish | "is in" |
| Carries | Bridge, tunnel | Road or railway line | "carries" |
| Serves | Station | Settlement | "serves" |
| Before and after | Bridge, for example | The thing it replaced | "replaces" |
| Order | Road, railway line | Each thing in its list | Ordered list |

- **E15.** A link points to the identifier and not to the title. A changed title breaks no link.
- **E16.** Each relationship is stored once. The link in the other direction is worked out (R6).
- **E17.** Old names, other names and codes lead to the article. If a name fits several things, the reader chooses from a list with the type and place of each one.
- **E18.** If a thing has no article, its name is plain text. Search still shows its name, type and municipality, and says that there is no article yet.
- **E19.** An article with a broken link is not published. A link to another website is a source or an operator's official page, and says where it leads.

## 6. Review and correction

The steps are those of the Wiki specification, section 4.

| From | To | Who decides | What is needed |
|---|---|---|---|
| Draft | Submitted | Author | Required parts are complete |
| Submitted | In review | Reviewer | The automatic checks pass. 27-09 defines them. |
| In review | Accepted, draft or rejected | Reviewer | Every claim was compared with its source |
| Accepted | Published | Project owner | The publication evidence in section 9 |
| Published | Needs correction | Anyone in CMR | A reason |
| Needs correction | In review | Author | A new version |
| Published, needs correction | Archived | Project owner | A reason. The address says that the article was archived. |
| Rejected, archived | Draft | Project owner | A reason |

- **E20.** One person can check a claim and mark it "Verified" (gap DG15). The record shows who and when. Claude Code can write drafts and run checks, but it never marks a claim as verified, accepts an article or publishes one.
- **E21.** If the same person wrote and reviewed an article, the article says so.
- **E22.** Readers see when AI tools helped to write an article, and that a person reviewed it.
- **E23.** While an article needs correction, readers see a notice. A statement that could harm somebody is hidden at once, and the history records that it was hidden.
- **E24.** Text that must be removed for privacy or legal reasons is also removed from earlier versions. The history shows the date and the kind of reason, but not the text.

**Conflict with the slice:** R25 says that every earlier version can be shown exactly as it was. The owner approved E24 as an exception to that rule (Q5).

**Languages:** claims, numbers, dates and sources are shared between languages. Only the words are translated. Each language version has its own review and date. A missing translation is named as missing and is never filled by an automatic translation.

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
| Find a thing that has no article | **Not tested.** E18 is new, and goes to 27-13. |
| Choose between two things with one name | **Not tested.** E17 is new, and goes to 27-13. |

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

These rules stay here until 27-13 has tested them. The Wiki specification links to them.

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
| CMR-0075 | A testable prototype without dead ends | Approved, section 8. Two new tasks wait for 27-13. |
| CMR-0080 | Evidence for a go, defer or reject decision | Approved, section 9. Result: defer. |
| CMR-0076 to CMR-0079 | An application or real articles | Not started. Combined with 27-16. |
