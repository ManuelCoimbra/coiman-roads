# Milestone 27-03: First-Quarter Tasks

**Status:** Approved by the project owner on 1 January 2027, with all five recommendations. See DEC-016 in the [decision log](decision-log.md).

**Updated:** predicted months are removed and W17 has a place in the order. See DEC-017.

**Tasks:** CMR-0021 to CMR-0026 in the [27-03 task list](milestones/2027-H1-parents-01.md#parent-27-03). This is work item W8 in the [work breakdown](27-01-work-breakdown-and-capacity.md).

**Prepared:** 1 January 2027 by Claude Code, from repository documents.

This document gives every milestone from 27-06 to 27-15 its tasks, outputs and approval gates. The corrected lists and deferrals are approved. The milestone files now use these lists (DEC-017). The specifications have not been changed.

## 1. What differs from the earlier records

DEC-009 in the [decision log](decision-log.md) allows a short record. The [27-01 records](27-01-assumptions-dependencies-risks.md) and [27-02 differences](27-02-differences-from-27-01.md) still apply. The CMR project owner owns every item and is the only approver. Items are reviewed on 29 January 2027 unless another date is given.

| Task | Difference |
|---|---|
| CMR-0021 Scope | In scope: W8, W9 and W10, as documentation only (DEC-015). Out of scope: changing milestone files, the roadmap, specifications or target windows. |
| CMR-0022 Assumptions | A12, new: four hours a week also applies after January. Unverified, because the owner stated it only for January. |
| CMR-0023 Dependencies | Section 2 shows the order. New: three implementation gates for 27-16 have no suitable task before it starts (section 6). |
| CMR-0024 Risks | One new risk, P13, in section 6. It is now RISK-013 in the [risk register](risk-register.md). |
| CMR-0025 Decisions | Section 9 |
| CMR-0026 Work breakdown | Sections 2 to 5. Estimates are in the [estimate register](estimate-register.md). |

## 2. Tasks, outputs and gates

The order follows DEC-006. Every output needs the owner's review. "Match" compares the [task list](milestones/2027-Jan-Apr.md) with the expected outcome.

| Milestone | Match | Tasks to do | Output | Needs first | Approval gate |
|---|---|---|---|---|---|
| **27-06** Technology review | Partial. General governance tasks. | CMR-0051 to CMR-0060, in the short form from DEC-009 | A list of technology decisions that need a prototype or a decision record, and a checkpoint | W6, W11 | Review only. No prototype or technology change. |
| **27-07** Data slice | **No.** The list describes a release. | List in section 3 | A small data slice for the pilot, with made-up examples | 27-04, and the DEC-013 task in section 7 | Owner approves the slice. The data documents stay proposals (PB5). |
| **27-08** Article families | Partial. Some tasks need an application. | CMR-0071 to CMR-0075 and CMR-0080 | Article families, links between articles, source display and review steps | 27-07, PB1 to PB3 applied | Owner approves the editorial rules. No implementation. |
| **27-09** Automated checks | Partial. Some tasks need something to run. | CMR-0081 to CMR-0084, CMR-0087 and CMR-0090 | A list of minimum checks with pass rules, and made-up good and bad examples | 27-04, 27-07 | Specifying checks needs review only. Running new check code needs the prototype conditions. |
| **27-10** Architecture decisions | Partial. General governance tasks. | CMR-0091 to CMR-0100, in short form (DEC-016) | Decision records with alternatives, open risks and validation tasks. One of them covers where article text and review records are stored (DEC-030). | 27-06 | Owner approves each record. This does not authorise implementation. |
| **27-11** Pilot scope | Partial. Some tasks build or test. | CMR-0101 to CMR-0104 and CMR-0110 | A list of pilot articles, with limits, sources and review effort. First, one real article of each type on paper, to test A11 (DEC-028). The licence of article text is decided before that (DEC-029). | 27-05, 27-07, 27-08, and PB7 decided | Owner approves the scope. Real data and publication need separate approval. |
| **27-13** Wiki prototype | **No.** The list describes route calculation. | List in section 3 | A local prototype and its recorded results | 27-06, 27-11, and the conditions in section 5 | All eight prototype conditions |
| **27-14** Search | **Mostly no.** The list describes articles. Search appears in one task only. | List in section 3 | A local search test with recorded results | 27-07, 27-11, and the conditions in section 5 | All eight prototype conditions |
| **27-15** Import prototype | Yes | CMR-0141 to CMR-0150. Four of them also serve deferred tasks (section 4). | A repeatable import of one source into a local PostgreSQL database (DEC-026), with its origin and changes recorded | 27-05, 27-07, 27-09, 27-11 and BL1 | Prototype conditions, confirmed rights, and separate approval for any real data |
| **27-12** Quarter review, done last | **No.** The list describes map work. | List in section 3 | A quarter review and new estimates | All the others | A changed order needs an owner-reviewed roadmap update |

If no source has confirmed rights before 27-15 starts or by 26 February 2027, whichever comes first, RISK-001 is triggered. The choice is then to run 27-15 with made-up data or to move it.

Milestone [27-17](milestones/2027-Apr-Sep.md) has the same problem: it is an accessibility test with a route calculation list. Later lists were not checked in full. Each quarter's planning should check its own lists.

## 3. Corrected lists

The owner approved these lists in DEC-016. Each task keeps its ID and milestone. Only its text changes. The [register](../DETAILED_MILESTONE_REGISTER.md) requires original IDs to be kept, and Git keeps the old text. Later Maps milestones, starting with [27-26](milestones/2027-Apr-Sep.md), have the same map task types. The [navigation research in 28-22](milestones/2028-Q1-Q2.md) has the same route types, and [27-18](milestones/2027-Apr-Sep.md) has the same release types. So no task type disappears.

### 27-07: data slice

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0061 | **Set the slice boundary.** List the entities, fields and exclusions. | A versioned list of what is in and out |
| CMR-0062 | **Define entities and identifiers.** Include names, aliases and codes. | Each entity type has an identifier rule and an example |
| CMR-0063 | **Define relationships.** Include ordered lists, such as exits. | Each relationship has a direction, a rule and an example |
| CMR-0064 | **Define references.** Keep the place in a source with each citation. | One source supports two claims in different places |
| CMR-0065 | **Define revisions.** Compare storing changes with storing full versions. | Options and a recommendation for 27-10 |
| CMR-0066 | **Define claim and correction states.** Use the status words from 27-04. | Every state has a meaning and allowed changes |
| CMR-0067 | **Define dates and validity.** Separate event, source and review dates. | Examples with a known, an unknown and an ended date |
| CMR-0068 | **Prepare made-up examples.** Cover normal and difficult cases. | Examples are labelled as made up and cover every rule |
| CMR-0069 | **Check the slice.** Compare it with the 27-04 gaps, the prototype findings and assumption A11. | Each gap and finding is covered, or left open with a reason |
| CMR-0070 | **Approve the slice.** Ask for the specific decision. | A recorded approval or rejection |

### 27-12: first-quarter review

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0111 | **Collect results.** List completed, blocked and deferred work from 27-01 to 27-15. | A dated report with a link for each result |
| CMR-0112 | **Compare estimates with actual time.** | The estimate register shows actual time or "unknown" |
| CMR-0113 | **Review capacity.** Include other projects and tool limits. | Stated hours for the second quarter |
| CMR-0114 | **Review risks, assumptions and open decisions.** | Each has a state, an action and a review date |
| CMR-0115 | **Review scope and quality.** Include dependencies, coverage and product maturity. | Each quarterly point in the [roadmap](../ROADMAP.md) has an answer |
| CMR-0116 | **Check the 27-16 gates.** | Each of the ten gates is met or has a next action |
| CMR-0117 | **Re-estimate the Wiki alpha.** | A new estimate with its basis |
| CMR-0118 | **Re-estimate Maps research.** This does not start Maps work. | A new estimate with its basis |
| CMR-0119 | **Re-estimate shared-foundation work.** | A new estimate with its basis |
| CMR-0120 | **Decide the next quarter.** Present any change to the order. | A recorded decision, and an approved roadmap update if the order changes |

### 27-13: Wiki reader prototype

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0121 | **Write the prototype brief.** State what the first prototype did not test. | A brief that meets all eight conditions, approved before any code |
| CMR-0122 | **Prepare content.** Use made-up or specifically approved test content. | The origin and permitted use of each item are recorded |
| CMR-0123 | **Prototype article rendering.** Cover each approved article family, including a long article. | Each family shows its required fields |
| CMR-0124 | **Prototype navigation.** | Reader tasks finish with no dead end |
| CMR-0125 | **Prototype references.** Show claims without a source clearly. | Every claim shows a source or "no source" |
| CMR-0126 | **Prototype revision history.** | Two versions can be compared, with the reason for the change |
| CMR-0127 | **Prototype correction and disputed states.** | Each state from 27-07 is shown and explained |
| CMR-0128 | **Test accessibility and language.** Check keyboard, screen reader, contrast, text size and PT-PT labels. | Results with every open problem listed |
| CMR-0129 | **Record results.** Include limits, clean-up and rollback. | A result for every pass criterion, including failures |
| CMR-0130 | **Ask for the next decision.** | A recorded decision. No implementation is inferred. |

The existing [Wiki reader prototype](../../prototypes/wiki-reader/README.md) already tested many of these points with five short articles. It does not replace 27-13. The brief should therefore cover only what is still unknown, such as long articles, screen readers and the approved article families.

### 27-14: Wiki search

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0131 | **Write the search brief.** List article types, entity types, reader tasks and exclusions. | A brief that meets all eight conditions, approved before any code |
| CMR-0132 | **Define matching rules.** Cover names, aliases, codes, accents and spaces. | Each rule has an example |
| CMR-0133 | **Prepare a test set.** Include similar names and searches with no result. | Made-up searches with expected results |
| CMR-0134 | **Define results and order.** Show the type and context of each result. | Similar names can be told apart |
| CMR-0135 | **Prototype the search.** | It runs locally with the approved test content |
| CMR-0136 | **Run the test set.** | Passed and failed searches are listed |
| CMR-0137 | **Test failures.** Cover empty, unclear and very long searches. | Each case gives a clear message |
| CMR-0138 | **Test accessibility.** Check keyboard, screen reader and text size. | Results with every open problem listed |
| CMR-0139 | **Measure speed at pilot size.** | Time, number of articles and laptop are recorded |
| CMR-0140 | **Record results and ask for the next decision.** | Results, limits and a recorded decision |

Address search, location search and external search services are excluded.

## 4. Deferred tasks

### Already deferred (DEC-009)

These ten stay deferred and keep their IDs: CMR-0033, CMR-0035 to CMR-0039, CMR-0044 and CMR-0046 to CMR-0048. Their next actions are in the [27-01 checkpoint](27-01-checkpoint-and-next-stage.md), section 2. In 27-15, one piece of evidence can serve both tasks in each pair: 0044 and 0144, 0046 and 0146, 0047 and 0147, 0048 and 0148.

### Newly deferred (DEC-016)

These 13 tasks need an application, real articles or running checks. They keep their IDs and are reviewed in 27-12.

| Tasks | Waits for | Next action |
|---|---|---|
| CMR-0076, CMR-0106 Implement approved workflow | Implementation approval | Combine with CMR-0156 in 27-16 |
| CMR-0077, CMR-0107 Test editorial operations | An editing workflow | Combine with CMR-0157 in 27-16 |
| CMR-0078, CMR-0108 Test accessibility and localisation | A prototype or application | Combine with CMR-0158 in 27-16, using results from 27-13 |
| CMR-0079, CMR-0109 Audit factual quality | Real articles | Combine with CMR-0159 in 27-16 |
| CMR-0105 Prototype reader workflow | The approved pilot scope | Serve it with the 27-13 prototype |
| CMR-0085 Measure performance, CMR-0088 Run regression suite | Checks that run | Consider them with CMR-0147 in 27-15 |
| CMR-0086 Review accessibility | Something to test | Consider it in 27-17 |
| CMR-0089 Triage defects | Recorded defects | Consider it in the internal alpha, 27-19 |

CMR-0075 stays in 27-08. The existing prototype is its evidence, so no new code is needed.

## 5. Missing conditions for 27-13 and 27-14 (BL2)

The eight conditions come from the [supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md). The first prototype met them only for its own scope.

| Condition | 27-13 | 27-14 | Supplied by |
|---|---|---|---|
| 1. Purpose, owner, scope and criteria | Missing | Missing | 27-11, then CMR-0121 and CMR-0131 |
| 2. Needed to test an assumption | Missing: state what is still unknown | Missing: the first prototype already found names, aliases and codes | The two briefs |
| 3. Workspace, packages and storage | Missing | Missing | The two briefs, after 27-06 and a new disk check |
| 4. Made-up or approved data | Missing. Made-up content is the default. | Missing. Made-up content is the default. | CMR-0122 and CMR-0133 |
| 5. Local and isolated | To confirm | To confirm | The two briefs |
| 6. No effect on other systems or data | To confirm | To confirm | The two briefs |
| 7. Tests, limits, clean-up and rollback | Missing | Missing | The two briefs |
| 8. Labelled experimental | To confirm | To confirm | The two briefs |

Three more points must be settled before code is written:

- Confirm the code licence again before the first product code (note on DEC-008).
- Decide whether to extend the first prototype or start again. Reusing it triggers RISK-011, and its packages must be scanned for known vulnerabilities first.
- Decide PB7 before 27-11 starts or by 26 February 2027, whichever comes first. It settles whether an article may show a map of a real place. Decided in DEC-031: every map of a real place needs the Maps approval.

## 6. Missing gates for 27-16 (BL3)

The ten gates come from the [supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md). None is fully met.

| Gate | State on 1 January 2027 | Work that supplies it |
|---|---|---|
| 1. Requirements, user flows, exclusions and criteria | Partial. The [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) has approved requirements, but no bounded scope. | 27-08, 27-11 |
| 2. Architecture, interfaces and data models | Partial. The technology baseline is approved for planning only. | 27-06, 27-07, 27-10 |
| 3. Source origin, licence and lawful use | Missing. No source has confirmed rights. | 27-05, 27-11, 27-15 |
| 4. Security and privacy assessment | Missing | CMR-0087 starts it. The full review, 27-18, comes after 27-16. |
| 5. Accessibility, usability and failure behaviour | Missing | 27-13 and 27-14 start it. The full test, 27-17, comes after 27-16. |
| 6. Test strategy | Partial. The data and article checks are defined (DEC-030). | The rest has no task. |
| 7. Resource, storage and cost estimates | Missing | **No suitable task** |
| 8. Error handling, backup, migration and rollback | Missing | **No suitable task.** CMR-0067 covers operations, but for a release. Section 3 replaces it. |
| 9. Maintainer and support plan | Missing | **No suitable task**, for the same reason as gate 8 |
| 10. Explicit owner approval | Missing | Requested only when gates 1 to 9 are ready |

**Recommendation:** use CMR-0116 in 27-12 to list what gates 4 to 9 still need, and write one short document for them before 27-16 starts. The size of that document is unknown until the pilot scope is approved.

**Risk P13, approved as RISK-013:** implementation in 27-16 starts before its gates are met, or waits because nobody planned the missing ones. Likelihood medium, impact high. Detection: the gate list has an empty row. Mitigation: check the gates in 27-12. Owner: CMR project owner. Trigger: a gate has no evidence or next action when 27-12 ends. These ratings are judgements.

**Order settled in DEC-017:** the [roadmap](../ROADMAP.md) and the [milestone index](milestones/2027-Apr-Sep.md) gave different months for the Wiki internal alpha. The months are removed, so there is one order: 27-16, 27-17 and 27-18, then the alpha in 27-19 and 27-20.

## 7. Applying DEC-013 to the specifications

This is the task added in the [27-02 checkpoint](27-02-checkpoint-and-next-stage.md). Its label is **W17**. It is done: see [W17 specification changes](w17-specification-changes.md) and DEC-024.

- **Place in the order:** after 27-05 and before 27-06 is finished. It needs the status words from 27-04, and 27-06 uses the groups in PB6. It must end before 27-07. Placing it after 27-05 does not delay the source rights work. PB10 should be answered before it starts. DEC-017 replaced the dates in DEC-016.
- **Estimate:** 30–50 minutes for Claude Code and 30–60 minutes for the owner, before contingency. The basis is W6, which covered the same documents, plus time for edits. The work has not been tried, so this is a rough estimate.
- **If PB10 is accepted:** add 15–25 minutes for Claude Code and 10–20 minutes for the owner. This is a guess.
- **Output:** one pull request that states the six boundaries and adds no requirement. The owner reviews each change.

| Decision | Documents to change or check |
|---|---|
| PB1 | [Wiki](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md), [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md) section 3, [territorial governance](../TERRITORIAL_RELATIONSHIPS_AND_GOVERNANCE_SPECIFICATION.md) section 15 |
| PB2 | Wiki, [What If?](../WHAT_IF_SPECIFICATION.md), [mobility extensions](../domains/mobility/mobility-02-26-extensions-to-existing-infrastructure-monitor.md) section 32 |
| PB3 | Wiki, [public transport](../PUBLIC_TRANSPORT_SERVICE_DATA_AND_DISRUPTION_SPECIFICATION.md) section 4 |
| PB4 | [Data Standards](../DATA_STANDARDS.md), [project concept](../PROJECT_CONCEPT.md), What If?, Those Old Times section 8, Wiki section 4. Uses the words proposed in 27-04. |
| PB5 | [Product requirements](../PRODUCT_REQUIREMENTS.md), [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md), Data Standards. They stay proposals until the owner decides. |
| PB6 | Product requirements, project concept, and the [documentation index](../README.md), which has no entry for the [search specification](../SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md) |

That is 11 documents. Others may need a link or a word changed, because not every specification has been read in full.

## 8. Where the 11 prototype findings are handled

The findings are in the [prototype README](../../prototypes/wiki-reader/README.md#findings-for-the-specifications). They stay proposals until the milestone below decides. Specification changes that follow need their own review.

| Finding | Decided in | Also used in |
|---|---|---|
| F1 Place in a source belongs to each citation | 27-07, CMR-0064 | 27-04 gap list, 27-08 source display |
| F2 "Disputed" and "corrected" describe claims | 27-07, CMR-0066 | 27-04 status words, 27-08 review steps |
| F3 What readers see when a claim has no source | 27-08, CMR-0072 | 27-09 check, 27-13 |
| F4 Search by codes, with and without spaces | 27-07, CMR-0062 | 27-04 gap list, 27-14, CMR-0132 |
| F5 Store changes or full versions | 27-10 | 27-07, CMR-0065 prepares the options |
| F6 Show the earlier wording beside a correction | 27-08, CMR-0072 | 27-13 |
| F7 Article status can contradict its claims | 27-07, CMR-0066 | 27-09 check |
| F8 Store a repeated fact once | 27-07, CMR-0062 | 27-04 gap list |
| F9 Ordered lists need their own fields | 27-07, CMR-0063 | 27-04 gap list, 27-08 article families |
| F10 Pictures need a creator, licence, description and evidence label | 27-08, CMR-0072 | 27-04 gap list |
| F11 Mark calculated values, or never store them | 27-07, CMR-0066 | 27-04 gap list, 27-09 check |

The CMR-0062 to CMR-0066 and CMR-0132 entries use the lists in section 3.

## 9. Decisions for the project owner

The owner accepted every recommendation on 1 January 2027 (DEC-016).

| ID | Question | Accepted answer |
|---|---|---|
| Q1 | Replace the task text for 27-07, 27-12, 27-13 and 27-14 with the lists in section 3? | Yes, through one owner-reviewed roadmap update. IDs stay. |
| Q2 | Defer the 13 tasks in section 4? | Yes. Their work has no approval yet or has nothing to test. |
| Q3 | Use the short governance form for 27-10 too? | Yes. DEC-009 covers only 27-02, 27-03 and 27-06. |
| Q4 | Accept W17 for 1 to 5 February, with its estimate? | Yes. DEC-017 later replaced the dates with a place in the order (section 7). |
| Q5 | Add P13 to the risk register? | Yes |

None of these answers approves a prototype, implementation, real data, provider contact, deployment or release.

## 10. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0021 | A reviewed scope note with inclusions, exclusions and approval authority | Approved, section 1 |
| CMR-0022 | An owner and review date for every material assumption | Approved, section 1 |
| CMR-0023 | Each dependency with its current status | Approved, sections 2, 5 and 6 |
| CMR-0024 | A risk entry for each material failure mode, with an owner and trigger | Approved, section 6 and the [risk register](risk-register.md) |
| CMR-0025 | A decision record, or an explicit record that no decision was made | Approved, section 9 and DEC-016 |
| CMR-0026 | A task breakdown with measurable outputs and no hidden cross-team dependency | Approved, sections 2 to 7 |
