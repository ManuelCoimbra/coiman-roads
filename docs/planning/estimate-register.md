# CMR Estimate Register

**Status:** Approved by the project owner on 1 January 2027. See DEC-016 in the [decision log](decision-log.md).

**Updated:** predicted months are removed. See DEC-017.

**Task:** CMR-0027 in the [27-03 task list](milestones/2027-H1-parents-01.md#parent-27-03). This is part of work item W9 in the [work breakdown](27-01-work-breakdown-and-capacity.md).

This register keeps the first estimate for each piece of work, so that it can be compared with the actual time.

## How to use this register

- Never change a baseline. If an estimate changes, add the new one with its date and reason.
- Write "Not recorded" when nobody measured the time. Do not work it out from memory or from commit times.
- Update the register at each monthly review. The [review template](monthly-review-template.md) has a step for this.
- Estimates are in minutes, before the 50% contingency. They are not commitments.
- This repository is public. Do not add usage figures from tools or personal details.

## 1. W1 to W16: approved baseline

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
| W10 | 27-03 close | 5–10 | 10–15 | Done | Not recorded | Not recorded |
| W11 | 27-04 data gap list | 20–30 | 30–60 | Done | Not recorded | Not recorded |
| W12 | 27-04 extent and sources | 15–20 | 20–30 | Done | Not recorded | Not recorded |
| W13 | 27-05 source evaluation template | 10–15 | 15–30 | Done | Not recorded | Not recorded |
| W14 | 27-05 desk evaluation | 20–40 | 30–60 | Done | Not recorded | Not recorded |
| W15 | 27-06 start | 15–20 | 20–40 | Done | Not recorded | Not recorded |
| W16 | First monthly review | 10–15 | 20–30 | Not started | | |
| | **Total** | **185–295** | **285–515** | | | |

The Wiki reader prototype was not in this plan. Its [brief](wiki-prototype-brief.md) estimated 30–60 minutes for Claude Code and 20–30 minutes for the owner. The actual time was not recorded. That estimate does not include the later extension.

## 2. W17 and 27-06 to 27-15: new estimates

**These are estimates by Claude Code, made on 1 January 2027 and approved as a baseline in DEC-016.** W17, 27-06 to 27-11, 27-13 and 27-14 are done, and their full actual time was not recorded. Most figures add up W1 to W16 estimates for similar work, and those have not been checked against actual time either.

| Work | Claude Code (min) | Owner (min) | Basis |
|---|---|---|---|
| W17, apply DEC-013 | 30–50 | 30–60 | W6, plus time for edits |
| 27-06, finish | 5–10 | 10–15 | Same as W7 |
| 27-07 | 25–40 | 40–75 | W11 and W7 |
| 27-08 | 45–70 | 70–135 | W6, W11 and W7 |
| 27-09 | 25–40 | 40–75 | W11 and W7 |
| 27-10 | 20–30 | 30–55 | W15 and W7 |
| **Total, W17 and 27-06 to 27-10** | **150–240** | **220–415** | |
| 27-11 | 60–100 | 110–215 | W6 and W7, plus seven real articles on paper (DEC-031). It was 25–40 and 40–75. |
| 27-13 | 35–70 | 30–45 | The prototype brief and W7 |
| 27-14 | 35–70 | 30–45 | The prototype brief and W7 |
| 27-15 | Unknown | Unknown | No source is chosen (BL1) |
| 27-12 | 30–45 | 50–90 | W6 and W16 |
| **Total, 27-11 to 27-14** | **160–285** | **220–395** | |

**Measured in 27-11:** the owner needed 12 minutes to check 18 statements in two drafts. This is only a part of the owner's time for 27-11.

**Measured in 27-13 and 27-14:** Claude Code needed about 15–20 minutes to build and test the article pages, and about 10 minutes for the search. This leaves out the briefs, the documents and the later repairs. The owner's three screen reader recordings last about six minutes together. The full times were not recorded.

**New, not in the totals:** the 13 new pilot articles and the check of the 20 pilot articles need 30–60 minutes for Claude Code and 77–135 minutes for the owner. The basis is the [pilot scope](27-11-pilot-scope.md), section 4 (DEC-035).

These figures assume the approved task lists and deferrals in the [first-quarter tasks](27-03-first-quarter-tasks.md). They leave out monthly reviews after the first one, which should each take about as long as W16. They also leave out PB10 and the document for the missing 27-16 gates.

| Owner time | Estimate | With 50% contingency |
|---|---|---|
| W17 and 27-06 to 27-10 | 3.7–6.9 hours | 5.5–10.4 hours |
| 27-11 to 27-14 | 3.7–6.6 hours | 5.5–9.9 hours |

These are amounts of work, not dates. The owner stated four hours a week only for January.

## 3. Later work to estimate in 27-12

No effort estimate exists yet for this work. The [roadmap](../ROADMAP.md) owns its order and conditions. Milestone 27-12 adds the first estimates from actual progress.

| Work | Place in the order | Effort estimate |
|---|---|---|
| Wiki internal alpha | 27-19 and 27-20, after 27-16 to 27-18 | None yet |
| Maps research: first source shortlist | 27-26 | None yet |
| Shared-foundation work after 27-15 | 28-03 is the next data foundation milestone | None yet |

## 4. Changed estimates

None.

| Date | Work | Old estimate | New estimate | Reason |
|---|---|---|---|---|
