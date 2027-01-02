# CMR Decision Log

This log records project decisions made by the CMR project owner. It was created under milestone [27-01](milestones/2027-Jan-Apr.md). The [27-01 scope note](27-01-scope-note.md) states who may approve what.

## How to use this log

- Each entry has seven fields: ID, date, decision, reason, approver, evidence and status.
- Only the project owner approves an entry. Claude Code may draft entries, but a draft is not a decision.
- Status is one of: proposed, approved, deferred, superseded or withdrawn. Use deferred when the owner explicitly makes no decision.
- Keep old entries. When a decision changes, add a new entry and mark the old one as superseded.
- [Architecture](../PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md), [cost](../OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md) and [release](../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) decisions keep their own required fields. Link to those records from here instead of copying them.
- An entry grants only what it states. It does not replace the [supervised-development gates](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) or any separate approval.

## Entries

### DEC-001: Decision log location, fields and approval rule

- **ID:** DEC-001
- **Date:** 2027-01-01
- **Decision:** Keep one decision log at `docs/planning/decision-log.md` with the seven fields listed above. Only the project owner approves entries. Claude Code may draft them. Architecture, cost and release decisions keep their own required fields and are linked from the log.
- **Reason:** No general log existed, and the other 27-01 decisions need one place to be recorded.
- **Approver:** CMR project owner
- **Evidence:** Decision S3 in the [27-01 scope note](27-01-scope-note.md)
- **Status:** Approved

### DEC-002: Conditional merge authority for Claude Code

