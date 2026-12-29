# MVP and Release Acceptance Criteria

**Status: Approved planning requirements.** Indicative release windows are recorded in section 9 and the roadmap. They are estimates, not commitments, and do not authorise a release.

## 1. Purpose

Prevent CMR's long-term scope from obscuring the minimum evidence required for a useful and dependable first release. Define release readiness by product capability, not by the number of documented features.

## 2. Release units

Assess CMR Wiki, CMR Maps and CMR Navigation independently, with shared foundation gates. A product may be useful before all five product areas are complete. CMR What If? and Those Old Times retain strict separation from operational routing.

A CMR-wide launch is not required before individual products can enter alpha, pilot or beta. Each product and each geographic coverage increment must have a separately defined scope and acceptance decision. A beta in one area or product does not imply that other products, regions, modes or datasets are ready.

## 3. Shared foundation gate

Before public release of any product, require:
- Stable entity identifiers and documented schemas.
- Source provenance, licence and temporal metadata.
- Data-quality and correction workflows.
- Security and privacy review appropriate to the data.
- Accessibility review for critical flows.
- Error, degraded and offline states.
- Backup and recovery appropriate to the service.
- Tested deployment and rollback.
- User-facing limitations and support information.

## 4. Wiki readiness

Define a bounded geographic and entity scope. Require reliable source citations, article templates, revision history, correction workflow, language policy, duplicate handling and quality checks. Do not claim complete Portugal coverage unless quantified coverage evidence supports it.

## 5. Maps readiness

CMR Maps is an independent implementation using MapLibre and the CMR Data Foundation. FR completion is not a prerequisite. Before map implementation, approve the CMR scope, data sources and licences, platform strategy and validation plan. Acceptance requires topology tests, positional accuracy measures, layer separation, editing safeguards, performance budgets, offline tests and clear treatment of unknown geometry. Reused FR source data must pass provenance, licence, accuracy and fitness-for-purpose checks.

## 6. Navigation readiness

Require validated routing topology, legal restrictions, representative reference journeys, mode-specific data coverage, source freshness thresholds, route error measurements, disruption handling, offline/degraded behaviour and safety review. Unsupported modes or regions must be clearly excluded rather than simulated as available.

## 7. Beta progression and acceptance

Use product-specific stages rather than one CMR-wide beta date:

1. **Internal alpha:** core workflows pass automated and manual tests using synthetic, public or otherwise approved test data.
2. **Limited pilot:** a defined group tests a bounded capability or geographic area. The owner approves the pilot scope, participants, data use and feedback process.
3. **Closed beta:** pilot findings are reviewed, blocking defects are resolved, and the product-specific beta gate is met.
4. **Public beta:** the product is available to a wider audience with clear beta labelling, scope, known limitations, support and feedback channels.
5. **Progressive expansion:** new regions, modes, datasets and capabilities are released as separately validated increments.
6. **Stable release:** all relevant release acceptance criteria are met and the project owner explicitly approves the release.

Every beta increment must document:
- Product, version, geographic coverage and supported capabilities.
- Excluded regions, modes, features and known data gaps.
- Data sources, licences, verification status and freshness expectations.
- Test evidence, unresolved defects and accepted limitations.
- Privacy, security, accessibility and operational review status.
- Support, feedback, incident reporting, rollback and update arrangements.
- The responsible owner and explicit approval for that release.

Navigation beta access must be limited to routes, modes and areas that pass the stricter navigation acceptance criteria. A beta label does not reduce safety, legal, privacy or data-quality requirements. Health and medical integrations remain separately gated and must not be enabled merely because another product enters beta.

## 8. Beta update cadence

Plan one monthly beta milestone for each product that is actively in beta. Use it to review and communicate the accumulated changes, test results, data coverage, known issues and next priorities. A monthly milestone is a planning rhythm, not a requirement to publish a build when no meaningful, validated change is ready.

Smaller updates may be published between monthly milestones when they pass the relevant tests and review. Critical security fixes, serious defects and verified safety-related or operational data corrections must not wait for the monthly milestone. Do not ship unvalidated changes to maintain a weekly release schedule.

Maintain versioned release notes for each beta update. Products may follow different cadences and must not be held back by unrelated product readiness.

## 9. Indicative release windows

The planned start of active project work is **1 January 2027 at 13:00 WET (Europe/Lisbon)**. Use the following estimates for planning and reassess them as evidence accumulates.

| Release track | Indicative target |
|---|---|
| CMR Wiki internal alpha | Q2 2027 |
| CMR Wiki limited pilot | Q3 2027 |
| First public CMR beta, expected to be Wiki-led | Q4 2027–H1 2028 |
| CMR Wiki stable release | H2 2028–2029 |
| CMR Maps internal alpha | H2 2027–H1 2028, subject to its separate implementation approval |
| CMR Maps regional beta | H2 2028–2029 |
| CMR Maps stable release | 2029–2030 |
| CMR Navigation internal alpha | 2028–2029 |
| CMR Navigation closed beta | 2029–2030, subject to all navigation safety gates |
| CMR Navigation public beta | 2030 or later |
| Mature integrated Portugal platform | 2029–2030 or later |

The first useful public CMR release is estimated for late 2027 to H1 2028. The estimates use the development pace demonstrated by Coiman IDE as a reference for delivery capacity, while accounting for CMR-specific geographic data, licensing, topology, legal, operational and safety dependencies. These dependencies make the estimates less predictable than ordinary application feature development.

Products may release independently. CMR What If? and CMR Those Old Times may be delivered as bounded content-led experiences when their own source, editorial and acceptance requirements are met. Do not delay a ready product solely because another product is behind.

These dates are planning ranges only. They are not deadlines, public launch announcements or permission to bypass acceptance criteria. Review them at monthly planning milestones and whenever scope, available development time, external data access or critical dependencies change. The project owner must approve each pilot, beta and stable release separately.

## 10. Release candidate and public launch

A release candidate requires completed acceptance tests, no unresolved blocking defects, documented known issues, security review, privacy review, accessibility evidence, licence approval, operational ownership, support arrangements and owner sign-off.

Public launch additionally requires approved distribution, signing, update, rollback, status and incident processes.

## 11. Feature maturity labels

Use consistent states such as proposed, researched, specified, prototype, internally tested, owner-reviewed, release candidate, released, deprecated and withdrawn. A feature's presence in documentation must never imply implementation.

## 12. Decision record

Each release decision must record scope, excluded capabilities, evidence, risks, accepted limitations, test results, data coverage, responsible owner and explicit approval date.

## 13. Dependencies

Depends on all product specifications, QA, Security, Operations, Coverage Metrics and Cost Sustainability. Release gates cannot be bypassed by roadmap pressure.
