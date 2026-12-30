# Claude Task Guides

Start with the guide matching the task. Load another guide only when the work crosses its domain. Do not load the full documentation index for a focused task.

| Task area | Focused guide |
|---|---|
| Scope, milestones, regional planning, storage, supervised work or release readiness | [Planning and Governance](planning-and-governance.md) |
| Architecture, APIs, UX, search, offline, performance, operations, hosting or internationalisation | [Platform and Engineering](platform-and-engineering.md) |
| Data models, provenance, Wiki research, historical research, toll law or aviation sources | [Data and Research](data-and-research.md) |
| Maps, Navigation, public transport, toll costing, permits or aviation journeys | [Mobility and Transport](mobility-and-transport.md) |
| Audit scripts, documentation checks, research registers, data validation or Claude context tooling | [Audit Tooling](../AUDIT_TOOLING_TASK_GUIDE.md) |
| Flags Revamp, wellbeing, health, entertainment or What If? | [Cross-Product Capabilities](cross-product-capabilities.md) |

For model selection, effort, escalation and handovers, see [Claude Code Model and Effort Workflow](../CLAUDE_CODE_MODEL_AND_EFFORT_WORKFLOW.md). For reference-sensitive work and approval boundaries, follow the [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md).

## Shared change rules

- Keep one canonical owner for each requirement. Link to it instead of copying detail.
- Give every task row exactly one canonical document in `Start with`. Put alternatives and supporting specifications in `Add when needed`, and split distinct tasks into separate rows.
- Treat indexes as navigation layers. Load only the relevant child specification.
- Keep compatibility files as short pointers. Update inbound links and the canonical documentation index when files move or split.
- Preserve requirement meaning, approval status, legal conditions, provenance and safety constraints.
- Before implementation, verify that the exact task, dependencies and acceptance criteria satisfy the conditional approval gates in [Supervised Development Workflow](../../SUPERVISED_DEVELOPMENT_WORKFLOW.md). Concept or documentation approval alone is insufficient.
- Structural documentation changes do not change product scope or grant permission for separate activities such as data acquisition, provider contact, integrations, paid services, deployment, pilots or releases.
