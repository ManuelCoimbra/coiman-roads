# Milestone 27-01: Checkpoint, Blockers and Next Stage

**Status:** Approved by the project owner on 1 January 2027. Milestone 27-01 is closed and 27-02 can start. See DEC-010 in the [decision log](decision-log.md).

**Tasks:** CMR-0008, CMR-0009 and CMR-0010 in the [27-01 task list](milestones/2027-H1-parents-01.md#parent-27-01).

**Checkpoint date:** 1 January 2027, 14:10 WET. Prepared by Claude Code from the repository and GitHub.

## 1. Checkpoint (CMR-0008)

The [period index](milestones/2027-Jan-Apr.md) set the start of 27-01 for 1 January 2027 at 13:00 WET. It expected the working repository, project board, decision log, risk register and first-quarter priorities to be confirmed.

### Expected outcome

| Expected | Result | Decision |
|---|---|---|
| Working repository | Confirmed | DEC-003 |
| Project board | Decided: no board for now, reviewed again in 27-03 | DEC-005 |
| Decision log | In use | DEC-001 |
| Risk register | In use, with ten open risks | DEC-004, DEC-007 |
| First-quarter priorities | Set, provisional until the first monthly review | DEC-006 |

### Tasks

| Task | State | Evidence |
|---|---|---|
| CMR-0001 | Completed and published | [Scope note](27-01-scope-note.md) |
| CMR-0002 to CMR-0004 | Completed and published | [Assumptions, dependencies and risks](27-01-assumptions-dependencies-risks.md), [risk register](risk-register.md) |
| CMR-0005 | Completed and published | [Licence options](27-01-licence-options.md), DEC-008 |
| CMR-0006, CMR-0007 | Completed, published together with this document | [Work breakdown and capacity](27-01-work-breakdown-and-capacity.md), DEC-009 |
| CMR-0008, CMR-0009 | Completed | Sections 1 and 2 |
| CMR-0010 | Completed: next stage approved | Section 3, DEC-010 |

No 27-01 task is blocked. Ten tasks in 27-04 and 27-05 are deferred. They are listed in section 2.

### Variances

1. **Project board:** the index expected one. The owner chose to work without it for now.
2. **Licences:** the index did not mention them. They were chosen and published under CMR-0005, because the repository had none.
3. **Task lists:** the lists for 27-04, 27-05 and 27-12 ask for work that their outcomes do not require. DEC-009 settles 27-04 and 27-05. The list for 27-12 is still open.
4. **Capacity:** the owner has four hours a week for review and decisions. Total hours, days off and competing projects were not stated.

## 2. Blockers and deferred work (CMR-0009)

The CMR project owner owns every item. Claude Code can draft each next action. Every item is reviewed on 29 January 2027, at the first monthly review. W numbers refer to the [work breakdown](27-01-work-breakdown-and-capacity.md).

### Blockers

| ID | Blocked work | Reason | Next action |
|---|---|---|---|
| BL1 | 27-15, if it uses real data | No source has confirmed rights and approval | Complete the source template (W13) and evaluate the strongest candidates (W14) |
| BL2 | 27-13 and 27-14 prototypes | The prototype conditions and the pilot scope from 27-11 are missing | List the missing conditions for each prototype in W8 |
| BL3 | 27-16 Wiki implementation | The implementation gates are not met, and the owner has not approved it | List the missing gates in W8 |
| BL4 | Legal, clinical and safety claims | No specialist reviewer is appointed | Keep these claims out of first-quarter work. Name a reviewer before any such claim is needed. |
| BL5 | 27-12 quarter review | Its task list describes map work | Propose a corrected task list in W8, for an owner-reviewed roadmap update |

None of these blocks 27-02.

### Deferred tasks

The four data tasks have the same task types as tasks in 27-15. The six map tasks have the same types as tasks in later Maps milestones. The next actions below avoid doing the work twice.

| Task | Waits for | Next action |
|---|---|---|
| CMR-0033 Check geometry integrity | Approved sample data | Consider it with the map test area in 27-26 |
| CMR-0035 Prototype map presentation | Prototype conditions and Maps approval | Consider it at the Maps gate in 27-32 |
| CMR-0036 Build approved pipeline | Maps approval and authorised data | Consider it at the Maps gate in 27-32 |
| CMR-0037 Test interaction and search | A map prototype from CMR-0035 | Keep deferred until CMR-0035 is approved |
| CMR-0038 Test offline behaviour | A pipeline from CMR-0036 | Plan it in the architecture validation in 27-28 |
| CMR-0039 Benchmark quality and performance | A prototype, a pipeline and approved thresholds | Plan it in the architecture validation in 27-28 |
| CMR-0044 Profile sample data | Approved test data | Combine it with CMR-0144 in 27-15 |
| CMR-0046 Build a controlled import prototype | Prototype conditions, and approval for any real data | Combine it with CMR-0146 in 27-15 |
| CMR-0047 Validate records | An import prototype | Combine it with CMR-0147 in 27-15 |
| CMR-0048 Test change handling | An import prototype | Combine it with CMR-0148 in 27-15 |

"Combine" means that one piece of evidence can serve both tasks. Both IDs stay in the register.

## 3. Request for the next stage (CMR-0010)

**Decision requested:** close 27-01 and start 27-02. **Approved on 1 January 2027 (option 1).**

| Item | Content |
|---|---|
| Work | W5, W6 and W7: a short record of what differs from 27-01, the product boundary table, and the closing checkpoint |
| Result | One table showing the four product areas and the shared foundations, the document that owns each one, and every open boundary decision |
| Owner time | 55–100 minutes before contingency |
| Claude Code time | 35–55 minutes before contingency |
| Limits | Documentation only. No product scope changes without a separate owner decision. |

**Options**

1. **Approve.** 27-01 closes, and 27-02 can start.
2. **Approve with changes.** The owner states what must change first.
3. **Reject.** 27-01 stays open, and the reason is recorded.

**Recommendation: approve.** All expected outcomes are confirmed or decided, every blocker has a next action, and none of them affects 27-02.

This approval does not authorise any prototype, implementation, data use, provider contact or release. It is recorded as DEC-010 in the [decision log](decision-log.md).

## 4. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0008 | A dated checkpoint report that explains completed, blocked and deferred work | Approved, section 1 |
| CMR-0009 | An owner, next action and review date for every blocker | Approved, section 2 |
| CMR-0010 | A recorded approval or rejection | Approved, DEC-010 |
