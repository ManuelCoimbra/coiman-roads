# Claude Code Model Selection and Effort Guide

This document owns model roles, effort profiles, the selection matrix and the dated model-availability snapshot. Use the [workflow index](CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md) to select other development-process guidance.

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
