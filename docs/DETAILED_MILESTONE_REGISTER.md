# Detailed CMR Milestone Register

The 100 parent milestones are scheduled in seven period-specific indexes. The 1,000 detailed tasks are stored in smaller parent-group files. Load only the relevant parent index and its linked task section.

## Selective task loading

1. Identify the parent milestone ID from the roadmap or current task.
2. Open the relevant period index. It is the canonical owner of the parent target window, workstream and expected outcome.
3. Follow the parent ID link to its task-group file.
4. Read from the exact `## Parent ID` heading to the next `## Parent` heading or end of file. Do not load the entire group file when one parent is sufficient.

## Shared execution rules

All detailed tasks inherit the target window, workstream and expected outcome from their parent index. They also inherit these shared dependencies and approval gates:

- Follow upstream dependencies and approval gates in [the strategic roadmap](ROADMAP.md).
- Verify source rights before using source data.
- Runnable prototypes and application implementation may proceed only under the conditional approval and gates in [Supervised Development Workflow](SUPERVISED_DEVELOPMENT_WORKFLOW.md). Each task must satisfy its applicable scope, acceptance and dependency requirements.
- Obtain separate, explicit project-owner approval before external integration, real data acquisition, provider contact, paid services, sensitive-data processing, pilot activity, deployment or release.
- Task completion, milestone completion and documentation approval do not grant those separate permissions.
- Preserve source provenance, legal effective dates, privacy boundaries, quality requirements and safety constraints.

Parent target windows are estimates, not commitments. The parent schedule may be revised through an owner-reviewed roadmap update. Preserve all original task identifiers when tasks are moved, split, repeated or withdrawn.

## 2027–2028
- [2027 first half](planning/milestones/2027-H1.md)
- [2027 second half](planning/milestones/2027-H2.md)
- [2028 first half](planning/milestones/2028-H1.md)
- [2028 second half](planning/milestones/2028-H2.md)

## Later periods
- [2028–2029](planning/milestones/2028-2029.md)
- [2029–2030](planning/milestones/2029-2030.md)
- [2030 onward](planning/milestones/2030-onwards.md)
