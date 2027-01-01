# Milestone 27-01: Work Breakdown and Capacity

**Status:** Approved by the project owner on 1 January 2027, with four hours a week for review and decisions. See DEC-009 in the [decision log](decision-log.md).

**Tasks:** CMR-0006 and CMR-0007 in the [27-01 task list](milestones/2027-H1-parents-01.md#parent-27-01).

**Prepared:** 1 January 2027 by Claude Code, from repository documents, pull request times and the usage indicators visible in the app.

**Scope:** the rest of 27-01, and January work up to the monthly review on 29 January 2027. Milestone 27-03 breaks down February and March, so this document does not.

## 1. Findings that affect the plan

**F1. Ten tasks in 27-04 and 27-05 do not fit January.** The [period index](milestones/2027-Jan-Apr.md) expects a gap list from 27-04 and a source evaluation template from 27-05. Their task lists also ask for work that needs sample data, a runnable prototype or a data pipeline:

| Milestone | Tasks | What they need first |
|---|---|---|
| 27-04 | CMR-0033, CMR-0035, CMR-0036, CMR-0037, CMR-0038, CMR-0039 | Approved data, the prototype conditions, and the separate [Maps implementation approval](../PROJECT_CONCEPT.md) where it applies |
| 27-05 | CMR-0044, CMR-0046, CMR-0047, CMR-0048 | Approved test data, and separate approval for any real data |

The owner approved deferring these ten tasks. Their IDs stay unchanged. CMR-0009 will record the owner, next action and review date for each deferral. CMR-0040 and CMR-0050 can then close with a recorded decision to defer.

Assumption A9 in the [27-01 assumptions](27-01-assumptions-dependencies-risks.md) says that no real dataset is needed before 27-15. That holds because these tasks are deferred.

**F2. The same ten governance tasks repeat.** Milestones 27-02, 27-03 and 27-06 each repeat the task types already used in 27-01. That is 30 more governance tasks, which is the situation RISK-003 describes. The owner approved one short record per milestone that states only what differs from the 27-01 records.

**F3. The task list for 27-12 does not match its outcome.** The index expects a first-quarter review, but the tasks describe geographic and map work. Milestone 27-03 should check every first-quarter task list for this problem.

## 2. Work breakdown (CMR-0006)

The CMR project owner owns every item and approves every output. Claude Code drafts and checks. No other person or team is involved. The estimates are explained in section 3.

| ID | Work and related tasks | Measurable output | Needs first | Claude Code (min) | Owner (min) |
|---|---|---|---|---|---|
| W1 | Work breakdown and capacity: CMR-0006, CMR-0007 | This document, approved with weekly hours filled in. Done. | DEC-006, DEC-007 | 10–15 | 15–25 |
| W2 | 27-01 checkpoint: CMR-0008 | Dated report of completed, blocked and deferred work | W1 | 5–10 | 10–15 |
| W3 | 27-01 blockers: CMR-0009 | Every blocker has an owner, an action and a review date. Deferrals are recorded. | W2 | 5–10 | 10–20 |
| W4 | 27-01 next stage: CMR-0010 | Recorded approval or rejection to start 27-02 | W3 | 5–10 | 5–10 |
| W5 | 27-02 governance differences: CMR-0011 to CMR-0014 | One record that lists only changes from 27-01 | W4 | 10–15 | 15–25 |
| W6 | 27-02 product boundaries: CMR-0015 | A table of the four product areas and shared foundations, with the owning document and every open decision | W5 | 20–30 | 30–60 |
| W7 | 27-02 close: CMR-0016 to CMR-0020 | Checkpoint and recorded next-stage decision | W6 | 5–10 | 10–15 |
| W8 | 27-03 first-quarter tasks: CMR-0021 to CMR-0026 | Every milestone from 27-06 to 27-15 has tasks, outputs and gates. Mismatched task lists are identified. | W7 | 20–30 | 30–60 |
| W9 | 27-03 review record and estimates: CMR-0027 | A monthly review template and a baseline estimate register | W8 | 10–15 | 15–20 |
| W10 | 27-03 close: CMR-0028 to CMR-0030 | Checkpoint, next-stage decision, and the board decision from DEC-005 reviewed | W9 | 5–10 | 10–15 |
| W11 | 27-04 data gap list: CMR-0034, as documentation only | A list of gaps in entity types, identifiers, relationships, provenance, dates and geometry | W7 | 20–30 | 30–60 |
| W12 | 27-04 extent and sources: CMR-0031, CMR-0032, CMR-0040 | A reviewed test extent, a source list from existing audits, and a recorded deferral | W11 | 15–20 | 20–30 |
| W13 | 27-05 source evaluation template | A template that covers the eight fields named in the period index | W7 | 10–15 | 15–30 |
| W14 | 27-05 desk evaluation: CMR-0041 to CMR-0043, CMR-0045, CMR-0049, CMR-0050 | The template completed for the strongest candidates, from published pages only, with a rights decision for each | W13 | 20–40 | 30–60 |
| W15 | 27-06 start: CMR-0051 to CMR-0055 | A list of technology decisions that need a prototype or a decision record | W6, W11 | 15–20 | 20–40 |
| W16 | First monthly review | A completed review record, with RISK-001 to RISK-010 reviewed | W9 | 10–15 | 20–30 |
| | **Total** | | | **185–295** | **285–515** |

The items that depend on outside services are W14, which needs public web pages, and every publication step, which needs GitHub. W11 and W13 can run in either order after W7. W13 and W14 support RISK-001, so starting them early is useful.

## 3. Capacity estimate (CMR-0007)

### How the estimates were made

- **Claude Code time** covers reading, drafting and checking. The only CMR evidence is this milestone on 1 January 2027. The pull requests for CMR-0002 to CMR-0004 and for CMR-0005 were merged 12 and 9 minutes after the previous ones. Each interval includes drafting, checks, the owner's decisions and publication.
- **Owner time** is an assumption. The 27-01 records have about 1,100 to 1,850 words each. Careful reading takes roughly 10 minutes, and the rest is time to decide. The owner's actual review time was not measured.
- One session on one day is weak evidence. These figures need correcting at the first monthly review.

### Needed from 1 to 29 January 2027

| | Estimate | With 50% contingency | Average per week, over four weeks |
|---|---|---|---|
| Claude Code | 3.1–4.9 hours | 4.6–7.4 hours | 1.2–1.8 hours |
| Owner review and decisions | 4.8–8.6 hours | 7.1–12.9 hours | 1.8–3.2 hours |

The contingency is 50% because the evidence is thin. It covers corrections, failed checks and questions that need research. It does not cover the ten deferred tasks.

### Available, as stated by the project owner on 1 January 2027

| Item | Value |
|---|---|
| Hours per week for CMR, January 2027 | Not stated |
| Of these, hours for review and decisions | 4 |
| Weeks or days with no availability | Not stated |
| Other projects that share the same hours or tool limits | Not stated |

**Result:** four hours a week is above the highest estimate of 3.2 hours, so the whole list fits, including contingency. This assumes that all four weeks are available.

**If the hours change:** with at least 3.2 hours a week for review and decisions, the whole list fits, including contingency. With less than 1.8 hours, it does not fit, and the lowest-priority work moves to February in this order: W15, W12, then W14. W1 to W11, W13 and W16 stay. They need 1.3 to 2.4 hours a week, including contingency. Moving work out of January changes a target window, so it needs an owner-reviewed roadmap update.

### Tool limits

- Claude Code has a five-hour limit and a weekly limit. The [usage plan](../development/CLAUDE_CODE_USAGE_PLANNING_AND_CALIBRATION.md) says to check the live indicators instead of fixed numbers.
- On 1 January 2027, about one hour of this work used less than half of a five-hour allowance and less than a tenth of the weekly one. This is one reading, not a calibrated rate.
- The same plan records that the limits are temporarily doubled until 4 January 2027. After that, the same work may use up to twice the share. At that rate, one busy hour could use most of a five-hour allowance, so plan one milestone step per session.
- Long sessions fill the context window and are then summarised. Close each work item with its records saved in the repository.
- No paid extra usage is assumed.

### Competing work

- The [roadmap](../ROADMAP.md) names six other projects by the same owner. Their demand on time and tool limits is not recorded.
- Audit toolkit Phase 7 has no slot of its own under DEC-006.

## 4. Questions for the project owner

1. **Hours. Decided on 1 January 2027.** Four hours a week are available for review and decisions in January. Competing projects were not stated.
2. **Deferral. Decided on 1 January 2027.** The ten tasks in finding F1 are deferred.
3. **Shorter governance. Decided on 1 January 2027.** Milestones 27-02, 27-03 and 27-06 reuse the 27-01 records and state only the differences.

## 5. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0006 | A task breakdown with measurable outputs and no hidden cross-team dependency | Approved, section 2 |
| CMR-0007 | An estimate that states assumptions, tool limits, contingency and competing work | Approved, section 3. The demand from competing projects is not recorded. |
