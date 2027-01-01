# Milestone 27-01: Assumptions, Dependencies and Risks

**Status:** Approved as written by the project owner on 1 January 2027. See DEC-007 in the [decision log](decision-log.md).

**Tasks:** CMR-0002, CMR-0003 and CMR-0004 in the [27-01 task list](milestones/2027-H1-parents-01.md#parent-27-01).

**Prepared:** 1 January 2027 by Claude Code, from repository documents, a local disk measurement and read-only GitHub checks.

**Scope:** first-quarter work in the order set by DEC-006 in the [decision log](decision-log.md).

The owner of every item below is the CMR project owner, who is the only approver. The review date for every item is 29 January 2027, as part of the first monthly review. The [roadmap](../ROADMAP.md) requires that review but sets no date, so the owner confirmed this one.

## 1. Assumptions (CMR-0002)

**Supported** means that the repository or a check on 1 January 2027 backs the assumption. **Unverified** means that it is plausible but has not been tested.

| ID | Type | Assumption | Basis | State | If it is wrong |
|---|---|---|---|---|---|
| A1 | Staffing | One person does all owner review and approval, with variable available time. | The [roadmap](../ROADMAP.md) assumes solo development and not full-time availability. | Supported. The hours available are not recorded. | The order of work slips, starting with reviews. |
| A2 | Timing | The pace of earlier projects carries over to CMR. | The roadmap bases its dates on commit counts from other projects. | Unverified. Commits do not measure reviewed CMR work. | The first-quarter windows are too short. |
| A3 | Timing | No external deadline applies to the first quarter. | The roadmap calls its dates estimates, and no document records an external deadline. | Supported | Scope must be cut instead of dates moved. |
| A4 | Technical | Claude Code stays available within its usage limits. | The roadmap assumes continued access within weekly limits. | Unverified. No usage observation has been recorded. | Drafting and checking slow down. |
| A5 | Technical | The laptop can hold first-quarter work. | Free disk space is far above the 5 GB minimum reserve. The [laptop-first plan](../development/AML_LAPTOP_FIRST_DEVELOPMENT_AND_STORAGE_PLAN.md) still has no entry in its measurement log. | Supported for documents and small samples only | Data and build steps wait for a new estimate. |
| A6 | Technical | The approved technology baseline suits a small Wiki pilot. | The baseline is approved for planning. The Wiki does not depend on the unselected vector-tile stack. | Unverified until 27-06 | Milestones 27-07 and 27-13 need rework. |
| A7 | Source | At least one source can be authorised in time for 27-15. | In the four AML category registers, 12 of 99 source entries record an open licence and 87 record an unknown one. The [readiness backlog](../data/portugal/aml-cross-category-source-readiness-backlog.md) records no candidate as eligible for a technical test. | Unverified | 27-15 uses synthetic data or moves. |
| A8 | Source | Source facts recorded in December 2026 remain correct for planning. | The category audits are desk-based and recent. | Unverified. Pages and licences can change. | Sources must be checked again before use. |
| A9 | Legal | Work before 27-15 needs no real dataset, personal data or legal claim. | Milestones 27-02 to 27-14 cover planning, design and prototypes. Prototypes must use synthetic or approved test data under the [supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md). | Supported | Separate approval is needed earlier. |
| A10 | Legal | The missing project licence does not block first-quarter work. | The repository has no licence file, and the owner does the work. | Unverified. It may matter as soon as someone else contributes or reuses content. | Outside contributions and reuse must wait for a decision. |

## 2. Dependencies (CMR-0003)

The milestone files do not state dependencies between individual first-quarter milestones. The links below are inferred from their expected outcomes. The owner approved them as written.

### Upstream inputs

| ID | Input | Needed by | Status on 1 January 2027 |
|---|---|---|---|
| D1 | Approved decision boundary and decisions DEC-001 to DEC-006 | All first-quarter work | Available |
| D2 | Canonical repository and automated checks | All first-quarter work | Available. GitHub does not enforce the checks. |
| D3 | Owner review time | Every approval | Available, but not measured |
| D4 | Claude Code and GitHub | Drafting, checks and publication | Available. Both are external services. |
| D5 | Product specifications and approval boundaries | 27-02 | Available. Reconciliation has not started. |
| D6 | [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md) and [Data Standards](../DATA_STANDARDS.md) | 27-04, 27-07, 27-09 | Available. The gap list has not started. |
| D7 | Source audits and registers | 27-05, 27-11, 27-15 | Partial. Most licences are unknown. |
| D8 | [Technology baseline](../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) | 27-06, 27-10 | Available for planning. Component choices still need validation. |
| D9 | [Wiki editorial governance](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) | 27-08, 27-11 | Available |

### Downstream consumers

| Output | Used by |
|---|---|
| 27-01 governance records | 27-02, 27-03 and every monthly review |
| 27-02 product boundaries | 27-04, 27-06 and 27-08 |
| 27-03 task breakdown and estimates | 27-12 |
| 27-04 data gap list | 27-07 and 27-09 |
| 27-05 source evaluation template | 27-11 and 27-15 |
| 27-06 technology review | 27-10 and 27-13 |
| 27-07 data slice and 27-08 article families | 27-11, 27-13 and 27-14 |
| 27-11 approved pilot scope | 27-13, 27-14 and 27-15 |

### Blocking dependencies

| ID | Blocked work | Waits for | Status |
|---|---|---|---|
| B1 | Completion of 27-01 | Evidence for CMR-0005 to CMR-0010 | Open |
| B2 | 27-13 and 27-14 prototypes | All prototype conditions, and an approved pilot scope from 27-11 | Not started |
| B3 | 27-15 import prototype with real data | One source with confirmed rights, and separate approval to acquire its data | Open. No source is authorised. |
| B4 | 27-16 Wiki implementation | All implementation gates and explicit owner approval | Not started |

The longest chain is 27-02, 27-04, 27-07, 27-11, then the March prototypes (27-13 to 27-15). A delay in any of them moves the prototypes. Source rights for B3 can be researched in parallel from January.

## 3. Risks (CMR-0004)

The owner approved all ten on 1 January 2027. P1 to P10 are now RISK-001 to RISK-010 in the [risk register](risk-register.md), which holds their current state. This table keeps the approved wording and is not updated. Likelihood and impact are judgements, not measurements.

| ID | Risk | Likelihood | Impact | Detection | Mitigation | Trigger |
|---|---|---|---|---|---|---|
| P1 | No source has confirmed rights in time, or a licence is misread. The import prototype stalls, or material is used without permission. | High | High | The registers still show unknown licences when 27-05 ends. | Start rights checks with the strongest candidates in January. Use synthetic data until one source is authorised. | No candidate has confirmed rights by 26 February 2027, or a publisher changes its terms. |
| P2 | Owner review becomes the bottleneck, because one person approves everything. | High | Medium | Drafts wait for review at the monthly review. | Keep drafts short, group small approvals and lower the scope before quality. | A draft needed by the next milestone waits for more than seven days. |
| P3 | Governance work uses up the quarter and the Wiki pilot is not ready. | Medium | High | The monthly review shows only planning documents. | Combine evidence for related tasks. Limit each task to the evidence it requires. | 27-04 has not started by 29 January 2027. |
| P4 | A wrong or unread change reaches `main`. The branch is unprotected, and Claude Code may merge without a separate request each time. | Medium | Medium | A later check fails, or the owner finds unexpected content. | Apply every DEC-002 condition. Consider a required check on `main`. Revert the faulty merge. | Any merge with a failed or missing check, or content the owner did not approve. |
| P5 | AI-drafted text is accepted as fact, or a document is read as an approval. | Medium | High | Owner review finds a claim without evidence. The documentation audit cannot detect this. | Link claims to evidence, label uncertainty and keep approvals in the decision log. | Any unsupported claim found on `main`. |
| P6 | Someone reuses or contributes content on a wrong understanding. The repository description says open source, but no licence is published. | Medium | Medium | An outside issue, pull request, fork or reuse question appears. | The owner decides on a licence, or corrects the description. | The first outside contribution or reuse request. |
| P7 | Personal or sensitive information is published in this public repository. | Medium | High | A scan before each push, or a report after publication. | Scan files and commit details before each push. Review the account privacy settings. | Any such information found in a commit, file or pull request. |
| P8 | A prototype starts before its conditions are met. | Low | High | The pull request has no link to completed prototype conditions. | Record the completed conditions before any code is written. | A request for prototype code before 27-11 is approved. |
| P9 | Claude Code becomes unavailable, or its limits are reached. | Medium | Low | A session stops or refuses work. | Keep tasks small and records in the repository, so that work can continue without it. | Work stops for more than three days. |
| P10 | The laptop fails and unpublished work is lost. | Low | Medium | The laptop or its disk reports errors. | Publish approved work promptly. GitHub holds the only known second copy. | Approved work stays unpublished for more than seven days. |

P6 describes a condition that already exists in part, so it should be reviewed first.

## 4. Questions for the project owner

1. **Review date. Decided on 1 January 2027.** The first monthly review is on 29 January 2027.
2. **Risks. Decided on 1 January 2027.** P1 to P10 enter the register without changes.
3. **Licence. Decided on 1 January 2027.** The missing licence is prepared as a decision under CMR-0005. No licence has been chosen.

## 5. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0002 | An assumption register with an owner and review date for every material assumption | Approved, section 1 |
| CMR-0003 | A dependency map that names each dependency and its current status | Approved, section 2 |
| CMR-0004 | A risk entry for each material failure mode, with an owner and trigger | Approved, section 3 and the [risk register](risk-register.md) |
