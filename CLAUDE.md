# Claude Code Project Instructions

## Project status
Coiman Roads (CMR) is a public concept-stage project. This repository contains planning, requirements and research documents. Do not assume production applications, databases, APIs or services exist.

## Product model
CMR has four product areas: CMR Wiki, CMR Maps, CMR Navigation and CMR What If?. Shared platform foundations support all four. CMR Those Old Times is a dedicated historical experience, not a fifth standalone product.

## Documentation loading policy
Do not read every document by default. Start with `README.md`, this file and `docs/README.md`. Load only the canonical documents needed for the task, then follow their dependencies. Prefer the focused files under `docs/products/`, `docs/domains/`, `docs/data/` and `docs/planning/`. Do not load a full research inventory or all milestone periods unless the task requires them.

| Task | Load |
|---|---|
| Wiki | Wiki editorial and content governance, product requirements, data standards |
| Maps | Map specification, data foundation, data standards, technology stack |
| Navigation | Focused navigation files, routing engine, journey costs or live disruptions as relevant |
| What If? | What If? specification and relevant map, routing and data foundation documents |
| Historical roads | Those Old Times specification and relevant historical source records |
| Portugal data | Only the relevant thematic file under `docs/data/portugal/`, plus source and data standards |
| Mobility services | Only the relevant file under `docs/domains/mobility/` and its dependencies |
| Health and wellbeing | Health integration, journey wellbeing, security and privacy, notifications |
| Architecture | Platform architecture, technology stack, data foundation and relevant quality requirements |
| Release planning | Strategic roadmap and only the relevant milestone period |

## Non-negotiable rules
- Preserve source provenance, licence terms, attribution and redistribution restrictions. Do not acquire or publish data without rights review.
- Keep source-readiness status separate from provider-contact status. Do not contact providers without explicit approval.
- Treat Portuguese legal, toll, access and vehicle rules as jurisdiction-specific, versioned and date-effective. Cite primary sources and record uncertainty.
- Do not invent coverage, live availability, data freshness or operational capabilities.
- Navigation must not provide unsafe or ambiguous instructions. Distinguish verified, stale, unavailable and unknown data.
- Health data is sensitive. Use explicit, granular consent, minimise collection and preserve source priority. CMR must not diagnose, recommend treatment, alter medical devices or claim fitness to drive.
- Protect privacy, accessibility, security, resilience and performance across all products.
- CMR Maps is independent of Flags Revamp map completion. Do not port the FR Canvas renderer.
- Technology selection and documentation approval do not authorise implementation.

## Approval authority
Concept approval is not implementation approval. Obtain separate explicit approval before implementation, data acquisition, provider contact, external integrations, paid services, public pilots, legal claims or releases. Roadmap dates are estimates, not commitments or release authorisation.

## Working method
1. Identify the task and its canonical specification.
2. Check existing documentation for overlap before proposing new scope.
3. Preserve approved requirements and record unresolved decisions.
4. Make the smallest coherent change.
5. Update the documentation index and affected cross-references.
6. Validate links, terminology, identifiers and acceptance criteria.
7. Report changed files, assumptions, tests and unresolved issues.

## Language
Write technical specifications, Claude-facing documentation and code comments in English. Maintain public-facing English and European Portuguese (PT-PT) content where practical.
