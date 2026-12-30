# Claude Code Task Execution and Handover Workflow

This document owns task definition, context loading, planning, execution, validation, escalation, model switching, approval boundaries and documentation relationships. Use the [workflow index](CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md) to select other development-process guidance.

<a id="6-end-to-end-workflow"></a>

## End-to-end workflow

### Step 1. Define the task

Before selecting a model:

1. State the expected outcome.
2. Define what is in scope and out of scope.
3. Identify acceptance criteria.
4. Identify affected files, components or product areas where known.
5. Identify dependencies and required evidence.
6. Mark decisions that require project-owner approval.
7. Decide whether the task can be split into independently verifiable parts.

Do not ask a model to implement an ambiguous task simply because a stronger model is available. Resolve the scope first.

### Step 2. Load only relevant context

1. Start with `CLAUDE.md`.
2. Use the task-specific reading guide to select the canonical specification.
3. Read the canonical specification that owns the requirement.
4. Follow only the dependencies needed for the task.
5. Inspect the current implementation and tests before proposing code changes.
6. Record assumptions and unknowns.

Do not load the complete documentation set by default. If a task spans multiple domains, load the relevant indexes first and then the smallest set of canonical documents.

### Step 3. Select the model

Classify the task by:

- Reasoning complexity.
- Uncertainty.
- Number of interacting components.
- Consequence of an incorrect result.
- Need for source evaluation or synthesis.
- Required output quality.
- Available context and usage budget.

Choose Haiku for narrow repeatable work, Sonnet for ordinary development and Opus for complex or high-impact reasoning.

### Step 4. Select effort

Choose the effort profile independently from the model family.

Start with the lowest suitable level. Raise effort when the task is well-scoped and the model needs deeper reasoning. Change model when the task itself exceeds the selected model's suitable role.

Record the actual effort option shown by Claude Code. If the interface uses different labels or omits effort selection for a model, follow the available controls and document that limitation.

### Step 5. Plan before substantial execution

For multi-file or high-impact tasks, request a concise plan before implementation.

The plan should identify:

- Intended changes.
- Files likely to change.
- Dependencies.
- Tests and validation.
- Risks and unresolved decisions.
- Any approval required before proceeding.

The project owner reviews the plan when the task changes architecture, scope, external integrations, data acquisition, licensing, security, public releases or other reserved decisions.

Small mechanical tasks may proceed directly when acceptance criteria are clear.

### Step 6. Execute in bounded stages

1. Work on one coherent task at a time.
2. Keep changes aligned with the approved scope.
3. Run focused tests after each meaningful stage.
4. Inspect the resulting diff.
5. Update documentation when behaviour or requirements change.
6. Preserve existing project conventions and approved decisions.
7. Stop and report when implementation reveals a decision outside the approved scope.

Avoid combining unrelated features merely to use an available model session.

### Step 7. Review and validate

Validation must match the change.

Check as applicable:

- Build and test results.
- Static analysis and formatting.
- Runtime behaviour.
- Regression risks.
- Error handling and recovery.
- Documentation links and index entries.
- Source provenance, licence and factual accuracy.
- Security and privacy implications.
- Acceptance criteria.
- Scope compliance.

A model's statement that a task is complete is not evidence that it is correct.

For substantial or consequential work, use a separate review pass. Opus is preferred for an independent review when the implementation was produced by Sonnet or Haiku. The reviewer should inspect the diff and evidence rather than rely only on the implementation model's summary.

### Step 8. Escalate when necessary

Escalate in this order where appropriate:

1. Clarify the task or supply missing evidence.
2. Reduce the task into smaller verifiable parts.
3. Increase effort on the current model if supported.
4. Move from Haiku to Sonnet for broader reasoning or implementation.
5. Move from Sonnet to Opus for difficult reasoning, architectural uncertainty or high-impact review.
6. Ask the project owner to decide when the issue concerns scope, priorities, product direction or reserved approval.

Do not repeatedly retry the same failed approach without changing the evidence, plan, task decomposition, model or effort.

### Step 9. Handover between models or sessions

When changing models or ending a session, preserve a compact handover containing:

- Task objective and current status.
- Approved scope and acceptance criteria.
- Canonical documents already read.
- Files changed.
- Decisions made and their authority.
- Commands and tests run, including results.
- Known failures and unresolved issues.
- Next concrete action.
- Any owner approval still required.

The next model must inspect the current repository state before continuing. Treat the handover as a summary, not as proof that the described work exists or passed validation.

### Step 10. Close the task

Report:

- What changed.
- Which files changed.
- Model family, exact model identifier and effort used when available.
- Tests and checks performed.
- Known limitations.
- Remaining work.
- Decisions awaiting approval.

Do not claim a merge, release, deployment or external action unless it has actually occurred and has been verified.

<a id="7-switching-models-during-a-task"></a>

## Switching models during a task

A model change is a deliberate handover, not an automatic retry.

Before switching:

1. Explain why the current model or effort is no longer suitable.
2. Preserve the current plan, findings and test evidence.
3. Identify what the next model is expected to do.
4. Confirm that the next model is available and appropriate.
5. Keep the original acceptance criteria unchanged unless the project owner approves a scope change.

Do not silently downgrade a difficult task to a smaller model because of usage limits. Pause, reduce scope or ask the project owner to choose.

<a id="10-approval-and-safety-boundaries"></a>

## Approval and safety boundaries

Model selection does not grant authority.

The following always require the project owner's explicit approval under the repository's governance rules:

- Changes to product scope or approved requirements.
- Implementation outside the scope covered by the project's conditional approval, or before the applicable gates are met.
- New data acquisition or redistribution.
- Provider contact or external integrations.
- Paid services or API usage.
- Licensing decisions.
- Security or privacy policy changes.
- Public pilots, legal claims and releases.
- Changes to authoritative geographic, infrastructure or operational data.

For factual or geographic work, follow [Supervised Development Workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md). AI-generated content must not become authoritative CMR data without source checking and human approval.

This workflow does not authorise any AI capability in CMR itself. It only governs supervised use of Claude Code as a development tool.

<a id="11-relationship-to-other-documentation"></a>

## Relationship to other documentation

- [Claude Code project instructions](../../CLAUDE.md) define repository-wide rules and selective context loading.
- [Documentation index](../README.md) is the repository-wide catalogue, not a mandatory task context file.
- [Task-specific reading guide](task-guides/README.md) identifies which project specifications to load.
- [Supervised Development Workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) governs reference-sensitive work and approval.
- Future CMR runtime model-management requirements, if approved, must remain separate from this development workflow.
