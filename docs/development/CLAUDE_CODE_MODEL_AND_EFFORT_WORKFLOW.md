# Claude Code Model and Effort Workflow

**Status:** Proposed development workflow  
**Scope:** Human-directed use of Claude models and effort settings while developing CMR  
**Exclusion:** Fable is outside this workflow  
**Decision boundary:** This document guides model selection. It does not authorise CMR AI features, provider API integration, paid API usage, autonomous changes or implementation outside the task approved by the project owner.

## 1. Purpose and boundaries

This document describes how the project owner and Claude Code should select models, set reasoning effort, execute work, review results and move between models during CMR development.

It concerns the development process using Claude Code. It is separate from any future CMR product feature that might use AI models at runtime.

The workflow covers the Claude model families available in the active Claude Code environment, excluding Fable:

- **Opus:** highest-complexity reasoning, architecture, difficult debugging and high-impact review.
- **Sonnet:** general development, implementation, testing, documentation and most multi-step tasks.
- **Haiku:** narrow, well-defined, repetitive or low-complexity tasks.

Model names, versions, availability, context limits and effort controls change over time. Do not treat a model version listed in an old conversation, screenshot or previous configuration as permanently available. Select from the models actually exposed by the current Claude Code environment and record the exact model identifier when it matters.

This is a supervised workflow. The project owner remains responsible for task scope, approval, validation, merges, releases and external commitments.

## 2. Operating principles

1. Match the model to task complexity, uncertainty, impact and required quality.
2. Use the lowest effort setting that can reliably complete the task.
3. Increase effort before changing models when the current model remains suitable but needs deeper reasoning.
4. Move to a stronger model when the task exceeds the current model's reasoning, context-management or implementation capability.
5. Do not silently change the selected model or effort.
6. Keep task scope, acceptance criteria and relevant project context available when changing models.
7. Do not equate longer reasoning, larger output or more commits with better work.
8. Validate important results through tests, source checks, repository inspection and owner review.
9. Preserve the project's selective-loading approach. More context is not automatically better.
10. Stop when a required decision belongs to the project owner.

## Current model snapshot (verified 29 December 2026)

The latest generally announced Claude Code model lineup relevant to this workflow is:

| Model | Current model identifier | Primary role |
|---|---|---|
| Opus 5.6 | `claude-opus-5-6` | Complex reasoning, architecture, difficult debugging and independent review |
| Sonnet 5.6 | `claude-sonnet-5-6` | Default implementation, testing, documentation and routine debugging |
| Haiku 5.5 | `claude-haiku-5-5` | Narrow, repetitive, high-volume and easily verified tasks |

Fable remains explicitly excluded. Do not assume that every model announced by Anthropic is selectable in Claude Code or on the project owner's subscription. The active `/model` picker is authoritative for account-specific availability. If a listed model is absent, use the best available model from the same role and record the actual identifier.

Opus 5.6 and Sonnet 5.6 were announced on 21 December 2026. Haiku 5.5 remains the current Haiku model in the published lineup at the time of this snapshot. Treat this table as a dated snapshot, not a permanent guarantee. Recheck Anthropic's model announcements and the active Claude Code picker before changing model-specific guidance.

## 3. Model responsibilities

### 3.1 Opus

Use Opus 5.6 when available. Opus 5.5 or another currently selectable Opus model is the fallback when Opus 5.6 is unavailable.

Use Opus when a task has substantial uncertainty, many interacting constraints or a high cost of error.

Typical work:

- Cross-project or platform architecture.
- Major technical decisions and trade-off analysis.
- Complex dependency and migration planning.
- Difficult, poorly understood bugs.
- Multi-system integration design.
- Deep security, privacy, licensing or data-governance analysis.
- Cross-document consistency reviews involving many canonical specifications.
- Independent review of consequential changes.
- Resolving conflicts between requirements or identifying missing assumptions.

