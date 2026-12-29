# MVP and Release Acceptance Criteria

**Status: Approved planning requirements.** This document does not set a launch date or authorise a release.

## 1. Purpose

Prevent CMR's long-term scope from obscuring the minimum evidence required for a useful and dependable first release. Define release readiness by product capability, not by the number of documented features.

## 2. Release units

Assess CMR Wiki, CMR Maps and CMR Navigation independently, with shared foundation gates. A product may be useful before all five product areas are complete. CMR What If? and Those Old Times retain strict separation from operational routing.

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

CMR Maps is developed independently of FR. Before a map release, require approved original data sources and licences, documented provenance, positional accuracy measures, topology tests, layer separation, editing safeguards, offline behaviour, cross-platform rendering tests, performance budgets and clear treatment of unknown geometry. Reuse of FR source datasets is optional and requires separate source, licence and suitability checks. The FR renderer is not a CMR dependency.

## 6. Navigation readiness

Require validated routing topology, legal restrictions, representative reference journeys, mode-specific data coverage, source freshness thresholds, route error measurements, disruption handling, offline/degraded behaviour and safety review. Unsupported modes or regions must be clearly excluded rather than simulated as available.

## 7. Release candidate and public launch

A release candidate requires completed acceptance tests, no unresolved blocking defects, documented known issues, security review, privacy review, accessibility evidence, licence approval, operational ownership, support arrangements and owner sign-off.

Public launch additionally requires approved distribution, signing, update, rollback, status and incident processes.

## 8. Feature maturity labels

Use consistent states such as proposed, researched, specified, prototype, internally tested, owner-reviewed, release candidate, released, deprecated and withdrawn. A feature's presence in documentation must never imply implementation.

## 9. Decision record

Each release decision must record scope, excluded capabilities, evidence, risks, accepted limitations, test results, data coverage, responsible owner and explicit approval date.

## 10. Dependencies

Depends on all product specifications, QA, Security, Operations, Coverage Metrics and Cost Sustainability. Release gates cannot be bypassed by roadmap pressure.
