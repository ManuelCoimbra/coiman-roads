# Scope Note: Milestone 27-01, Project Governance

**Status:** Approved by the project owner on 1 January 2027, as drafted. The approval covers the decision boundary only. S1 to S5 were decided separately on the same day and are recorded in the [decision log](decision-log.md).
**Milestone:** [27-01](milestones/2027-Jan-Apr.md), scheduled to start on 1 January 2027 at 13:00 WET.
**Task:** CMR-0001, set the decision boundary. See the [27-01 task list](milestones/2027-H1-parents-01.md#parent-27-01).
**Prepared:** 1 January 2027 by Claude Code, from repository documents and read-only GitHub checks.

## 1. Purpose

Milestone 27-01 starts active project work. Its expected outcome is to confirm the working repository, project board, decision log, risk register and first-quarter priorities.

This note states which decisions belong to 27-01, which do not, and who may approve each one. It does not make those decisions. Where another document already owns a rule, this note links to it.

## 2. Who may approve

| Role | Authority | Current holder |
|---|---|---|
| CMR project owner | Approves every decision listed in this note. | GitHub account `ManuelCoimbra`, the only account with administrator access to the repository |
| Specialist reviewer | Reviews legal, clinical, safety, aviation or similar claims before the owner decides. Does not replace owner approval. | None appointed |
| Claude Code | Inspects, drafts, tests and reports. Cannot approve a decision. See question Q3 for merges. | Supervised development tool |
| Contributor | Proposes changes and alternatives. Cannot approve a decision. | Open |

No deputy is recorded, so a decision waits if the project owner is unavailable.

## 3. In scope: decisions for 27-01

The project owner approves all five.

| ID | Decision | What must be settled | State on 1 January 2027 |
|---|---|---|---|
| S1 | Working repository | Confirm `ManuelCoimbra/coiman-roads`, branch `main`, as the single canonical repository, and the laptop clone as the working copy. | Decided on 1 January 2027. See DEC-003 in the [decision log](decision-log.md). |
| S2 | Project board | Decide whether to use a board, in which tool, and what it tracks. | Decided on 1 January 2027: no board for now, to be reconsidered in 27-03. See DEC-005 in the [decision log](decision-log.md). |
| S3 | Decision log | Decide the location, the minimum fields and who may add entries. | Decided on 1 January 2027. See DEC-001 in the [decision log](decision-log.md). No general log existed before. [Architecture](../PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md), [cost](../OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md) and [release](../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) decisions keep their own required fields. |
| S4 | Risk register | Decide the location, the minimum fields and the review rhythm. | Decided on 1 January 2027. See DEC-004 in the [decision log](decision-log.md). The [risk register](risk-register.md) starts empty. |
| S5 | First-quarter priorities | Decide the order of work for January to March 2027. | Decided on 1 January 2027, provisional until the first monthly review. See DEC-006 in the [decision log](decision-log.md). |

S5 sets the order of work only. Changing a target window needs an owner-reviewed roadmap update.

## 4. Out of scope: decisions that belong to other milestones

The project owner approves these within their own milestone.

| Milestone | Decision left to it |
|---|---|
| 27-02 | Product boundaries between the four product areas and the shared foundations |
| 27-03 | Splitting the quarter into small tasks, the monthly review record and the estimate register |
| 27-04 | Data foundation gaps |
| 27-05 | The source evaluation template |
| 27-06 and 27-10 | Architecture decisions and the technology baseline review |
| 27-07, 27-08 and 27-11 | The first Wiki data slice, article families and pilot content scope |
| 27-09 | Minimum automated data checks |
| 27-12 | The first-quarter review and new estimates |
| 27-13 to 27-16 | Wiki, search and import prototypes, and the Wiki article workflow |

## 5. Out of scope: decisions that need separate approval

Completing or approving 27-01 does not authorise any of these. The project owner is the approver in every case.

| Decision | Needed before approval | Canonical rule |
|---|---|---|
| Build a runnable prototype | All prototype conditions met. The owner has already given conditional approval on that basis. | [Supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) |
| Implement an application or service | All implementation gates met for the exact scope | [Supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) |
| Acquire, import, redistribute or publish real data | Source rights, technical access and operational ownership reviewed | [Data ingestion](../DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md) |
| Contact a data provider or authority | An approved message. The owner sends it unless another sender is authorised. | [Source research guide](../PORTUGAL_SOURCE_RESEARCH_AND_INVENTORY_GUIDE.md) |
| Use external APIs, accounts, credentials or paid services | Cost decision record | [Cost and sustainability](../OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md) |
| Process personal, health or sensitive data | Privacy and security review, and qualified review for clinical claims | [Security and privacy](../SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md), [health governance](../HEALTH_INTEGRATION_ARCHITECTURE_AND_GOVERNANCE_SPECIFICATION.md) |
| Deploy, run a pilot or beta, or release | Release evidence and a release decision record | [Release criteria](../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) |
| Make legal, safety or operational claims | Review by a relevant specialist. None is appointed, so these claims are blocked. | [Supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) |
| Change product scope, branding, architecture or data licensing | Options and evidence presented to the owner | [Contributing](../../CONTRIBUTING.md) |
| Change roadmap dates or milestone windows | Owner-reviewed roadmap update | [Roadmap](../ROADMAP.md) |
| Change audit toolkit rules or close its Phase 7 | Bounded task, evidence and tests | [Phase 7 review](../development/AUDIT_TOOLKIT_PHASE_7_CONSOLIDATION_REVIEW.md) |

## 6. Questions for the project owner

1. **Q1. Sole approver. Decided on 1 January 2027.** The project owner is the only approver, with no deputy.
2. **Q2. Specialist reviewers. Decided on 1 January 2027.** None are named for the first quarter, because its work makes no legal, clinical or safety claims. Such claims stay blocked until a reviewer is named.
3. **Q3. Merge rule. Decided on 1 January 2027.** Claude Code may merge a pull request only under the conditions recorded as DEC-002 in the [decision log](decision-log.md). The owner remains responsible for merges.

## 7. Completion evidence

CMR-0001 requires a reviewed scope note that lists inclusions, exclusions and approval authority.

| Requirement | Where | State |
|---|---|---|
| Inclusions | Section 3 | Approved |
| Exclusions | Sections 4 and 5 | Approved |
| Approval authority | Section 2, and the approver stated in sections 3 to 5 | Approved |
| Owner review | This row | Completed on 1 January 2027 |

Tasks CMR-0002 to CMR-0010 are not covered by this note and had not started when it was approved. Approval of this note does not approve decisions S1 to S5.