Do not use Opus automatically for every implementation task. A clear, bounded task may be completed more efficiently by Sonnet.

### 3.2 Sonnet

Use Sonnet 5.6 as the default implementation model when available. Sonnet 5.5 or another currently selectable Sonnet model is the fallback.

Use Sonnet as the default model for most active development work.

Typical work:

- Implementing approved, well-defined changes.
- Writing and updating tests.
- Debugging with reproducible evidence.
- Refactoring within an established design.
- Documentation drafting and maintenance.
- Updating indexes and cross-references.
- Routine code review.
- Building a feature from an approved plan.
- Integrating components with clear interfaces.

Escalate to Opus when the task reveals architectural uncertainty, repeated failed approaches, complex interactions or a consequential unresolved decision.

### 3.3 Haiku

Use Haiku 5.5 when available. If it is not exposed in the active model picker, use Sonnet for small tasks when the remaining usage budget permits.

Use Haiku for narrow tasks with clear inputs and objectively checkable outputs.

Typical work:

- Classifying files or issues.
- Extracting specified metadata.
- Applying consistent labels.
- Producing short summaries.
- Checking a known list of links or identifiers.
- Formatting or transforming structured content.
- Generating a first-pass inventory from supplied material.
- Performing repetitive checks with explicit rules.

Do not delegate open-ended architecture, safety-sensitive analysis, legal interpretation, complex debugging or final approval to Haiku.

## 4. Effort levels

Effort controls the amount of reasoning a model applies. Current Claude Code documentation lists Low, Medium, High, XHigh and Max, but availability depends on the selected model, plan and installed Claude Code version. Use only options actually exposed by the environment. Do not assume every model supports every level. The `/effort ultracode` option enables dynamic workflow orchestration and uses XHigh effort; it is not simply another reasoning tier. Workflows can spawn multiple agents and consume usage much faster, so enable them only for tasks that benefit from coordinated multi-stage execution.

The following descriptions define the intended work profiles, not guaranteed provider settings.

| Effort profile | Use when | Typical work |
|---|---|---|
| Low | The task is simple, bounded and easy to verify | Extraction, formatting, simple summaries and mechanical edits |
| Medium | The task needs ordinary multi-step reasoning | Routine implementation, tests, documentation and focused debugging |
| High | Several constraints interact or errors would be costly | Complex implementation, non-trivial debugging, detailed reviews and design analysis |
| XHigh | The task needs extended reasoning across multiple interacting stages | Difficult architecture, unresolved root causes and complex cross-system reasoning |
| Max | The hardest tasks justify the highest available reasoning and usage cost | Critical architecture decisions and unusually difficult independent reviews |

### Effort selection rules

- Start with Medium for most Sonnet development tasks.
- Use Low for simple Haiku tasks.
- Use Medium for Haiku tasks that require comparing several supplied items or following a multi-step extraction procedure.
- Use High for Sonnet when implementation or debugging requires several interacting constraints.
- Use Medium or High for Opus according to the depth of analysis required.
- Use XHigh or Max only when the task warrants extended reasoning and the current usage phase has sufficient capacity.
- Treat Ultracode as an explicit workflow-orchestration choice, not a default effort setting. It can multiply agent activity and accelerate usage consumption.
- Do not use maximum effort to compensate for missing requirements, missing evidence, an oversized task or an overloaded context.
- If the required effort is unavailable for a model, choose the closest supported level and record the actual setting.

## 5. Model and effort selection matrix