- **ID:** DEC-002
- **Date:** 2027-01-01
- **Decision:** Claude Code may merge a CMR pull request when all of these conditions are met: the change has been thoroughly reviewed, it stays within approved scope, the pull request is mergeable, all required checks pass, and no review issue is unresolved. If any condition fails, it must not merge. This authority does not allow the approved scope to grow.
- **Reason:** The rule existed only in session instructions. Recording it makes the authority and its limits visible. The owner remains responsible for merges under the [Claude Code workflow](../development/CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md).
- **Approver:** CMR project owner
- **Evidence:** Question Q3 in the [27-01 scope note](27-01-scope-note.md). First merge recorded under this rule: [pull request 110](https://github.com/ManuelCoimbra/coiman-roads/pull/110), which the owner also authorised directly.
- **Status:** Approved

Note on DEC-002: on 1 January 2027, `main` had no required checks configured in GitHub. GitHub therefore does not enforce the checks condition, and it must be verified before each merge.

### DEC-003: Canonical repository and working copy

- **ID:** DEC-003
- **Date:** 2027-01-01
- **Decision:** `ManuelCoimbra/coiman-roads` on GitHub, branch `main`, is the single canonical CMR repository. The clone on the project owner's laptop is the working copy.
- **Reason:** Project work needs one agreed source of truth. Work in the local copy becomes canonical only when it is merged into `main`.
- **Approver:** CMR project owner
- **Evidence:** Decision S1 in the [27-01 scope note](27-01-scope-note.md). When this was recorded, the working copy's last commit matched `main` at `f04f87a`, and CI had passed on that commit.
- **Status:** Approved

### DEC-004: Risk register location, fields and review rhythm

- **ID:** DEC-004
- **Date:** 2027-01-01
- **Decision:** Keep one risk register at `docs/planning/risk-register.md` with ten fields: ID, risk, likelihood, impact, detection, mitigation, owner, trigger, review date and status. Review it every month. It starts empty, and a risk is added only after the project owner has reviewed it.
- **Reason:** No register existed. Task CMR-0004 requires an entry, with an owner and a trigger, for each material failure mode, and the roadmap already requires a monthly review that includes risks.
- **Approver:** CMR project owner
- **Evidence:** Decision S4 in the [27-01 scope note](27-01-scope-note.md) and the [risk register](risk-register.md)
- **Status:** Approved

### DEC-005: No project board for now

- **ID:** DEC-005
- **Date:** 2027-01-01
- **Decision:** Work without a project board for now. Reconsider this in milestone [27-03](milestones/2027-H1-parents-01.md#parent-27-03), which splits the first quarter into small tasks.
- **Reason:** One person runs the project, there are no open issues, and the milestone files already list the tasks. A board would be a second place to keep up to date.
- **Approver:** CMR project owner
- **Evidence:** Decision S2 in the [27-01 scope note](27-01-scope-note.md). Whether an unused GitHub board already exists could not be checked with the access available.
- **Status:** Approved

### DEC-006: First-quarter order of work, January to March 2027

- **ID:** DEC-006
- **Date:** 2027-01-01
- **Decision:** Work on the first-quarter milestones in the order below. The order is provisional until the first monthly review. It changes no target window in the [period index](milestones/2027-Jan-Apr.md). Audit toolkit Phase 7 has no slot of its own, and its usage observations are recorded during normal tasks.
- **Reason:** Boundaries, tasks, data rules and source rules come before the Wiki design that depends on them. The pilot scope is approved before prototyping, and the quarter is reviewed last. The [risk register](risk-register.md) is still empty, so risks have not yet informed this order.
- **Approver:** CMR project owner
- **Evidence:** Decision S5 in the [27-01 scope note](27-01-scope-note.md)
- **Status:** Approved

| Month | Order of work after 27-01 |
|---|---|
| January | 27-02, 27-03, 27-04, 27-05, then start 27-06 |
| February | Finish 27-06, then 27-07, 27-08, 27-09, 27-10 |
| March | 27-11, 27-13, 27-14, 27-15, then 27-12 |

Note on DEC-006: this order authorises no prototype, implementation or data use. The March prototypes must meet their own gates, and 27-15 also needs separate approval for its data source.

### DEC-007: First-quarter assumptions, dependencies and risks

- **ID:** DEC-007
- **Date:** 2027-01-01
- **Decision:** Approve the 27-01 assumptions, dependency map and ten risks as written. Record the risks as RISK-001 to RISK-010. Hold the first monthly review on 29 January 2027. Prepare the missing project licence as a decision under CMR-0005.
- **Reason:** Tasks CMR-0002 to CMR-0004 require an owner and a review date or trigger for each item, and the roadmap sets no date for the first monthly review.
- **Approver:** CMR project owner
- **Evidence:** [27-01 assumptions, dependencies and risks](27-01-assumptions-dependencies-risks.md) and the [risk register](risk-register.md)
- **Status:** Approved

Note on DEC-007: approving a risk does not approve its mitigation. No licence, branch protection or data use is approved here.

### DEC-008: Project licences

- **ID:** DEC-008
- **Date:** 2027-01-01
- **Decision:** License the code under Apache-2.0, and the documentation and research records under CC BY 4.0, with `ManuelCoimbra` as copyright holder. Choose no licence for map data yet. Keep each source in its own layer with its licence recorded, publish any layer derived from OpenStreetMap under ODbL 1.0, and decide the licence for CMR's own data before the first dataset is published.
- **Reason:** The repository was described as open source but had no licence. These licences allow wide reuse, keep credit for the documentation and set clear contribution terms. Map data depends on sources that have not been chosen.
- **Approver:** CMR project owner
- **Evidence:** [27-01 licence options](27-01-licence-options.md) and [LICENSING.md](../../LICENSING.md)
- **Status:** Approved

Note on DEC-008: confirm the code licence again before the first product code in 27-13. Wiki articles are licensed separately in 27-08 or 27-11. This decision approves no dataset, source use, app store distribution or release.

### DEC-009: January work, capacity and deferred tasks

- **ID:** DEC-009
- **Date:** 2027-01-01
- **Decision:** Approve the January work breakdown and capacity estimate, with four hours a week for owner review and decisions. Defer ten tasks: CMR-0033, CMR-0035 to CMR-0039, CMR-0044 and CMR-0046 to CMR-0048. Milestones 27-02, 27-03 and 27-06 reuse the 27-01 governance records and state only the differences.
- **Reason:** The ten tasks need sample data, a runnable prototype or a data pipeline, which the January outcomes do not require and which have no approval. Repeating the same governance records would use time needed for the Wiki pilot. Four hours a week is above the highest estimate of 3.2 hours.
- **Approver:** CMR project owner
- **Evidence:** [27-01 work breakdown and capacity](27-01-work-breakdown-and-capacity.md)
- **Status:** Approved

Note on DEC-009: the deferred tasks keep their IDs and are not cancelled. CMR-0009 will record the owner, next action and review date for each one. This decision approves no data, prototype or pipeline.

### DEC-010: Close 27-01 and start 27-02

- **ID:** DEC-010
- **Date:** 2027-01-01
- **Decision:** Close milestone 27-01 and start milestone 27-02, limited to work items W5, W6 and W7. Accept the checkpoint, the five blockers and the next actions for the ten deferred tasks.
- **Reason:** Every expected outcome of 27-01 is confirmed or decided, every blocker has an owner, a next action and a review date, and none of them affects 27-02.
- **Approver:** CMR project owner
- **Evidence:** [27-01 checkpoint and next stage](27-01-checkpoint-and-next-stage.md)
- **Status:** Approved

Note on DEC-010: 27-02 is documentation only. This decision approves no prototype, implementation, data use, provider contact or release.

### DEC-011: Build the Wiki reader prototype first

- **ID:** DEC-011
- **Date:** 2027-01-01
- **Decision:** Build the local Wiki reader prototype described in the brief before starting 27-02. Download the packages listed there from the npm registry. License the prototype code under Apache-2.0. Keep the result uncommitted until the owner has reviewed it.
- **Reason:** A small working example tests the article model and the source display before more specification is written. It also reduces RISK-003.
- **Approver:** CMR project owner
- **Evidence:** [Wiki reader prototype brief](wiki-prototype-brief.md), which records how the eight prototype conditions are met
- **Status:** Approved

Note on DEC-011: this changes the order of work in DEC-006, but no target window. It approves no Wiki application, real data, deployment, public access or release.

### DEC-012: Extend the Wiki reader prototype

- **ID:** DEC-012
- **Date:** 2027-01-01
- **Decision:** Add a fifth made-up article about a town, one drawn placeholder picture for each article and one simple drawn map. Everything stays made up, local and uncommitted until the owner has reviewed it.
- **Reason:** The owner's reference articles rely on pictures, maps and places. The prototype could not test these within the first scope.
- **Approver:** CMR project owner
- **Evidence:** [Wiki reader prototype brief](wiki-prototype-brief.md), section 8
- **Status:** Approved

Note on DEC-012: the map is a drawing of an invented area. This decision approves no map data, map library, CMR Maps work, real image, new package or publication.

### DEC-013: First six product boundaries

- **ID:** DEC-013
- **Date:** 2027-01-01
- **Decision:** Accept the recommended option for PB1 to PB6:
  - **PB1:** The Wiki owns every article, also about the past. Those Old Times owns the dated map, timeline and events, and shows those articles.
  - **PB2:** What If? owns the one record of an unbuilt project until the work is verified as open. Wiki articles link to it, and the same editorial rules apply.
  - **PB3:** In the pilot, the Wiki describes a service and links to the operator's official page. It shows no timetables, fares or alerts of its own.
  - **PB4:** Data Standards owns three separate lists for every area: evidence quality, state in time, and project status. The Wiki keeps its own editorial steps. The exact words are proposed in 27-04.
  - **PB5:** The Data Foundation and Data Standards stay proposals. Their approval is decided after the 27-04 gap list and its corrections.
  - **PB6:** Use three named groups: foundations, shared subjects and later capabilities. Later capabilities wait for their own approval.
- **Reason:** Work in January and February depends on these six boundaries. Each subject gets one owner, and first-quarter work stays small.
- **Approver:** CMR project owner
- **Evidence:** [27-02 product boundaries](27-02-product-boundaries.md), section 3
- **Status:** Approved

Note on DEC-013: PB7 to PB10 are still open. No specification has been changed, and those changes are a separate task. This decision approves no implementation, real data, provider contact or release.

### DEC-014: 27-02 records and two new risks

- **ID:** DEC-014
- **Date:** 2027-01-01
- **Decision:** Approve the record of differences from 27-01 and the product boundary document. Add proposals P11 and P12 to the risk register as RISK-011 and RISK-012. PB7 to PB10 stay open, with no decision made yet.
- **Reason:** Tasks CMR-0011 to CMR-0015 require reviewed records, and a risk enters the register only after the owner has reviewed it.
- **Approver:** CMR project owner
- **Evidence:** [27-02 differences from 27-01](27-02-differences-from-27-01.md), [27-02 product boundaries](27-02-product-boundaries.md) and the [risk register](risk-register.md)
- **Status:** Approved

Note on DEC-014: this does not close 27-02, which still needs W7. It changes no existing risk and no specification.

### DEC-015: Close 27-02 and start 27-03

- **ID:** DEC-015
- **Date:** 2027-01-01
- **Decision:** Close milestone 27-02 and start milestone 27-03, limited to work items W8, W9 and W10. Accept the checkpoint and the next actions for the open items. Plan the task of applying DEC-013 to the specifications in W8. Until they are updated, DEC-013 applies where they differ from it.
- **Reason:** Every expected result of 27-02 exists, every open item has a next action and a review date, and none of them affects 27-03.
- **Approver:** CMR project owner
- **Evidence:** [27-02 checkpoint and next stage](27-02-checkpoint-and-next-stage.md)
- **Status:** Approved

Note on DEC-015: 27-03 is documentation only. PB7 to PB10 stay open. This decision approves no change to specifications, prototype, implementation, data use, provider contact or release.

### DEC-016: First-quarter tasks, review template and estimates

- **ID:** DEC-016
- **Date:** 2027-01-01
- **Decision:** Approve the first-quarter tasks (W8), and the monthly review template and estimate register (W9), with these five answers:
  - **Q1:** Replace the task text for 27-07, 27-12, 27-13 and 27-14 with the corrected lists, through one separate roadmap update that the owner reviews. IDs and target windows stay.
  - **Q2:** Defer 13 more tasks: CMR-0076 to CMR-0079, CMR-0085, CMR-0086, CMR-0088, CMR-0089 and CMR-0105 to CMR-0109.
  - **Q3:** Use the short governance form from DEC-009 for 27-10 too.
  - **Q4:** Apply DEC-013 to the specifications as W17, planned for 1 to 5 February 2027.
  - **Q5:** Add proposal P13 to the risk register as RISK-013.
- **Reason:** Four task lists do not match their expected outcomes. The deferred tasks have no approval yet or nothing to test. February work needs the decided boundaries in the specifications first.
- **Approver:** CMR project owner
- **Evidence:** [27-03 first-quarter tasks](27-03-first-quarter-tasks.md), [monthly review template](monthly-review-template.md) and [estimate register](estimate-register.md)
- **Status:** Approved

Note on DEC-016: this does not close 27-03, which still needs W10. The deferred tasks keep their IDs and are not cancelled. This decision approves no prototype, implementation, real data, provider contact, deployment or release.

### DEC-017: Roadmap update without predicted months

- **ID:** DEC-017
- **Date:** 2027-01-01
- **Decision:** Approve the roadmap update:
  - Replace the task text for 27-07, 27-12, 27-13 and 27-14 with the corrected lists from DEC-016.
  - Remove predicted months from the plan. The order of milestones, their dependencies and their approval gates now carry it. This replaces the months in DEC-006 and the dates for W17 in DEC-016.
  - Do W17 after 27-05 and before 27-06 is finished.
  - Decide PB7 before 27-11 starts, and check source rights (RISK-001) before 27-15 starts. If 26 February 2027 comes first, that date applies. The first monthly review stays on 29 January 2027.
- **Reason:** The work did not follow the predicted months, and two documents gave different months for the Wiki alpha. Four task lists did not match their expected outcomes.
- **Approver:** CMR project owner
- **Evidence:** [Roadmap](../ROADMAP.md), [milestone register](../DETAILED_MILESTONE_REGISTER.md) and [27-03 checkpoint and next stage](27-03-checkpoint-and-next-stage.md)
- **Status:** Approved

Note on DEC-017: IDs and file names keep their years and months as labels. Effort estimates stay. Earlier decisions and closed records keep their dates, because they show what was approved at the time. This decision approves no specification change, implementation, real data or release.

### DEC-018: Close 27-03 and start 27-04 and 27-05

- **ID:** DEC-018
- **Date:** 2027-01-01
- **Decision:** Close milestone 27-03 and start milestones 27-04 and 27-05, limited to work items W11 to W14. Accept the checkpoint and the next actions for the open items. Keep working without a project board, and look again in 27-12 or earlier if a second person joins or issues are opened.
- **Reason:** Every expected result of 27-03 exists, and no open item blocks 27-04 or 27-05. The reasons in DEC-005 for working without a board are still true.
- **Approver:** CMR project owner
- **Evidence:** [27-03 checkpoint and next stage](27-03-checkpoint-and-next-stage.md)
- **Status:** Approved

Note on DEC-018: 27-04 and 27-05 are documentation only. W14 reads published web pages only. The deferred tasks stay deferred. This decision approves no specification change, prototype, implementation, data download or use, provider contact, deployment or release.

### DEC-019: 27-04 data gap list and status words

- **ID:** DEC-019
- **Date:** 2027-01-01
- **Decision:** Accept the 27-04 data gap list and the recommended answers to Q1 to Q6:
  - **Q1:** Use the three lists of status words in section 3: evidence quality, state in time, and project status.
  - **Q2:** Keep a separate label for pictures, signs and reconstructed shapes: documented, reconstructed, hypothetical or illustration. This adds to PB4 in DEC-013.
  - **Q3:** Something from the past gets its own identifier only when it is a different thing.
  - **Q4:** Do not use a confidence value in the first Wiki work.
  - **Q5:** One person may mark something as verified at first. The record says who checked it and when. Claude Code never marks anything as verified. Look again in 27-11.
  - **Q6:** Each gap goes to the task named in the list. Decide on the approval of the Data Foundation and Data Standards at the end of 27-07.
- **Reason:** The documents mixed several questions in one list of words, and the shared data rules lacked exact details. The first Wiki work needs 18 of the 24 gaps answered.
- **Approver:** CMR project owner
- **Evidence:** [27-04 data gap list](27-04-data-gap-list.md)
- **Status:** Approved

Note on DEC-019: no specification has been changed. W17 applies the words later. The other proposed answers in the list stay recommendations until the named task decides. This decision approves no implementation, real data, provider contact or release.

### DEC-020: Test area, first sources and close 27-04

- **ID:** DEC-020
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q4:
  - **Q1:** Use the municipality of Oeiras as the test area for the first Wiki work, with the extent in section 2. 27-11 checks whether it has a good example of each type of article, and can choose another area.
  - **Q2:** In W14, first evaluate the population, boundary, railway, road and Oeiras station sources in section 4.
  - **Q3:** Defer the map release. Look again in 27-26, and decide at the Maps gate in 27-32.
  - **Q4:** Close milestone 27-04.
- **Reason:** One municipality keeps the review small. Of the three options, only Oeiras has a recorded open licence for railway stations. There is no map to assess, and Maps is not approved.
- **Approver:** CMR project owner
- **Evidence:** [27-04 test area, sources and map deferral](27-04-extent-and-sources.md) and [27-04 data gap list](27-04-data-gap-list.md)
- **Status:** Approved

Note on DEC-020: no source has confirmed rights yet, so blocker BL1 stays open. The six map and data tasks deferred in DEC-009 stay deferred. This decision approves no download, real data, provider contact, map, implementation or release.

### DEC-021: Source evaluation template

- **ID:** DEC-021
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q4:
  - **Q1:** Use the source evaluation template. Look again after W14 has used it five times.
  - **Q2:** Rights are confirmed only when the five conditions in section 3 are met. Sources that CMR cites but does not copy can have the result "Cite only".
  - **Q3:** Use the readiness states of the AML inventory. W17 changes the older list in the source register.
  - **Q4:** Check a source again before each download, import or publication, and at least once a year.
- **Reason:** Seven documents have their own list of source fields, and two use different readiness states. One form with clear conditions lowers the risk of a misread licence (RISK-001).
- **Approver:** CMR project owner
- **Evidence:** [Source evaluation template](source-evaluation-template.md)
- **Status:** Approved

Note on DEC-021: a rights decision is a project decision, not legal advice. No source has been evaluated, so blocker BL1 stays open, and so does milestone 27-05. No specification or source register has been changed. This decision approves no download, real data, provider contact, implementation or release.

### DEC-022: First rights decisions and close 27-05

- **ID:** DEC-022
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q4:
  - **Q1:** Rights are confirmed for five sources: population (SE-001), boundaries (SE-002), railways (SE-003), roads (SE-004), and national stations and halts (SE-006). The Oeiras station list (SE-005) is not usable, review pending.
  - **Q2:** Add the national station list to the source list as S15, and use it instead of the Oeiras list.
  - **Q3:** Propose the slice "Oeiras, names and population" for the import test in 27-15. 27-11 and 27-15 can still change it.
  - **Q4:** Defer publication of any data, and close milestone 27-05.
- **Reason:** The five sources meet the conditions in DEC-021. The licence version and origin of SE-005 are not clear. The slice is small, needs no map and contains no personal data.
- **Approver:** CMR project owner
- **Evidence:** [27-05 source evaluations](27-05-source-evaluations.md) and [source evaluation template](source-evaluation-template.md)
- **Status:** Approved

Note on DEC-022: the rights cover only the intended use in the evaluations: facts for articles in the first Wiki work, and a possible import test in 27-15. For these five sources, missing rights no longer block 27-15 (BL1). It still needs the prototype conditions and approval for each exact download. RISK-001 stays in the register for the review on 29 January 2027. The tasks deferred in DEC-009 stay deferred. This decision approves no download, real data, provider contact, map, prototype, specification change, implementation or release, and does not start 27-06.

### DEC-023: Clean-up of repeated text and start of W17

- **ID:** DEC-023
- **Date:** 2027-01-01
- **Decision:** Accept PB10: clean up repeated and outdated text once, as part of W17. Start W17.
- **Reason:** The clean-up removes text that could mislead. It changes wording and links, not requirements.
- **Approver:** CMR project owner
- **Evidence:** [27-02 product boundaries](27-02-product-boundaries.md), PB10, and [W17 specification changes](w17-specification-changes.md)
- **Status:** Approved

Note on DEC-023: the owner reviews the specification changes separately. PB7 to PB9 stay open. This decision approves no new requirement, implementation, real data, provider contact or release, and does not start 27-06.

### DEC-024: W17 specification changes

- **ID:** DEC-024
- **Date:** 2027-01-01
- **Decision:** Accept the W17 changes and the recommended answers to Q1 to Q4:
  - **Q1:** Accept the changes for the boundaries, the status words and the clean-up.
  - **Q2:** Accept the changes in the release criteria, the aviation coverage plan and the provider correspondence.
  - **Q3:** Research and data sources is a shared foundation. This adds to PB6 in DEC-013.
  - **Q4:** Leave the overlaps about fuel station choice and literary sources. Look again when that work starts.
- **Reason:** The specifications now match the approved boundaries and use one set of status words.
- **Approver:** CMR project owner
- **Evidence:** [W17 specification changes](w17-specification-changes.md)
- **Status:** Approved

Note on DEC-024: W17 is done. The Data Foundation and Data Standards stay proposals. This decision approves no implementation, real data, provider contact or release, and does not start 27-06.

### DEC-025: Start 27-06

- **ID:** DEC-025
- **Date:** 2027-01-01
- **Decision:** Start milestone 27-06, the technology review.
- **Reason:** W17 is done, so its inputs are ready.
- **Approver:** CMR project owner
- **Evidence:** [First-quarter tasks](27-03-first-quarter-tasks.md), section 2
- **Status:** Approved

Note on DEC-025: 27-06 is review only. It approves no prototype, technology change, implementation or release.

### DEC-026: Technology review

- **ID:** DEC-026
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q5:
  - **Q1:** Accept the list of technology decisions and its order.
  - **Q2:** Try the database first in 27-15, by importing the one source into a local PostgreSQL. The backend waits for 27-16.
  - **Q3:** Keep each architecture decision record in its own file in `docs/architecture/`, with a short entry here.
  - **Q4:** Add proposal P14 to the risk register as RISK-014.
  - **Q5:** Correct the two references to the technology baseline in the Data Foundation.
- **Reason:** The first Wiki work needs a few technology decisions, and the rest can wait. 27-15 is already a data test.
- **Approver:** CMR project owner
- **Evidence:** [27-06 technology review](27-06-technology-review.md)
- **Status:** Approved

Note on DEC-026: no technology has been chosen or changed. This decision approves no test, installation, prototype, real data or implementation. 27-15 keeps its own conditions.

### DEC-027: Close 27-06 and start 27-07

- **ID:** DEC-027
- **Date:** 2027-01-01
- **Decision:** Accept the 27-06 checkpoint. Close milestone 27-06 and start 27-07. Split this log into smaller files at the monthly review on 29 January 2027.
- **Reason:** The expected result of 27-06 exists, and nothing blocks 27-07.
- **Approver:** CMR project owner
- **Evidence:** [27-06 checkpoint and next stage](27-06-checkpoint-and-next-stage.md)
- **Status:** Approved

Note on DEC-027: 27-07 is documentation only, with made-up examples. This decision approves no real data, prototype, technology, implementation or release.

### DEC-028: First data slice and the two data documents

- **ID:** DEC-028
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q7:
  - **Q1:** Accept the data slice and its 26 rules as version 1.
  - **Q2:** Propose the short random code as the form of the identifier. 27-10 decides.
  - **Q3:** Propose storing a full copy of each changed claim. 27-10 decides.
  - **Q4:** Test assumption A11 in 27-11, with one real article of each type on paper.
  - **Q5:** Approve the Data Foundation and Data Standards as concept-stage requirements. This replaces PB5 in DEC-013.
  - **Q6:** Keep the slice rules in their own document until 27-15 has tested them. The Data Foundation links to them.
  - **Q7:** Close milestone 27-07 and start 27-08.
- **Reason:** The slice answers most gaps from 27-04, and other approved documents already depend on the two data documents.
- **Approver:** CMR project owner
- **Evidence:** [First data slice](27-07-data-slice.md) and [made-up examples](27-07-made-up-examples.md)
- **Status:** Approved

Note on DEC-028: PB7 to PB9 stay open. 27-08 is documentation only. This decision approves no real data, database, prototype, technology, implementation or release.

### DEC-029: Article families and editorial rules

- **ID:** DEC-029
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q8:
  - **Q1:** Accept five article families with seven templates, and rules E1 to E24, as version 1.
  - **Q2:** Things from the past use the template of their type. This replaces the "historical subject" template in gap DG1 (27-04).
  - **Q3:** A claim without a source is not published.
  - **Q4:** The word "Corrected" opens the earlier wording when the meaning was wrong.
  - **Q5:** Text can be removed from old versions for privacy or legal reasons. This is an exception to rule R25 in DEC-028.
  - **Q6:** Readers see when AI tools helped to write an article, and that a person reviewed it.
  - **Q7:** Decide the licence of article text in 27-11, before the first real article.
  - **Q8:** Close milestone 27-08 and start 27-09.
- **Reason:** The rules cover every type of thing in the slice, and the made-up articles follow them. Real articles test them in 27-11.
- **Approver:** CMR project owner
- **Evidence:** [Article families and editorial rules](27-08-article-families.md) and [example articles](27-08-example-articles.md)
- **Status:** Approved

Note on DEC-029: publication stays deferred. 27-09 defines checks only, and new check code needs the prototype conditions. This decision approves no real article, source use, publication, prototype or implementation.

### DEC-030: Minimum quality checks

- **ID:** DEC-030
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q6:
  - **Q1:** Accept the 28 checks and their results as version 1.
  - **Q2:** Check a fact again after 12 or 24 months, depending on its kind. Facts that have ended have no period.
  - **Q3:** If one record in an imported file fails a "stop" check, import nothing from that file.
  - **Q4:** Keep real article text and review records out of the public repository until 27-10 decides where they are stored.
  - **Q5:** Use the good and bad examples as required tests for 27-13 and 27-15.
  - **Q6:** Close milestone 27-09 and start 27-10.
- **Reason:** The checks cover the approved rules that a computer can test. In a temporary test, they caught all 41 planted mistakes.
- **Approver:** CMR project owner
- **Evidence:** [Minimum quality checks](27-09-quality-checks.md) and [good and bad examples](27-09-good-and-bad-examples.md)
- **Status:** Approved

Note on DEC-030: the quality of real data is still unknown. The review periods are judgements, to be looked at again after the first real articles. This decision approves no check code, real data, import, prototype or publication.

### DEC-031: First architecture decisions and PB7

- **ID:** DEC-031
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q5:
  - **Q1:** Approve ADR-0001 to ADR-0007. ADR-0001 and ADR-0006 are accepted. The other five are accepted, to be confirmed by test.
  - **Q2:** Add RISK-015 and the new estimate for 27-11.
  - **Q3:** Keep real drafts in a folder outside the repository, with a copy on a second device. The device is not named yet.
  - **Q4:** Every map of a real place needs the approval for Maps (PB7). Simple locator maps stay as the fallback.
  - **Q5:** Close milestone 27-10 and start 27-11.
- **Reason:** The records follow the approved technology baseline and keep the first Wiki small. Each uncertain choice has a test that can change it.
- **Approver:** CMR project owner
- **Evidence:** [27-10 architecture decisions](27-10-architecture-decisions.md), which links to each record
- **Status:** Approved

Note on DEC-031: PB8 and PB9 stay open. In 27-11, the owner approves the list of articles and sources before any real article is written. This decision approves no installation, prototype, test, download, real data, spending, implementation or release.

### DEC-032: Articles and sources for the paper test

- **ID:** DEC-032
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q6:
  - **Q1:** Write the eight listed articles on paper. Numbers 4 and 7 come first, and the owner reviews them before the rest.
  - **Q2:** Use the Rossio tunnel in Lisboa for this test only. The test area does not change.
  - **Q3:** Claude Code may fetch the DGT records for Oeiras and its parishes, the INE population for Oeiras, and the linked laws and studies as PDF. They stay outside the repository.
  - **Q4:** Write the eight articles in European Portuguese only.
  - **Q5:** Article text gets the licence CC BY 4.0.
  - **Q6:** Keep a copy of the drafts on an external disk or USB stick. The owner has not named the device yet.
- **Reason:** Real articles are the only way to test assumption A11. Eight short ones show the limits of the rules at a low cost.
- **Approver:** CMR project owner
- **Evidence:** [Articles and sources](27-11-articles-and-sources.md)
- **Status:** Approved

Note on DEC-032: RISK-015 stays open until the device is named. This decision approves no other download, publication, map, import, provider contact, prototype or implementation.

### DEC-033: First two articles and three sources

- **ID:** DEC-033
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q7 and Q8, and "Yes" to Q9:
  - **Q7:** SE-007, SE-008 and SE-009 get the rights decision "Cite only".
  - **Q8:** Claude Code may download the station list SE-006 as an Excel file, and keep it outside the repository.
  - **Q9:** The first two drafts are good enough. The other six are written in the same way.
- **Reason:** The drafts follow the approved templates, and their gaps are shown openly.
- **Approver:** CMR project owner
- **Evidence:** [First two articles, results and source forms](27-11-first-two-articles.md)
- **Status:** Approved

Note on DEC-033: no claim is verified by this decision. The backup device of DEC-032 is still not named. This decision approves no other download, publication, map, import, provider contact, prototype or implementation.

### DEC-034: Results of the eight articles

- **ID:** DEC-034
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q10 to Q12:
  - **Q10:** SE-010 to SE-013 get the rights decision "Cite only". It also covers the extra pages of SE-008 and SE-009 that the drafts use.
  - **Q11:** The answers to findings T9 to T15 are accepted. The data slice does not change.
  - **Q12:** The owner first reviews the drafts of the Viaduto da Fonte de Ouro and the Túnel do Rossio, and notes the time.
- **Reason:** The templates fit the eight real things with small gaps. The size of the pilot needs a measured review time.
- **Approver:** CMR project owner
- **Evidence:** [Results of the eight articles](27-11-eight-articles.md)
- **Status:** Approved

Note on DEC-034: no claim is verified by this decision, assumption A11 stays open, and the backup device is still not named. This decision approves no download, purchase, publication, map, import, provider contact, prototype or implementation.

Update, 2027-01-01: the owner named a USB stick as the backup device of DEC-032 (Q6). The first copy of the drafts was made and compared on the same day.

### DEC-035: Wiki pilot scope

- **ID:** DEC-035
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q13 to Q17, and close 27-11:
  - **Q13:** The pilot has 20 articles about Oeiras. Seven drafts exist and 13 are new.
  - **Q14:** Both dates for the start of the Rossio tunnel works stay, as "Disputed".
  - **Q15:** One person may verify statements alone. The answers are "yes", "no" with the correct value, or "cannot tell".
  - **Q16:** The pilot rules are accepted. Portuguese comes first, and English before any public release. Publication is deferred and looked at again after 27-16.
  - **Q17:** Milestone 27-11 is closed. Assumption A11 is "supported, with limits". The other six drafts are reviewed in the pilot. This replaces the part of DEC-034 that kept A11 open.
- **Reason:** The measured review time shows that one person can check 20 articles. The sample is small, so the time may change.
- **Approver:** CMR project owner
- **Evidence:** [Pilot scope](27-11-pilot-scope.md)
- **Status:** Approved

Note on DEC-035: the 13 new drafts need a separate go-ahead. This decision approves no publication, download, map, import, provider contact, prototype or implementation.

### DEC-036: Second Wiki prototype

- **ID:** DEC-036
- **Date:** 2027-01-01
- **Decision:** Accept the brief for 27-13 and the recommended answers to Q1 to Q6:
  - **Q1:** The purpose, scope and criteria D1 to D14 are accepted.
  - **Q2:** The prototype uses made-up articles only.
  - **Q3:** It has a new folder, `prototypes/wiki-articles/`, the same 11 packages as the first prototype, and the licence Apache-2.0.
  - **Q4:** Claude Code may download these packages and run `npm audit`.
  - **Q5:** The owner does the screen reader test with Narrator, with a short guide.
  - **Q6:** Claude Code builds it, and it stays uncommitted until the owner has reviewed it.
- **Reason:** The first prototype did not test pages built ahead of time, long articles, the approved checks or a screen reader.
- **Approver:** CMR project owner
- **Evidence:** [Prototype brief](27-13-prototype-brief.md). It records the eight prototype conditions.
- **Status:** Approved

Note on DEC-036: this decision approves no Wiki application, real data, other package, deployment, public access or release.

Change to DEC-036, 2027-01-01: the owner uses NVDA instead of Narrator for the screen reader test (Q5). NVDA shows the spoken text on the screen, so the result can be checked in a recording. The five tasks and criterion D12 stay the same.

### DEC-037: Wiki search test

- **ID:** DEC-037
- **Date:** 2027-01-01
- **Decision:** Accept the brief for 27-14 and the recommended answers to Q1 to Q6:
  - **Q1:** The purpose, scope and criteria H1 to H9 are accepted.
  - **Q2:** The matching rules M1 to M7 and the order of results are accepted for this test.
  - **Q3:** A typing mistake gives only a suggestion, and only when nothing is found (M8).
  - **Q4:** Search covers names, codes, types and municipalities, and not the text of articles.
  - **Q5:** It is built in the 27-13 prototype, `prototypes/wiki-articles/`, with the same packages.
  - **Q6:** The code starts after the owner's screen reader test for 27-13.
- **Reason:** The first prototype did not test similar names, things without an article or speed.
- **Approver:** CMR project owner
- **Evidence:** [Search brief](27-14-search-brief.md). It records the eight prototype conditions.
- **Status:** Approved

Note on DEC-037: this decision approves no Wiki application, real data, search engine, database, deployment, public access or release.

Change to DEC-037, 2027-01-01: the code starts before the owner's screen reader test for 27-13 (Q6). The article pages do not change, so the later test still covers the pages that the owner reviewed. Milestone 27-13 stays open until that test is done.

### DEC-038: Findings of the article and search tests

- **ID:** DEC-038
- **Date:** 2027-01-01
- **Decision:** Accept the recommended answers to Q1 to Q10 on findings F12 to F21:
  - **Q1 (F12):** In an article that already needs correction, a statement without a source gives a notice and does not stop the build.
  - **Q2 (F13):** The history shows whether an "Unverified" statement never had a source (hidden) or lost it (shown).
  - **Q3 (F14):** When a shared statement is corrected, every affected article gets a history entry. This is tested in 27-15.
  - **Q4 (F15):** The day when each statement changed is also stored. This is tested again in 27-15.
  - **Q5 (F16, F17):** Repeated source numbers in long lists stay. The source panel stays open after its link is followed.
  - **Q6 (TD7):** The pilot needs no separate search engine.
  - **Q7 (F18):** The search is remembered in its browser tab only, and not in the address. This is built and checked before 27-16.
  - **Q8 (F19):** "E" before a number is part of a code, and is not ignored.
  - **Q9 (F20):** Results with the same name, type and municipality also show the parish or the nearest place.
  - **Q10 (F21):** There is no rule yet for short forms and Roman numbers. Real examples are collected in the pilot first.
- **Reason:** The tests showed gaps and conflicts in the approved rules.
- **Approver:** CMR project owner
- **Evidence:** [Prototype results](../../prototypes/wiki-articles/README.md)
- **Status:** Approved

Note on DEC-038: milestones 27-13 and 27-14 stay open until the screen reader test is done. The specifications change only when 27-13 closes. This decision approves no publication, start of 27-15 or 27-16, real data, deployment or release.

### DEC-039: Close 27-13 and 27-14

- **ID:** DEC-039
- **Date:** 2027-01-02
- **Decision:** Accept the recommended answers to Q1 to Q4:
  - **Q1:** The screen reader test of the articles (D12) passes.
  - **Q2:** The search passes its keyboard and screen reader test (H5). The suggestion for a misspelt name was not heard, and 27-16 tests it.
  - **Q3:** ADR-0005 is confirmed by the test.
  - **Q4:** Milestones 27-13 and 27-14 are closed. The tested article rules move into the Wiki specification, with the changes from DEC-038.
- **Reason:** All criteria of both briefs have a result, and the owner reviewed the pages and the search.
- **Approver:** CMR project owner
- **Evidence:** [Prototype results](../../prototypes/wiki-articles/README.md)
- **Status:** Approved

Note on DEC-039: this decision approves no publication, start of 27-15 or 27-16, real data, deployment or release. The owner sees the text of the specification before it is published.
