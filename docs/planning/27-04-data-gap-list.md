# Milestone 27-04: Data Gap List

**Status:** Approved by the project owner on 1 January 2027, with all six recommendations. See DEC-019 in the [decision log](decision-log.md). No specification has been changed.

**Task:** CMR-0034 in the [27-04 task list](milestones/2027-H1-parents-01.md#parent-27-04), as documentation only. This is work item W11 in the [work breakdown](27-01-work-breakdown-and-capacity.md).

**Prepared:** 1 January 2027 by Claude Code, from the documents linked below. Not every specification was read in full, so other gaps may exist.

This document lists what the shared data rules do not settle yet, and where each gap should be answered. It also sets the status words that DEC-013 left for 27-04. Q1 to Q6 are decided. The other proposed answers are recommendations until the named task decides.

## 1. Result

- The [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md) and [Data Standards](../DATA_STANDARDS.md) set good principles, but few exact rules. Most gaps are missing details, not wrong ideas.
- There are 24 gaps. **18 need an answer for the first Wiki work**, and six can wait.
- No gap blocks W12, W13 or W14. DG9 should be settled inside W13.
- The owner decided six questions. They are in section 5.

## 2. Gaps to answer for the first Wiki work

"Goes to" names the task that gives the full answer. The 27-07 tasks are in the [first-quarter tasks](27-03-first-quarter-tasks.md), section 3. F1 to F11 are the [prototype findings](../../prototypes/wiki-reader/README.md#findings-for-the-specifications).

### Things and identifiers

| ID | What is missing | Proposed answer | Goes to |
|---|---|---|---|
| DG1 | **Fields for each type of thing.** The Data Foundation, section 4, lists broad families and says that they are not a final schema. The article templates in the [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md), section 2, use a different list. | Define only the types that the first slice needs. Link each article template to one type. "Historical subject" is an article template, not a type of thing. | 27-07, CMR-0062, and 27-08, CMR-0071 |
| DG2 | **One identifier or two for the past.** The Data Foundation, section 2, asks for one identity with dated states. [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md), section 7, gives a historical record its own ID and links it to the current one. No rule says when a rebuilt bridge is a new thing. | One identifier while it is the same thing. A new one, linked to the old, when it is replaced by another (Q3). | 27-07, CMR-0062 |
| DG3 | **The form of the identifier.** It must be stable and carry no meaning, but its form and who issues it are not set. | 27-07 proposes a form with examples. 27-10 records the decision. | CMR-0062, then 27-10 |
| DG4 | **Codes (F4).** Official codes stay separate from the CMR identifier, but there are no fields for them and no rule for spaces. | Store the code as published, who issued it and when it was valid. Search ignores spaces. | 27-07, CMR-0062 |
| DG5 | **Names of things that are not places.** The Wiki specification, section 3.2, has fields for place names only. Roads, bridges and stations also change names. | Use the same name fields for every type. | 27-07, CMR-0062 |

### Relationships

| ID | What is missing | Proposed answer | Goes to |
|---|---|---|---|
| DG6 | **Named relationships.** The Data Foundation, section 5, gives examples in a sentence. It does not name them, or say whether each needs a direction, dates and a source. | Give each relationship a name, a direction, a source and, where it can change, dates. | 27-07, CMR-0063 |
| DG7 | **Ordered lists (F9).** Nothing says how to store exits along a road or stations on a line. | One row for each item, with its position and its own source. | 27-07, CMR-0063 |
| DG8 | **Location without a map.** An article must work without a map, but no minimum location is set. | Name the municipality, and the parish where it is known. Record which edition of the boundaries was used. | 27-07, CMR-0061, and 27-11 |

### Sources and claims

| ID | What is missing | Proposed answer | Goes to |
|---|---|---|---|
| DG9 | **One list of source fields.** Five documents each have their own: the Data Foundation (section 8), Data Standards, [data ingestion](../DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md) (section 2), [research methods](../RESEARCH_METHODS_AND_EVIDENCE_SPECIFICATION.md) and the Wiki specification (section 3). | Use one combined list in the source template. Data Standards can own it later. | 27-05, W13 |
| DG10 | **What a claim is (F1, F8).** Claims must be traceable, but none of these documents defines one. The same fact could be stored twice with different values. | A claim is one statement about one thing. It is stored once. Each citation names the source and the place in that source. | 27-07, CMR-0062 and CMR-0064 |
| DG11 | **Calculated values (F11).** Derived values must be inspectable, but nothing says how to mark them. | Calculate them when they are shown. If one must be stored, mark it and link its inputs. | 27-07, CMR-0066 |
| DG12 | **Pictures (F10).** The Wiki specification, section 7, covers creator and licence. It does not ask for a description for people who cannot see the picture, or a label that says whether it is evidence. | Add both. The label is in section 3. | 27-08, CMR-0072 |

### Quality and review

| ID | What is missing | Proposed answer | Goes to |
|---|---|---|---|
| DG13 | **Status words.** The documents mix three questions in one list. | The three lists in section 3 (Q1) | 27-07, CMR-0066, and W17 |
| DG14 | **Confidence.** Many specifications ask for a confidence value, but no scale was found. | Do not use one in the first Wiki work. Show the evidence word and the reason (Q4). | 27-09, CMR-0081 |
| DG15 | **Who may mark something as verified.** "Verified" needs a review, and CMR has one reviewer. No document says whether one person is enough. | One person is enough at first, and the record says who checked it and when. Claude Code never marks anything as verified (Q5). | 27-08, CMR-0072 |
| DG16 | **When information is too old.** Old information must be marked, but no period is set. | Set a review period for each kind of fact, and calculate the mark from the last check. | 27-09, CMR-0081 and CMR-0084 |

### Dates

| ID | What is missing | Proposed answer | Goes to |
|---|---|---|---|
| DG17 | **Which dates are required.** The Data Foundation, section 7, lists six kinds of time and does not say which are required. | Require four: when the fact was true, when the source was published, when CMR read it, and when it was last checked. Write "unknown" if one is missing. | 27-07, CMR-0067 |
| DG18 | **Uncertain dates.** Approximate dates must never look exact, but there is no way to record them. In the made-up network files, an empty date can mean "unknown" or "still true". | Record how exact each date is: day, month, year, about, or between two dates. Keep "unknown" and "still true" separate. | 27-07, CMR-0067 |

## 3. Status words (PB4)

DEC-013 decided on three separate lists, owned by Data Standards. Each list answers one question, so a record can have a word from each.

### List 1. Evidence quality: how well is this claim supported?

| Word | Meaning |
|---|---|
| **Verified** | Supported by an authoritative source or a reliable direct measurement, and checked by a person |
| **Provisional** | Supported by a source, but still needs confirmation |
| **Unverified** | Incomplete, inferred or poorly supported |
| **Disputed** | Credible sources disagree. Each position is shown with its source. |
| **Unknown** | There is not enough evidence to give an answer. No value is shown. |

### List 2. State in time: does it exist and is it in use?

Every state has a start date and, when it has ended, an end date.

| Word | Meaning |
|---|---|
| **Operational** | It exists and is in use |
| **Temporarily closed** | It exists and is expected to return to use |
| **Closed** | It exists, but is permanently out of use |
| **Removed** | It no longer exists |
| **Not opened** | It has never been in use. List 3 says more. |
| **Unknown** | The state at that date is not known |

"Historical" is not in the list, because any state can be in the past. The dates show that. These words fit infrastructure. Towns and administrative areas use dates only.

### List 3. Project status: how far did the project get?

| Word | Meaning |
|---|---|
| **Proposed** | Publicly proposed, with no evidence of approval |
| **Under study** | Being assessed |
| **Approved** | Formally approved, but not started |
| **Contracted** | A contract has been awarded, but work has not started |
| **Under construction** | Work has started |
| **Completed** | Work has finished, but it is not yet verified as open |
| **Cancelled** | Formally cancelled or abandoned, with evidence |
| **Never built** | No construction took place, and no formal cancellation was found |
| **Unknown** | The current status is not certain |

"Delayed" and "modified" are dated events, not statuses. A project can be under construction and delayed at the same time. When a completed work is verified as open, its state becomes "Operational" and the project record closes.

### A label for pictures, signs and reconstructed shapes

Some existing words answer a fourth question: **how was this picture or shape made?** They do not fit any of the three lists. A careful reconstruction can still be wrong, and Data Standards already says that a reconstruction is not automatically verified.

Data Standards and [What If?](../WHAT_IF_SPECIFICATION.md) already use the first three words below. They stay as a label, not as a status, and one is added (Q2).

| Label | Meaning |
|---|---|
| **Documented** | Shows what direct evidence supports, such as a photograph or an official plan |
| **Reconstructed** | Recreated from incomplete records or standards |
| **Hypothetical** | A plausible design without evidence of the exact form |
| **Illustration** | Helps the reader, but is not evidence |

### What happens to the words in use now

| Word now | Where | Becomes |
|---|---|---|
| Historical | [Project concept](../PROJECT_CONCEPT.md), Data Foundation | Dates, and a word from list 2 |
| Hypothetical | Project concept, Data Foundation, What If? | The label. Its state is "Not opened" if it was never in use. |
| Documented | What If?, Those Old Times | The label for pictures and shapes. For a claim: "Verified" after a check, "Provisional" before it. |
| Corroborated | Those Old Times | "Verified" after a check, "Provisional" before it. The citations show how many sources agree. |
| Reconstructed | Data Foundation, What If?, Those Old Times | The label |
| Approximate | Those Old Times | How exact the date or place is (DG18). The claim keeps its evidence word. |
| Temporarily unavailable | Data Foundation | Temporarily closed |
| Commissioned | Data Standards | Completed |
| Delayed, Modified | What If? | Dated events in the project history |
| Disputed, for a whole article | Wiki specification, section 4 | List 1, for single claims. An article shows it when one of its claims is disputed (F2, F7). |
| Stale | Data Standards, audit tools | A mark calculated from the last check (DG16) |
| Unavailable | Audit tools | A fact about the source, not about the claim |

"Corrected" is not a status. The version history shows corrections. The other editorial steps of the Wiki, such as "draft" and "in review", do not change here.

### Examples

These examples are made up.

| Example | Evidence | State | Project |
|---|---|---|---|
| A bridge demolished in 1950, with an official record that a person checked | Verified | Removed | None |
| A road in use, where two sources give different opening years | Disputed, for the opening year only | Operational | None |
| A railway planned in 1920, known from one newspaper | Provisional | Not opened | Never built |
| A tunnel being built, one year late | Verified | Not opened | Under construction, with a "delayed" event |

The safety rule in Data Standards stays the same: only verified and operational things may enter active routing.

## 4. Gaps that can wait

| ID | What is missing | Why it can wait | Look again |
|---|---|---|---|
| DG19 | **Changes or full versions (F5).** How the version history is stored is not decided. | The first slice only needs to compare the options. | 27-07, CMR-0065, then 27-10 |
| DG20 | **A standard coordinate system.** Every shape must name its system, but no standard one is set for storage. Sources in the [readiness backlog](../data/portugal/aml-cross-category-source-readiness-backlog.md) use at least three. | The first Wiki work stores no real shapes. W13 records the system of each source. | Before any map data, at the latest in 27-32 |
| DG21 | **How accurate a position must be.** Accuracy is recorded, but no limit is set for any use. | It depends on the use, and no map use is approved. | The map test area in 27-26 |
| DG22 | **Connections in real networks.** Direction, levels, access and turns have rules, but they were tested only with made-up files. | It matters for Maps and Navigation, not for the first Wiki articles. | 27-26 and 27-32 |
| DG23 | **Words in the audit tools.** The two machine-readable profiles use their own status words, such as "stale" and "planned". | They work with made-up files only. A change needs its own approval. | After W17, when the tools next change |
| DG24 | **Words for live incidents.** [Live disruption](../LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md) mixes evidence and progress in one list. | It is a later capability (PB6), and the pilot shows no live alerts (PB3). | When that capability is proposed |

## 5. Decisions by the project owner

The owner accepted every recommendation on 1 January 2027 (DEC-019).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Accept the three lists in section 3? | Yes, change some words, or no | Yes. Most words already exist in the documents. |
| Q2 | Keep a separate label for pictures and reconstructions? | A separate label, or put the words in list 1 | A separate label. It adds to DEC-013, which named only the three lists. |
| Q3 | When does something from the past get its own identifier? | Only when it is a different thing, or always | Only when it is a different thing. Each subject then has one history. |
| Q4 | Use a confidence value in the first Wiki work? | No, or define a scale now | No. A number without a method looks more exact than it is. |
| Q5 | Is one person enough to mark something as verified? | Yes at first, with the reviewer and date in the record, or wait for a second reviewer | Yes at first. Waiting would leave the first articles without any verified facts. Look again in 27-11. |
| Q6 | Accept the gap list, and decide on the two data documents at the end of 27-07? | Yes, earlier, or later | Yes. They stay proposals until then (PB5), because 27-07 answers most gaps. |

These answers change no specification. W17 applies the words later. They approve no implementation, real data, provider contact or release.

## 6. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0034 | Representative entities and relationships pass schema and topology checks | **Partly met.** The made-up network files cover direction, levels, access and dates. The [existing checks](../development/NETWORK_MOBILITY_VALIDATOR.md) find no errors in the valid files, only points that a person must review. Wiki things and relationships have no exact rules yet, so they cannot be checked. 27-07 supplies the rules and examples. |
| Milestone outcome | A list of gaps in types, identifiers, relationships, sources, dates and shapes | Approved, sections 2 and 4 |

W12 is the other part of 27-04. It covers the test area, the list of sources and the recorded deferral.
