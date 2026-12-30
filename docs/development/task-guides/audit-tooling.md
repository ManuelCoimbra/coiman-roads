# Audit Tooling Task Guide

Use the [Shared Audit Toolkit Architecture and Delivery Plan](../SHARED_AUDIT_TOOLKIT_ARCHITECTURE_AND_DELIVERY_PLAN.md) as the canonical owner for toolkit boundaries, shared interfaces, phases and acceptance criteria.

| Task | Start with | Add when needed |
|---|---|---|
| Markdown structure, links, anchors, canonical index ownership or conflict candidates | `python -m cmr_audit documentation check` and [Documentation Quality Gates](../DOCUMENTATION_QUALITY_GATES.md) | Existing checker source and explicit ownership registry |
| Structured source research or AML coverage | [Research Audit Toolkit](../RESEARCH_AUDIT_TOOLKIT.md) | Relevant research profile and category evidence |
| Phase 0 compatibility baseline or Phase 1 research migration | [Phase 0 Compatibility Baseline](../AUDIT_TOOLKIT_PHASE_0_COMPATIBILITY_BASELINE.md) | Shared architecture and only the relevant phase/module details |
| Shared audit framework or toolkit implementation | [Shared Audit Toolkit Architecture](../SHARED_AUDIT_TOOLKIT_ARCHITECTURE_AND_DELIVERY_PLAN.md) | Only the phase and module being implemented |
| Shared research CLI or region profile | [Research Audit Toolkit](../RESEARCH_AUDIT_TOOLKIT.md) and `cmr_audit/` | The selected profile, compatibility baseline and focused tests |
| Claude task routing, context plans or handovers | [Claude Task Guides](README.md) | [Claude Context and Workflow Toolkit](../CLAUDE_CONTEXT_AND_WORKFLOW_TOOLKIT.md), shared audit architecture |
| Requirement or milestone traceability | [Product Requirements](../../PRODUCT_REQUIREMENTS.md) and [Requirements and Delivery Toolkit](../REQUIREMENTS_AND_DELIVERY_TOOLKIT.md) | Relevant milestone parent, acceptance criteria, test references and completion evidence |
| Data or geospatial validation | [Data Foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md) and [Data Quality and Geospatial Toolkit](../DATA_QUALITY_AND_GEOSPATIAL_TOOLKIT.md) | Versioned schema, synthetic fixtures and relevant provenance rules |
| Network or mobility validation | [Routing and Journey Engine](../../ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md) | Mode-specific topology, access and safety requirements |

Do not load all toolkit specifications for a task. Load this guide, the single owning toolkit document and only the relevant phase/module details. Toolkits report findings; they do not grant approval or modify canonical records automatically.
