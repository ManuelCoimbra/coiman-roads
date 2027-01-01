# CMR Risk Register

**Status:** Fourteen open risks, approved by the project owner on 1 January 2027. The first monthly review is on 29 January 2027.

This register records project risks that the CMR project owner has reviewed. Its location, fields and review rhythm were approved as DEC-004 in the [decision log](decision-log.md).

## How to use this register

- Claude Code and contributors may propose a risk. It is added only after the project owner has reviewed it.
- Review the register every month, as part of the monthly review in the [roadmap](../ROADMAP.md).
- Keep closed risks in the table, so that their history stays visible.
- This repository is public. Do not record exploitable security details, credentials, or personal or sensitive information here.
- Recording a risk does not approve its mitigation. Work that needs approval still follows the [27-01 scope note](27-01-scope-note.md).

## Fields

| Field | Meaning |
|---|---|
| ID | RISK-001 and so on. Never reused. |
| Risk | What could go wrong, and what it would affect |
| Likelihood | Low, medium or high |
| Impact | Low, medium or high |
| Detection | How the project would notice it |
| Mitigation | What reduces the likelihood or the impact |
| Owner | The role responsible for acting on it |
| Trigger | The event or threshold that requires action |
| Review date | The next date on which it must be reviewed |
| Status | Open, mitigated, accepted or closed |

## Risks

| ID | Risk | Likelihood | Impact | Detection | Mitigation | Owner | Trigger | Review date | Status |
|---|---|---|---|---|---|---|---|---|---|
| RISK-001 | No source has confirmed rights in time, or a licence is misread. The import prototype stalls, or material is used without permission. | High | High | The registers still show unknown licences when 27-05 ends. | Start rights checks with the strongest candidates in January. Use synthetic data until one source is authorised. | CMR project owner | No candidate has confirmed rights before 27-15 starts or by 26 February 2027, whichever comes first, or a publisher changes its terms. | 2027-01-29 | Open |
| RISK-002 | Owner review becomes the bottleneck, because one person approves everything. | High | Medium | Drafts wait for review at the monthly review. | Keep drafts short, group small approvals and lower the scope before quality. | CMR project owner | A draft needed by the next milestone waits for more than seven days. | 2027-01-29 | Open |
| RISK-003 | Governance work uses up the quarter and the Wiki pilot is not ready. | Medium | High | The monthly review shows only planning documents. | Combine evidence for related tasks. Limit each task to the evidence it requires. | CMR project owner | 27-04 has not started by 29 January 2027. | 2027-01-29 | Open |
| RISK-004 | A wrong or unread change reaches `main`. The branch is unprotected, and Claude Code may merge without a separate request each time. | Medium | Medium | A later check fails, or the owner finds unexpected content. | Apply every DEC-002 condition. Consider a required check on `main`. Revert the faulty merge. | CMR project owner | Any merge with a failed or missing check, or content the owner did not approve. | 2027-01-29 | Open |
| RISK-005 | AI-drafted text is accepted as fact, or a document is read as an approval. | Medium | High | Owner review finds a claim without evidence. The documentation audit cannot detect this. | Link claims to evidence, label uncertainty and keep approvals in the decision log. | CMR project owner | Any unsupported claim found on `main`. | 2027-01-29 | Open |
| RISK-006 | Someone reuses or contributes content on a wrong understanding. The repository description says open source, but no licence is published. | Medium | Medium | An outside issue, pull request, fork or reuse question appears. | The owner decides on a licence, or corrects the description. | CMR project owner | The first outside contribution or reuse request. | 2027-01-29 | Open |
| RISK-007 | Personal or sensitive information is published in this public repository. | Medium | High | A scan before each push, or a report after publication. | Scan files and commit details before each push. Review the account privacy settings. | CMR project owner | Any such information found in a commit, file or pull request. | 2027-01-29 | Open |
| RISK-008 | A prototype starts before its conditions are met. | Low | High | The pull request has no link to completed prototype conditions. | Record the completed conditions before any code is written. | CMR project owner | A request for prototype code before 27-11 is approved. | 2027-01-29 | Open |
| RISK-009 | Claude Code becomes unavailable, or its limits are reached. | Medium | Low | A session stops or refuses work. | Keep tasks small and records in the repository, so that work can continue without it. | CMR project owner | Work stops for more than three days. | 2027-01-29 | Open |
| RISK-010 | The laptop fails and unpublished work is lost. | Low | Medium | The laptop or its disk reports errors. | Publish approved work promptly. GitHub holds the only known second copy. | CMR project owner | Approved work stays unpublished for more than seven days. | 2027-01-29 | Open |
| RISK-011 | The prototype is treated as the start of the Wiki, or its made-up content as fact. Untested choices then become permanent. | Medium | Medium | A plan or change builds on the prototype folder without a decision. | Keep the experimental label. Take its findings through 27-04, 27-07 and 27-08. Scan its packages for known vulnerabilities before any further use. | CMR project owner | A request to extend the prototype or reuse its code | 2027-01-29 | Open |
| RISK-012 | A boundary decision stays open, and later work assumes a different owner for the same content. The work is then done twice. | Medium | Medium | Two documents describe the same content differently. | Decide each boundary before the milestone that needs it. | CMR project owner | A milestone starts while a decision it needs is still open | 2027-01-29 | Open |
| RISK-013 | Wiki implementation in 27-16 starts before its gates are met, or waits because nobody planned the missing ones. | Medium | High | The gate list has an empty row. | Check all ten gates in 27-12. | CMR project owner | A gate has no evidence or next action when 27-12 ends. | 2027-01-29 | Open |
| RISK-014 | The first Wiki uses more parts than one person can run, update and repair. Work slows down, or known weaknesses stay open. | Medium | Medium | A new part is added without a decision record, or updates are skipped. | Start with the fewest parts. Each new part needs a reason and a decision record. | CMR project owner | A plan for 27-16 includes a part that is not in an approved record. | 2027-01-29 | Open |
| RISK-015 | Real article drafts exist only on the laptop, because they stay out of the public repository. If the laptop fails, they are lost. | Low | Medium | No backup was made after the last change to a draft. | Copy the drafts to a second device after each working day. Test in 27-15 that a backup can be restored. | CMR project owner | The first real draft is written and no second device is named. | 2027-01-29 | Open |

Likelihood and impact are judgements, not measurements. RISK-001 to RISK-010 come from proposals P1 to P10 in the [27-01 assumptions, dependencies and risks](27-01-assumptions-dependencies-risks.md). RISK-011 and RISK-012 come from proposals P11 and P12 in the [27-02 differences from 27-01](27-02-differences-from-27-01.md). RISK-013 comes from proposal P13 in the [27-03 first-quarter tasks](27-03-first-quarter-tasks.md). The table shows only risks that the owner has reviewed, so others may exist.