| Task profile | Preferred model | Starting effort | Escalation condition |
|---|---|---|---|
| Simple extraction, classification or formatting | Haiku | Low | Ambiguous inputs or inconsistent output |
| Short summaries and routine checks | Haiku | Low or Medium | Requires synthesis across conflicting sources |
| Documentation edits with clear requirements | Sonnet | Medium | Cross-document conflict or unclear ownership |
| Routine implementation | Sonnet | Medium | Repeated failures or expanding design uncertainty |
| Feature implementation from an approved specification | Sonnet | Medium or High | Architecture or integration uncertainty |
| Test creation and ordinary debugging | Sonnet | Medium | Root cause remains unclear after evidence gathering |
| Complex debugging across components | Opus or Sonnet | High | Use Opus when system-level reasoning is needed |
| Architecture and technology decisions | Opus | High | Use maximum effort only for unusually difficult decisions |
| Security, privacy, licensing or legal-source review | Opus | High | Specialist or authoritative human review remains required |
| Large cross-document audit | Opus | High | Split the audit if context or scope becomes unwieldy |
| Independent review of a substantial change | Opus | High | Focus review on risk and acceptance criteria |

This matrix is a starting point. The project owner may choose a different model when task evidence, current model capability or available usage justifies it.

## 6. End-to-end workflow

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
3. Open `docs/README.md` only when repository-wide discovery or ownership lookup is needed.
4. Read the canonical specification that owns the requirement.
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

## 7. Switching models during a task

A model change is a deliberate handover, not an automatic retry.

Before switching:

1. Explain why the current model or effort is no longer suitable.
2. Preserve the current plan, findings and test evidence.
3. Identify what the next model is expected to do.
4. Confirm that the next model is available and appropriate.
5. Keep the original acceptance criteria unchanged unless the project owner approves a scope change.

Do not silently downgrade a difficult task to a smaller model because of usage limits. Pause, reduce scope or ask the project owner to choose.

## 8. Usage and session planning

Claude Code usage limits vary by subscription, model, effort, context size, feature use and provider policy. Check the live account indicators rather than relying on remembered quota amounts.

### 8.1 Temporary doubled-limit period: 29 December 2026 to 4 January 2027

The project owner reports that both the five-hour usage limit and the weekly usage limit are temporarily doubled until 4 January 2027. Anthropic's published holiday promotion describes up to twice the usage on eligible paid plans from 21 December 2026 until 3 January 2027 at 4 p.m. Pacific Time. That published end time corresponds to 4 January 2027 at 00:00 in Portugal (WET).

Apply the temporary accelerated plan only while the account visibly shows the increased limits. The promotion is eligibility-dependent and described by Anthropic as "up to" twice the usage; do not assume that every account receives identical treatment. The project owner's observed account limits take precedence for practical scheduling.

During this temporary period:

1. Prioritise high-value tasks that unblock multiple CMR workstreams or reduce major project risks.
2. Use Opus 5.6 for architecture, difficult planning, complex technical decisions and independent reviews.
3. Use Sonnet 5.6 for the bulk of implementation, tests, documentation and integration work.
4. Use Haiku 5.5 for bounded inventories, mechanical documentation checks, classification and repetitive verification.
5. Increase the number of coherent tasks completed per cycle, while retaining task plans, acceptance criteria, tests and review.
6. Use High or XHigh effort where it materially improves difficult work. Use Max selectively for exceptional tasks.
7. Consider Ultracode only for work that benefits from parallel, multi-stage agent workflows. It can consume the larger allowance quickly and must not be enabled globally just to maximise activity.
8. Front-load tasks with dependencies, difficult unknowns or long validation paths. Leave independent, low-risk tasks for the normal-capacity period.
9. Keep work checkpointed. Before the promotion ends, finish or safely pause each active task and write a handover with repository state, changed files, tests, outstanding issues and next action.
10. Do not relax approval, source, licensing, privacy, safety, testing or release gates to take advantage of the temporary increase.

The objective is to use the temporary capacity to move more approved work into validated states, not to maximise token consumption, commit count or unfinished parallel activity.

### 8.2 Normal-capacity fallback from 4 January 2027

At the end of the temporary period, return to the ordinary quota-aware workflow without pausing CMR development.

