# Milestone 27-07: First Data Slice

**Status:** Approved by the project owner on 1 January 2027, with all seven recommendations. Milestone 27-07 is closed. See DEC-028 in the [decision log](decision-log.md).

**Slice version:** 1

**Tasks:** CMR-0061 to CMR-0070 in the [27-07 task list](milestones/2027-H1-parents-02.md#parent-27-07).

**Prepared:** 1 January 2027 by Claude Code, from repository documents only. No real data was used. All [examples](27-07-made-up-examples.md) are made up.

A data slice is a small part of the whole data model. This one says exactly what the first Wiki work stores, and by which rules. It makes the general rules in the [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md) and [Data Standards](../DATA_STANDARDS.md) exact. It is not a database design.

## 1. Result

- **Size:** seven types of thing, five relationships, two kinds of ordered list and 26 rules.
- **Gaps:** 14 gaps from 27-04 name 27-07. Twelve have an answer here, one is answered in part, and one has options for 27-10 (section 10).
- **Two proposals go to 27-10:** the form of the identifier, and how versions are stored.
- **Still unproven:** whether the model fits real articles (A11). Made-up examples cannot show that. 27-11 must test it.

## 2. What is in and out (CMR-0061)

| | In | Out, and why |
|---|---|---|
| Types of thing | Road, bridge, tunnel, railway line, station, settlement, administrative area | Ferries, airports, ports, buildings and organisations. They are not in the [approved test area](27-04-extent-and-sources.md). |
| The past | Any of the seven types, with dates | A separate type for "historical subject". It is a kind of article, not a kind of thing. |
| Facts | Names, codes, state in time, length, area, population, number of platforms, who manages it, what it crosses, and sentences about history | Timetables, fares and alerts (PB3), and legal or safety rules such as height limits |
| Place | The municipality, and the parish where it is known | Coordinates, shapes and maps |
| Projects | None | Unbuilt projects belong to What If? (PB2). |
| Pictures | None | 27-08 defines them (DG12). |
| Article layout | None | 27-08 defines sections, required content and what readers see. |
| People | Only the role or name that a reviewer chooses to show | Personal data |

The import proposed for 27-15, "Oeiras, names and population", fits inside this slice. It needs only administrative areas, names, codes, area, population and one relationship.

## 3. Things and identifiers (CMR-0062)

| Type | Facts of its own |
|---|---|
| Road | Length, who manages it. Exits are an ordered list. |
| Bridge, tunnel | Length, what it crosses |
| Railway line | Length, who manages it. Stations are an ordered list. |
| Station | Number of platforms, who manages it |
| Settlement | Population |
| Administrative area | Level (district or island, municipality, parish), area, population, edition of the boundaries |

**Rules**

- **R1.** Every thing has one identifier, one type and at least one name. Every thing except an administrative area is in at least one municipality. Infrastructure also has a state in time. Settlements and administrative areas use dates only.
- **R2.** An identifier carries no facts and is never used again. If two records turn out to be the same thing, one identifier stays and the other one points to it.
- **R3.** A thing keeps its identifier while it is the same thing, also when it is renamed, moved to another class or closed. A thing that takes its place gets a new identifier and the relationship "replaces".
- **R4.** A thing can have many names. Each name has its language, kind, dates and source. The kinds come from the [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md), section 3.2, and apply to every type.
- **R5.** An official code is stored as text, exactly as published, with its issuer and dates. It is never the CMR identifier. Search ignores spaces and capital letters in codes.

### Form of the identifier: proposal for 27-10 (TD1)

| Option | Example | For | Against |
|---|---|---|---|
| A. Long random code (UUID) | `3f2b8c1e-5d47-4a90-b6de-0c9a7e21f583` | A common standard. Any computer can create one. | Long, and hard to copy by hand |
| B. Running number | `T-000123` | Short and easy to read | Shows the order of creation. Needs one place that gives out numbers. |
| **C. Short random code** | `7kq2m-x9d4t` | Short, without meaning. Uses no letters that look like numbers. | Needs a check that the code is new |

**Recommendation: C**, with ten characters from the digits and the letters without i, l, o and u. One CMR register gives out the codes and checks that each one is new. Codes must not start with "CMR-", because the task list already uses that form.

## 4. Relationships and ordered lists (CMR-0063)

| Relationship | From | To | Rule | Example |
|---|---|---|---|---|
| is in | Any thing except an administrative area | Municipality or parish | At least one municipality. A road can be in several. The edition of the boundaries is recorded. | Ponte de São Exemplo is in Amostra |
| is part of | Administrative area | The next higher area | Exactly one at any date | Freguesia da Prova is part of Amostra |
| carries | Bridge or tunnel | Road or railway line | One or more, with dates | Ponte de São Exemplo carries Estrada do Exemplo |
| serves | Station | Settlement | None or more | Estação de Vila Amostra serves Vila Amostra |
| replaces | New thing | Old thing of the same type | The old thing keeps its record. | Ponte de São Exemplo replaces Ponte Velha |

- **R6.** Each relationship has a direction, dates and a source. It is stored once, in the direction of the table. The other direction is worked out when it is shown.
- **R7.** Only the types in the table can be joined.
- **R8.** An administrative area is part of exactly one higher area at any date. Districts have none above them in this slice.
- **R9.** An ordered list has one row for each item. Each row has its own position and its own source. A position is used once in a list. Rows follow the position, because a distance can be missing.
- **R10.** A row can point to a thing. If CMR has no record for it, the row holds its name as words. Such a row can have its own state, for example an exit that never opened. A row that points to a thing uses the state of that thing.

The two lists are **points along a road** (start, exits, end) and **stations along a line**. The list is the only place that says which station is on which line, so the same fact is not stored twice. A line with a branch has one list for each branch.

## 5. Claims, sources and references (CMR-0064)

**A claim is one statement about one thing.** A name, a code, a relationship, a list row, a fact and a sentence about history are all claims. They all follow the same rules.

- **R11.** A claim is stored once. If a page shows it twice, both places use the same claim.
- **R12.** A reference names the source **and** the place in it, such as a page, table or row. One source can support many claims, each in a different place.
- **R13.** Every source has a completed [source form](source-evaluation-template.md) and a rights decision: "Confirmed" or "Cite only".
- **R14.** A claim without a source can only be "Unverified" or "Unknown". What readers see then is decided in 27-08.
- **R15.** "Verified" needs the person who checked it and the date. Claude Code never sets it (DEC-019).
- **R16.** A disputed claim shows at least two positions. Each has its own source. The reason why it is not settled is given.
- **R17.** A calculated value is never stored in this slice. It is worked out when it is shown, and marked as calculated.
- **R18.** A number has a unit. A population also has the date and the area that it describes. An empty value is "unknown", never zero.

## 6. Versions (CMR-0065)

- **R23.** Each version has a number, date, author, reviewer, reason and kind.
- **R24.** There are two kinds of change, and they are not the same:
  - **Correction:** CMR was wrong. The claim changes, and the earlier wording stays in the history.
  - **Update:** the world changed. The old claim gets an end date, and a new claim starts.
- **R25.** Every earlier version can be shown exactly as it was. The only exception is text removed for privacy or legal reasons, under rule E24 in the [editorial rules](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md#11-articles-of-the-first-wiki) (DEC-029). The day of each change is stored for this (rule E26, DEC-038).

### How versions are stored: proposal for 27-10 (TD2)

| Option | For | Against |
|---|---|---|
| A. Only the differences inside each claim | Uses the least space | Hard to check. One damaged step breaks every later version. |
| B. A full copy of everything for each version | Very simple to read and restore | Repeats everything for a one-word change |
| **C. A full copy of each claim that changed** | Each claim can be read alone. Little repetition. | A version must list which claims it uses |

**Recommendation: C.** The [prototype](../../prototypes/wiki-reader/README.md#findings-for-the-specifications) already works like this with five short articles (F5). The database test in 27-15 should confirm it: rebuild every old version and compare.

## 7. States and allowed changes (CMR-0066)

The words and meanings are in [Data Standards](../DATA_STANDARDS.md#status-words). Project status is not used, because unbuilt projects are out.

- **R26.** Only the changes below are allowed. Each one creates a new version with a reason.

**Evidence**

| From | Can become | When |
|---|---|---|
| New claim | Provisional, Unverified or Unknown | With a source: Provisional. Without one: Unverified. No answer: Unknown. |
| Unverified, Unknown | Provisional | A source is added. |
| Provisional | Verified | A person checked it against an authoritative source. |
| Provisional, Verified | Disputed | Another credible source disagrees. |
| Disputed | Provisional or Verified | The conflict is settled. The reason is recorded, and the history keeps every position. |
| Verified | Provisional | The source was withdrawn or changed. |
| Any | Unverified or Unknown | The support turned out to be wrong or missing. |

**State in time**

| From | Can become |
|---|---|
| Not opened | Operational, Removed |
| Operational | Temporarily closed, Closed, Removed |
| Temporarily closed | Operational, Closed, Removed |
| Closed | Operational, Removed |
| Removed | Nothing. A new one in its place is a new thing (R3). |
| Unknown | Any state, when a source gives it |

Every state except "Removed" can also become "Unknown" when the sources stop.

**"Corrected" is not a state.** It is a kind of version (R24). **An article is not "disputed" by itself.** That follows from its claims.

## 8. Dates (CMR-0067)

- **R19.** Each claim has four dates:

| Date | Where it is kept |
|---|---|
| When the fact was true | In the claim: from and to, or one day for a count |
| When the source was published | In the source |
| When CMR read the source | In the source |
| When the claim was last checked | In the claim, or "not checked" |

- **R20.** Each date says how exact it is: day, month, year, about, or between two dates. An inexact date never looks exact. "About" shows the margin if the source gives one.
- **R21.** "Unknown" and "still true" are different words. An empty date is not allowed.
- **R22.** An end is never before its start.

| Case | From | To |
|---|---|---|
| Known | 4 May 1952 | still true |
| Unknown end | 1890 | unknown |
| Ended | about 1870 | March 1950 |

The opening day is the start of the state "Operational". It is not stored a second time.

## 9. Examples (CMR-0068)

The [made-up examples](27-07-made-up-examples.md) cover every rule with normal and difficult cases. A small temporary script checked them against the rules that a computer can test. The script is not part of the repository. 27-09 decides which checks CMR needs, and adds wrong examples.

## 10. Check of the slice (CMR-0069)

### Gaps from 27-04

| Gaps | Result |
|---|---|
| DG1, types and fields | **In part.** Types and facts are set here. 27-08 links each article template to a type. |
| DG2, DG3, DG4, DG5 | Answered: R3, section 3, R5, R4. 27-10 confirms DG3. |
| DG6, DG7, DG8 | Answered: R6 to R8, R9 and R10, "is in". 27-11 checks DG8 with real places. |
| DG10, DG11, DG13 | Answered: section 5, R17, section 7 |
| DG17, DG18 | Answered: R19, R20 to R22 |
| DG19 | Options and a recommendation, section 6. 27-10 decides. |
| DG9 | Already answered in 27-05. R13 uses it. |
| DG14 | Followed: there is no confidence value. |
| DG12, DG15, DG16 | Not here. They go to 27-08 and 27-09. R15 already follows DG15. |

DG20 to DG24 still wait, as planned.

### Findings from the prototype

| Findings | Result |
|---|---|
| F1, F4, F5, F8, F9, F11 | Covered: R12, R5, section 6, R11, R9, R17 |
| F2, F7 | Covered: states belong to claims. An article's dispute is worked out. |
| F3, F6, F10 | Left open for 27-08: claims without a source, earlier wording, pictures |

### Assumption A11

A11 says that what the prototype showed also holds for real articles. **It is still unverified.** The model covers more than the prototype did, such as tunnels, lines and administrative areas. But only real articles can show what is missing. 27-11 should write out one real article of each type on paper, with these rules, before it fixes the pilot scope.

## 11. Decisions by the project owner (CMR-0070)

The owner accepted every recommendation (DEC-028).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Do you accept the slice and its rules as version 1? | Yes, with changes, or no | Yes. Later tests can still change it, as a new version. |
| Q2 | Which form of identifier goes to 27-10 as the proposal? | A, B or C in section 3 | C, the short random code |
| Q3 | Which way of storing versions goes to 27-10 as the proposal? | A, B or C in section 6 | C, a full copy of each changed claim |
| Q4 | Test A11 in 27-11, with one real article of each type on paper? | Yes, or test it later | Yes. A wrong model is cheaper to change before code exists. |
| Q5 | Approve the Data Foundation and Data Standards? You chose to decide this at the end of 27-07. | (a) Approve both as concept-stage requirements. (b) Keep them as proposals. | (a). Most gaps are answered, and other approved documents already depend on them. The historical and unbuilt map layers stay open (PB8). |
| Q6 | Where do these rules live? | Here until 27-15 has tested them, or move them into the Data Foundation now | Here. The Data Foundation gets a link now and the tested rules later. |
| Q7 | Close 27-07 and start 27-08, the article families? | Yes, or keep 27-07 open | Yes. 27-08 is documentation only. |

An answer approves no real data, database, prototype, technology or implementation.

## 12. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0061 | A versioned list of what is in and out | Approved, section 2 |
| CMR-0062 | An identifier rule and an example for each type | Approved, section 3 and the examples |
| CMR-0063 | A direction, a rule and an example for each relationship | Approved, section 4 |
| CMR-0064 | One source supports two claims in different places | Approved, section 5 and the examples |
| CMR-0065 | Options and a recommendation for 27-10 | Approved, section 6 |
| CMR-0066 | A meaning and allowed changes for every state | Approved, section 7. Data Standards has the meanings. |
| CMR-0067 | Examples with a known, an unknown and an ended date | Approved, section 8 |
| CMR-0068 | Examples that are labelled as made up and cover every rule | Approved, section 9 |
| CMR-0069 | Each gap and finding covered, or left open with a reason | Approved, section 10 |
| CMR-0070 | A recorded approval or rejection | Approved, DEC-028 |
