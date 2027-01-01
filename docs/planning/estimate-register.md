# CMR Estimate Register

**Status:** Approved by the project owner on 1 January 2027. See DEC-016 in the [decision log](decision-log.md).

**Task:** CMR-0027 in the [27-03 task list](milestones/2027-H1-parents-01.md#parent-27-03). This is part of work item W9 in the [work breakdown](27-01-work-breakdown-and-capacity.md).

This register keeps the first estimate for each piece of work, so that it can be compared with the actual time.

## How to use this register

- Never change a baseline. If an estimate changes, add the new one with its date and reason.
- Write "Not recorded" when nobody measured the time. Do not work it out from memory or from commit times.
- Update the register at each monthly review. The [review template](monthly-review-template.md) has a step for this.
- Estimates are in minutes, before the 50% contingency. They are not commitments.
- This repository is public. Do not add usage figures from tools or personal details.

## 1. January 2027: approved baseline

The estimates come from the [27-01 work breakdown](27-01-work-breakdown-and-capacity.md), section 2, approved as DEC-009. States are as of 1 January 2027.

| ID | Work | Claude Code (min) | Owner (min) | State | Actual Claude Code | Actual owner |
|---|---|---|---|---|---|---|
| W1 | Work breakdown and capacity | 10–15 | 15–25 | Done | Not recorded | Not recorded |
| W2 | 27-01 checkpoint | 5–10 | 10–15 | Done | Not recorded | Not recorded |
| W3 | 27-01 blockers | 5–10 | 10–20 | Done | Not recorded | Not recorded |
| W4 | 27-01 next stage | 5–10 | 5–10 | Done | Not recorded | Not recorded |
| W5 | 27-02 differences | 10–15 | 15–25 | Done | Not recorded | Not recorded |
| W6 | 27-02 product boundaries | 20–30 | 30–60 | Done | Not recorded | Not recorded |
| W7 | 27-02 close | 5–10 | 10–15 | Done | Not recorded | Not recorded |
| W8 | 27-03 first-quarter tasks | 20–30 | 30–60 | Done | Not recorded | Not recorded |
| W9 | 27-03 review record and estimates | 10–15 | 15–20 | Done | Not recorded | Not recorded |
| W10 | 27-03 close | 5–10 | 10–15 | Not started | | |
| W11 | 27-04 data gap list | 20–30 | 30–60 | Not started | | |
| W12 | 27-04 extent and sources | 15–20 | 20–30 | Not started | | |
| W13 | 27-05 source evaluation template | 10–15 | 15–30 | Not started | | |
| W14 | 27-05 desk evaluation | 20–40 | 30–60 | Not started | | |
| W15 | 27-06 start | 15–20 | 20–40 | Not started | | |
| W16 | First monthly review | 10–15 | 20–30 | Not started | | |
| | **Total** | **185–295** | **285–515** | | | |

The Wiki reader prototype was not in this plan. Its [brief](wiki-prototype-brief.md) estimated 30–60 minutes for Claude Code and 20–30 minutes for the owner. The actual time was not recorded. That estimate does not include the later extension.

## 2. February and March 2027: new estimates

**These are estimates by Claude Code, made on 1 January 2027 and approved as a baseline in DEC-016.** No similar February or March work has been done. Most add up January estimates for similar work, and those have not been checked against actual time either.

| Work | Claude Code (min) | Owner (min) | Basis |
|---|---|---|---|
| W17, apply DEC-013 | 30–50 | 30–60 | W6, plus time for edits |
| 27-06, finish | 5–10 | 10–15 | Same as W7 |
| 27-07 | 25–40 | 40–75 | W11 and W7 |
| 27-08 | 45–70 | 70–135 | W6, W11 and W7 |
| 27-09 | 25–40 | 40–75 | W11 and W7 |
| 27-10 | 20–30 | 30–55 | W15 and W7 |
| **February total** | **150–240** | **220–415** | |
| 27-11 | 25–40 | 40–75 | W6 and W7 |
| 27-13 | 35–70 | 30–45 | The prototype brief and W7 |
| 27-14 | 35–70 | 30–45 | The prototype brief and W7 |
| 27-15 | Unknown | Unknown | No source is chosen (BL1) |
| 27-12 | 30–45 | 50–90 | W6 and W16 |
| **March total, without 27-15** | **125–225** | **150–255** | |

These figures assume the approved task lists and deferrals in the [first-quarter tasks](27-03-first-quarter-tasks.md). They leave out the February and March monthly reviews, which should each take about as long as W16. They also leave out PB10 and the document for the missing 27-16 gates.

| Owner time | Estimate | With 50% contingency | Average per week, over four weeks |
|---|---|---|---|
| February | 3.7–6.9 hours | 5.5–10.4 hours | 1.4–2.6 hours |
| March, without 27-15 | 2.5–4.3 hours | 3.8–6.4 hours | 0.9–1.6 hours |

**Result:** both months fit in four hours a week, if that time is still available. The owner stated it only for January.

## 3. Target windows to compare later

These come from the [roadmap](../ROADMAP.md) and the [period index](milestones/2027-Apr-Sep.md). Milestone 27-12 re-estimates them from actual progress.

| Work | Window on 1 January 2027 | New estimate |
|---|---|---|
| Wiki internal alpha | February to March 2027 in the roadmap. April to May in the period index (27-19, 27-20). | |
| Wiki limited pilot | April to May 2027 in the roadmap. Planned in May and run in June in the period index (27-21, 27-23). | |
| First public CMR beta | July to September 2027 in the roadmap. August in the period index (27-29). | |
| Maps research: first source shortlist | June 2027 (27-26) | |
| Shared-foundation work | January to February 2027 in the roadmap, as part of the first development cycle | |

The first two rows do not agree. This register does not choose between them. Changing a window needs an owner-reviewed roadmap update.

## 4. Changed estimates

None.

| Date | Work | Old estimate | New estimate | Reason |
|---|---|---|---|---|