1. Recheck the five-hour and weekly limits shown in Claude Code.
2. Use Sonnet 5.6 at Medium as the default for implementation, tests and documentation.
3. Reserve Opus 5.6 at Medium or High for architecture, complex debugging, high-impact decisions and independent reviews.
4. Use Haiku 5.5 at Low or Medium for suitable narrow tasks when it is available.
5. Keep XHigh, Max and Ultracode for exceptional work. Do not use them routinely under the normal allowance.
6. Split large tasks into smaller independently testable checkpoints.
7. Prioritise blockers, dependency-unlocking work, regression fixes and tasks close to acceptance.
8. Prepare specifications, review diffs and organise source material between usage windows where these activities do not require a Claude session.
9. When a quota limit is reached, preserve the current state and resume after reset. Do not silently downgrade a complex task or abandon validation.
10. Re-estimate the schedule after observing at least two normal weekly cycles.

### 8.3 Persistent scheduling rules

- Prioritise high-risk blockers and work that unlocks other tasks.
- Use Haiku for suitable repetitive work to preserve stronger models for tasks that need them.
- Use Sonnet for the bulk of implementation.
- Reserve Opus for decisions and tasks where its additional reasoning is justified.
- Avoid spending high effort on trivial tasks.
- Keep work in small checkpoints so progress survives session or quota limits.
- Before a usage reset or expected interruption, finish a coherent checkpoint and write a handover.
- Do not assume a reset time, quota amount or model availability. Check the current account and Claude Code interface.
- Do not treat usage consumed as a productivity target.

A weekly or session budget may guide prioritisation, but it must not override correctness, safety, testing or approval requirements.

## 9. Evaluation and calibration

Review model assignments periodically using actual CMR tasks.

For comparable tasks, record:

- Exact model identifier and effort.
- Task category and complexity.
- Whether the result met acceptance criteria.
- Factual and technical accuracy.
- Number and severity of corrections.
- Test outcomes.
- Time to a validated result.
- Context or usage consumption where visible.
- Whether escalation was needed.

Prefer validated outcomes over raw output volume, commit count or apparent speed.

Change the model matrix only when repeated evidence supports the change. Reassess after significant model updates because capability and effort behaviour may change.

## 10. Approval and safety boundaries

Model selection does not grant authority.

The following always require the project owner's explicit approval under the repository's governance rules:

- Changes to product scope or approved requirements.
- Implementation where implementation approval has not been granted.
- New data acquisition or redistribution.
- Provider contact or external integrations.
- Paid services or API usage.
- Licensing decisions.
- Security or privacy policy changes.
- Public pilots, legal claims and releases.
- Changes to authoritative geographic, infrastructure or operational data.

For factual or geographic work, follow [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md). AI-generated content must not become authoritative CMR data without source checking and human approval.

This workflow does not authorise any AI capability in CMR itself. It only governs supervised use of Claude Code as a development tool.

## 11. Relationship to other documentation

- [Claude Code project instructions](../../CLAUDE.md) define repository-wide rules and selective context loading.
- [Task-specific reading guide](task-guides/README.md) is the default Claude Code document router.
- [Documentation index](../README.md) is the repository-wide catalogue, not a mandatory task context file.
- [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md) governs reference-sensitive work and approval.
- Future CMR runtime model-management requirements, if approved, must remain separate from this development workflow.

## 12. Maintenance

Review this document when:
- The temporary holiday usage promotion ends on 4 January 2027 and the normal-capacity fallback becomes active.
- The project owner's account no longer displays the temporary doubled limits.

- Claude Code changes model or effort controls.
- A model family is added, renamed, retired or materially updated.
- Actual CMR development evidence shows that the allocation matrix is inefficient.
- The project owner changes the development workflow.

Keep model versions and provider-specific details current only after checking authoritative Anthropic documentation and the active Claude Code environment. Recheck the temporary-versus-normal usage schedule after promotions or plan changes. Do not add Fable to this workflow unless the project owner explicitly changes the exclusion.
