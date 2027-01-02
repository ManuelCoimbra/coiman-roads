# Milestone 27-06: Technology Review

**Status:** Approved by the project owner on 1 January 2027, with all five recommendations. See DEC-026 in the [decision log](decision-log.md).

**Tasks:** CMR-0051 to CMR-0055 in the [27-06 task list](milestones/2027-H1-parents-02.md#parent-27-06). This is work item W15 in the [work breakdown](27-01-work-breakdown-and-capacity.md). The short form from DEC-009 applies, so this record states only what differs from the 27-01 records.

**Prepared:** 1 January 2027 by Claude Code, from repository documents only. No web page was read. Current versions, licences and support dates of the technologies were not checked.

## 1. Result

- **No conflict was found on paper.** The approved [technology baseline](../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) can support a small Wiki pilot. Only one part of it has been tried: TypeScript, React and Vite, in the [prototype](../../prototypes/wiki-reader/README.md#results-on-1-january-2027).
- **Nine decisions are needed for the Wiki.** Six need a decision record in 27-10. Three can wait until later.
- **The baseline is silent on six points** that the Wiki needs: how pages are built, search, test tools, sign-in, hosting and file storage.
- **One test has no place in the plan.** No milestone before 27-16 was going to try the database or the backend. The database test is now part of 27-15 (Q2).
- **Maps, Navigation, mobile and desktop choices can wait.** None of them affects the first Wiki work.

## 2. Scope (CMR-0051)

| In scope | Out of scope |
|---|---|
| Sort the baseline choices: decide soon, test first, or wait | Change the baseline or choose a technology |
| Name the evidence and the milestone for each decision | Write the decision records (27-10) |
| Say what differs in assumptions, dependencies and risks | Build or install anything, or run a prototype |

Only the CMR project owner may approve. The separate approvals in the [27-01 scope note](27-01-scope-note.md) still apply.

## 3. Decisions for the first Wiki work (CMR-0055)

"Test" means a small local experiment. Each test needs its own approval and the eight [prototype conditions](../SUPERVISED_DEVELOPMENT_WORKFLOW.md). The direction is a starting point for 27-10, not a decision.

### Decision record in 27-10

| ID | Question | Options | Suggested direction | Test | How to judge |
|---|---|---|---|---|---|
| TD1 | What form does the CMR identifier have, and who issues it? (DG3) | Random code, running number with a prefix, or a short code | 27-07 proposes a form with examples. | None | It carries no facts, is never reused, and a person can copy it without mistakes. |
| TD2 | Does the version history store changes or full versions? (DG19, F5) | Changes, or full versions | 27-07 compares both. | In Q2 | Old versions can be rebuilt exactly. Errors are easy to find. |
| TD3 | What parts does the first Wiki have? | (a) Ready-made pages with no server. (b) One web application, one backend and one database. (c) Start with (a) and add (b) for editing. | (b), as in the baseline, if the first workflow includes editing and review. (a) is enough for reading only. | In 27-16, as its first step | It covers the workflow approved for 27-16 with the fewest parts. One person can run and repair it. |
| TD4 | Is PostGIS needed from the start? | PostgreSQL with PostGIS now, or PostgreSQL first and PostGIS when CMR first stores shapes | PostgreSQL first. The Wiki must work without a map, and the slice proposed for 27-15 has no shapes. | In Q2 | Adding PostGIS later needs no change to existing records. |
| TD5 (answered: ahead of time, [ADR-0005](../architecture/adr-0005-article-pages.md)) | How are Wiki pages built? | In the reader's browser, on a server, or ahead of time | Pages that can be read before any script runs. The baseline names React and Vite, but not this. | In 27-13 | The text, sources and links are readable without scripts. Long articles open quickly. |
| TD6 | Which tools and versions does CMR support? | Fix a set with update rules, or decide each time | Fix a small set: runtime, package manager, test tools and a check for known weaknesses. Start from the prototype's list. | None | Each tool has a supported version, an acceptable licence and a reason. |

TD3, TD4 and TD5 depend on tests that come after 27-10. Their records should say "accepted, to be confirmed by test" and name what would change the choice. The expected outcome of 27-10 already includes unresolved risks and validation tasks.

### Decide later

| ID | Question | Decide | Why it can wait |
|---|---|---|---|
| TD7 | Is the search built into PostgreSQL enough, or is a separate search engine needed? | Answered after 27-14: the pilot needs no separate search engine (DEC-038) | The pilot is small. A separate engine is one more part to run. |
| TD8 | How do editors and reviewers sign in? | Before anyone except the owner uses the Wiki, at the latest in the pilot plan (27-21) | The [accounts specification](../ACCOUNTS_SYNC_AND_PERSONALISATION_SPECIFICATION.md) asks for a separate approval. Until then the work is local. |
| TD9 | Where does the Wiki run, and where are pictures and backups kept? | Before the pilot plan in 27-21 | No hosting or spending is approved. The home server is only a [conditional proposal](../development/HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md). |

Backup and rollback for local work cannot wait that long. They are gate 8 for 27-16, and the [first-quarter tasks](27-03-first-quarter-tasks.md#6-missing-gates-for-27-16-bl3) already plan to check them in 27-12.

The query library and the tool for database changes are not listed. The baseline says to choose them after a test with a real structure, so they follow TD2 and TD4.

## 4. Choices that wait

| Choice | State in the baseline | Look again |
|---|---|---|
| Python for data work | Chosen | In 27-15. The proposed slice is a table without shapes, so the map libraries are probably not needed yet. |
| MapLibre for maps | Chosen, not tested | In the map test plan, 27-28, and the Maps gate, 27-32 |
| Map tiles | **Not chosen** | In 27-28 |
| Routing engine | **Not chosen** | Criteria in 28-22, comparison in 29-04 |
| Kotlin for Android and Swift for iOS | Chosen, not tested | When those applications are approved |
| Tauri for desktop | Chosen, not tested | When a desktop version is approved |
| Rust | Only where a measurement shows a need | When a measured problem exists |

Nothing here needs to change now. Waiting costs little, because these parts use the shared data and do not own it.

## 5. What differs from the 27-01 records

The CMR project owner owns every item. The review date is 29 January 2027.

### Assumptions (CMR-0052)

| ID | Change | State now |
|---|---|---|
| A6, the baseline suits a small Wiki pilot | This review found no conflict. The database and the backend have not been tried. | Partly tested. Confirm with Q2 and the first step of 27-16. |
| A13, new | The first Wiki work has one local user, the owner. | Unverified. If editors join earlier, TD8 and TD9 come first. |

### Dependencies (CMR-0053)

| Input or result | Status |
|---|---|
| Groups from PB6, in the specifications | Available (DEC-024) |
| 27-07, for TD1 and TD2 | Not started. It must end before those two records can be written. |
| 27-10, which uses this list | Waits for the owner's review of this document |
| 27-13, 27-14 and 27-15, which supply the tests | Not started. They keep their own conditions. |

Nothing blocks 27-06 itself.

### Risks (CMR-0054)

- **RISK-008 and RISK-011** still apply. A test must not become the product by accident.
- **P14, new.** It is now RISK-014 in the [risk register](risk-register.md). The likelihood and impact are judgements.

| Field | P14 |
|---|---|
| Risk | The first Wiki uses more parts than one person can run, update and repair. Work slows down, or known weaknesses stay open. |
| Likelihood | Medium |
| Impact | Medium |
| Detection | A new part is added without a decision record, or updates are skipped. |
| Mitigation | Start with the fewest parts. Each new part needs a reason and a decision record. |
| Trigger | A plan for 27-16 includes a part that is not in an approved record. |

## 6. One wording problem

The [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md) said in two places that the platform architecture document defines the technology baseline. The platform document says that the [technology stack](../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) owns it. The technologies are the same, so only the reference was wrong. The owner approved the correction (Q5), and it is done.

## 7. Decisions by the project owner

The owner accepted every recommendation (DEC-026).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Do you accept this list and its order? | Yes, or with changes | Yes |
| Q2 | Where is the database tried first? | (a) In 27-15: import the one source into a local PostgreSQL. (b) As the first step of 27-16. (c) In a new prototype. | (a). It is already a data test, so no milestone is added. It would also try TD2 and TD4. The backend waits for 27-16. |
| Q3 | Where do the decision records go? | One file each in `docs/architecture/`, or all in the decision log | One file each, with a short entry in the log. The log is already above its recommended size. |
| Q4 | Add P14 to the register as RISK-014? | Yes or no | Yes |
| Q5 | Correct the link in the Data Foundation? | Now, or in 27-07 | Now. It changes two sentences and no requirement. |

An answer approves no technology, test, installation, prototype, real data or implementation. The rest of 27-06 is in the [checkpoint](27-06-checkpoint-and-next-stage.md).

## 8. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0051 | A scope note with inclusions, exclusions and approval authority | Approved, section 2 |
| CMR-0052 | An owner and review date for each assumption | Approved, section 5 |
| CMR-0053 | Each dependency with its status | Approved, section 5 |
| CMR-0054 | A risk entry with an owner and trigger | Approved, section 5 |
| CMR-0055 | The options, evidence and criteria for each decision, or a record that no decision was made | Approved, sections 3, 4 and 7. No technology decision has been made. |
