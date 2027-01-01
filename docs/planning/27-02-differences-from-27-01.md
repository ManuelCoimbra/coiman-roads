# Milestone 27-02: What Differs from 27-01

**Status:** Approved by the project owner on 1 January 2027. See DEC-014 in the [decision log](decision-log.md).

**Tasks:** CMR-0011 to CMR-0014 in the [27-02 task list](milestones/2027-H1-parents-01.md#parent-27-02). This is work item W5 in the [work breakdown](27-01-work-breakdown-and-capacity.md).

**Prepared:** 1 January 2027 by Claude Code, from repository documents and read-only GitHub checks.

This record lists only what changed. Everything else in the [27-01 scope note](27-01-scope-note.md) and the [27-01 assumptions, dependencies and risks](27-01-assumptions-dependencies-risks.md) still applies. The project owner approved this short form in DEC-009, in the [decision log](decision-log.md).

The CMR project owner owns every item below. Every item is reviewed on 29 January 2027, at the first monthly review.

## 1. Main change: the Wiki reader prototype

The project owner approved a small local prototype before 27-02 started (DEC-011 and DEC-012). It was merged in [pull request 115](https://github.com/ManuelCoimbra/coiman-roads/pull/115) on 1 January 2027.

- It changed the order of work, but no target window.
- All its content is made up. It is not a CMR product or a base for one.
- It produced 11 findings for the specifications, listed in the [prototype README](../../prototypes/wiki-reader/README.md#findings-for-the-specifications). They are proposals. They mainly feed 27-04, 27-07 and 27-08.

## 2. Scope (CMR-0011)

Who may approve has not changed: only the CMR project owner.

| In scope for 27-02 | Out of scope for 27-02 |
|---|---|
| State what belongs to each product area and to the shared foundations | Change product scope or add a concept |
| Name the document that owns each one | Edit a specification |
| List conflicts and gaps as open decisions, with options and a recommendation | Settle a decision without the owner |
| Record the owner's answer, including "no decision yet" | Fill data gaps (27-04), choose the data slice (27-07) or define article families (27-08) |

DEC-010 limits 27-02 to documentation. The separate approvals in section 5 of the [27-01 scope note](27-01-scope-note.md) still apply.

## 3. Assumptions (CMR-0012)

| ID | Change since 27-01 | State now |
|---|---|---|
| A1 | The owner has four hours a week for review and decisions (DEC-009). | Supported. Actual review time is still not measured. |
| A4 | One usage reading is recorded in the [work breakdown](27-01-work-breakdown-and-capacity.md). | Unverified. One reading is not a rate. |
| A6 | TypeScript, React and Vite worked for a small local reader. The database, backend and mobile parts were not tested. | Partly tested. Still unverified until 27-06. |
| A9 | The prototype used only made-up content, and the tasks that need real data are deferred (DEC-009). | Supported |
| A10 | The project now has licences (DEC-008). | Closed |
| A11, new | What the prototype showed with five short made-up articles also holds for real articles. | Supported, with limits (DEC-035). Eight real articles fit the templates. Six of them are still to be reviewed in the pilot. |

A2, A3, A5, A7 and A8 have not changed.

## 4. Dependencies (CMR-0013)

| ID | Change since 27-01 | Status now |
|---|---|---|
| D1 | The decision log now holds DEC-001 to DEC-014. | Available |
| D5 | The product specifications have been compared. | Available in [product boundaries](27-02-product-boundaries.md). Six decisions are made (DEC-013) and four are open. |
| D10, new | The 11 prototype findings are an input for 27-04, 27-07 and 27-08. | Available as proposals |
| B1 | 27-01 is closed (DEC-010). | Closed |
| B2 | The prototype does not replace 27-13 or 27-14. Both stay in March and still need the pilot scope from 27-11. | Not started |

The other inputs, B3 and B4 have not changed. The result of 27-02 is used by 27-03, 27-04, 27-06 and 27-08. No dependency blocks 27-02 itself.

## 5. Risks (CMR-0014)

The [risk register](risk-register.md) holds the current state. The suggestions for existing risks below wait for the monthly review.

### Existing risks with news

| Risk | What changed | Suggested action at the monthly review |
|---|---|---|
| RISK-003, governance uses up the quarter | A working example now exists beside the planning documents. The trigger still applies: 27-04 must start by 29 January 2027. | Keep open |
| RISK-004, a wrong change reaches `main` | The [GitHub check](../../.github/workflows/docs-quality.yml) passed on pull request 115, but it does not run the prototype's own tests. | Keep open. Run those tests by hand before any change to the prototype. |
| RISK-006, wrong understanding of reuse | Licences are published, so the text "no licence is published" is out of date. | Consider the status "mitigated" and correct the text |
| RISK-008, a prototype starts too early | Its trigger happened. The owner approved the prototype, and the [brief](wiki-prototype-brief.md) recorded the conditions before any code was written. | Keep open for 27-13 to 27-15 |

The other six risks have no news.

### New risks

The owner approved both. P11 and P12 are now RISK-011 and RISK-012 in the register, which holds their current state. Likelihood and impact are judgements, not measurements.

| ID | Risk | Likelihood | Impact | Detection | Mitigation | Trigger |
|---|---|---|---|---|---|---|
| P11 | The prototype is treated as the start of the Wiki, or its made-up content as fact. Untested choices then become permanent. | Medium | Medium | A plan or change builds on the prototype folder without a decision. | Keep the experimental label. Take its findings through 27-04, 27-07 and 27-08. Scan its packages for known vulnerabilities before any further use. | A request to extend the prototype or reuse its code |
| P12 | A boundary decision stays open, and later work assumes a different owner for the same content. The work is then done twice. | Medium | Medium | Two documents describe the same content differently. | Decide each boundary before the milestone that needs it. | A milestone starts while a decision it needs is still open |

## 6. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0011 | A reviewed scope note with inclusions, exclusions and approval authority | Approved, section 2 |
| CMR-0012 | An owner and review date for every material assumption | Approved, section 3 |
| CMR-0013 | Each dependency with its current status | Approved, section 4 |
| CMR-0014 | A risk entry for each material failure mode, with an owner and trigger | Approved, section 5 and the [risk register](risk-register.md) |
