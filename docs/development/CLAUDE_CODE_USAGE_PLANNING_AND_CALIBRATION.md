# Claude Code Usage Planning and Calibration

This document owns quota-aware session planning, temporary usage periods, normal-capacity fallback, evaluation and workflow maintenance. Use the [workflow index](CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md) to select other development-process guidance.

<a id="8-usage-and-session-planning"></a>

## Usage and session planning

Claude Code usage limits vary by subscription, model, effort, context size, feature use and provider policy. Check the live account indicators rather than relying on remembered quota amounts.

<a id="81-temporary-doubled-limit-period-29-december-2026-to-4-january-2027"></a>

### Temporary doubled-limit period: 29 December 2026 to 4 January 2027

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

<a id="82-normal-capacity-fallback-from-4-january-2027"></a>

### Normal-capacity fallback from 4 January 2027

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

<a id="83-persistent-scheduling-rules"></a>

### Persistent scheduling rules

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

<a id="9-evaluation-and-calibration"></a>

## Evaluation and calibration

Review model assignments periodically using actual CMR tasks.

For comparable tasks, record:

- Exact model identifier and effort.
- Task category and complexity.
- Exact task-guide filename and route label, when a context plan is used.
- Required and selected optional document paths.
- Planner-reported character count.
- Observed input/context token count, only when Claude Code exposes it.
- Whether the result met acceptance criteria.
- Factual and technical accuracy.
- Number and severity of corrections.
- Test outcomes.
- Time to a validated result.
- Whether escalation was needed.

Compare runs only when task scope, route, selected documents, model identifier and effort are sufficiently similar. Use repeated observations across more than one task category. Report the sample size, median and range. Do not derive a universal token-per-character factor from one task or one model.

**Privacy and collection boundary:** record metadata and aggregate outcomes only. Do not copy prompts, conversation transcripts, source text, credentials, personal information or sensitive data into measurement records. If exact token/context usage is not visible, record it as unavailable and keep token estimates null. Do not add telemetry, background collection, external services or tracking to the context planner. Measurement remains manual and opt-in.

Use the [manual calibration observation template](CLAUDE_CODE_CALIBRATION_OBSERVATION_TEMPLATE.md) to record task metadata and visible usage indicators. Keep it blank until real observations are available. The same template includes a separate review record for confirmed findings, false positives and independently identified omissions.

Prefer validated outcomes over raw output volume, commit count or apparent speed.

Change the model matrix only when repeated evidence supports the change. Reassess after significant model updates because capability and effort behaviour may change.

<a id="12-maintenance"></a>

## Maintenance

Review this document when:
- The temporary holiday usage promotion ends on 4 January 2027 and the normal-capacity fallback becomes active.
- The project owner's account no longer displays the temporary doubled limits.

- Claude Code changes model or effort controls.
- A model family is added, renamed, retired or materially updated.
- Actual CMR development evidence shows that the allocation matrix is inefficient.
- The project owner changes the development workflow.

Keep model versions and provider-specific details current only after checking authoritative Anthropic documentation and the active Claude Code environment. Recheck the temporary-versus-normal usage schedule after promotions or plan changes. Do not add Fable to this workflow unless the project owner explicitly changes the exclusion.
