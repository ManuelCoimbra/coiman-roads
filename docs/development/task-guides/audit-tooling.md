# Audit Tooling Task Guide

Use the [Shared Audit Toolkit Architecture and Delivery Plan](../SHARED_AUDIT_TOOLKIT_ARCHITECTURE_AND_DELIVERY_PLAN.md) as the canonical owner for toolkit boundaries, shared interfaces, phases and acceptance criteria.

| Task | Start with | Add when needed |
|---|---|---|
| Markdown structure, links, anchors, canonical index ownership or conflict candidates | `python -m cmr_audit documentation check` and [Documentation Quality Gates](../DOCUMENTATION_QUALITY_GATES.md) | Existing checker source and explicit ownership registry |
| Structured source research or AML coverage | [Research Audit Toolkit](../RESEARCH_AUDIT_TOOLKIT.md) | Relevant research profile and category evidence |
| Phase 0 compatibility baseline or Phase 1 research migration | [Phase 0 Compatibility Baseline](../AUDIT_TOOLKIT_PHASE_0_COMPATIBILITY_BASELINE.md) | Shared architecture and only the relevant phase/module details |
| Shared audit framework or toolkit implementation | [Shared Audit Toolkit Architecture](../SHARED_AUDIT_TOOLKIT_ARCHITECTURE_AND_DELIVERY_PLAN.md) | Only the phase and module being implemented |\n| Audit toolkit consolidation, compatibility or calibration | [Phase 7 Consolidation Review](../AUDIT_TOOLKIT_PHASE_7_CONSOLIDATION_REVIEW.md) | The specific module guide, compatibility baseline or representative CI evidence under review |
| Shared research CLI or region profile | [Research Audit Toolkit](../RESEARCH_AUDIT_TOOLKIT.md) and `cmr_audit/` | The selected profile, compatibility baseline and focused tests |
| Claude task routing, context plans or handovers | [Claude Task Guides](README.md) | [Claude Context and Workflow Toolkit](../CLAUDE_CONTEXT_AND_WORKFLOW_TOOLKIT.md), shared audit architecture |
| Requirement or milestone traceability | [Requirements and Delivery Toolkit](../REQUIREMENTS_AND_DELIVERY_TOOLKIT.md) | [Product Requirements](../../PRODUCT_REQUIREMENTS.md), relevant milestone parent, acceptance criteria, test references and completion evidence |
| Data or geospatial validation | [Data Quality and Geospatial Toolkit](../DATA_QUALITY_AND_GEOSPATIAL_TOOLKIT.md) | [Data Foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md), versioned schema, synthetic fixtures and relevant provenance rules |
| Network contract or synthetic fixture design | [Network and Mobility Contracts](../NETWORK_AND_MOBILITY_CONTRACTS.md) | [Shared Audit Toolkit Architecture](../SHARED_AUDIT_TOOLKIT_ARCHITECTURE_AND_DELIVERY_PLAN.md), [Routing and Journey Engine](../../ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md), [Data Foundation](../../CMR_DATA_FOUNDATION_SPECIFICATION.md) and only the relevant synthetic fixtures |
| Network or mobility validator implementation and tests | [Network and Mobility Validator](../NETWORK_MOBILITY_VALIDATOR.md) | [Phase 6B Validator Proposal](../NETWORK_MOBILITY_VALIDATOR_PHASE_6B_PROPOSAL.md), [Network and Mobility Contracts](../NETWORK_AND_MOBILITY_CONTRACTS.md), shared audit models and synthetic fixtures |

Do not load all toolkit specifications for a task. Load this guide, the single owning toolkit document and only the relevant phase/module details. Toolkits report findings; they do not grant approval or modify canonical records automatically.
