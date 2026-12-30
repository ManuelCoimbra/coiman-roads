# MVP and Release Acceptance Criteria

**Status: Approved planning requirements.** Release dates, sequencing and cadence are maintained exclusively in [the strategic roadmap](ROADMAP.md). They are estimates, not commitments, and do not authorise a release.

## 1. Purpose

Prevent CMR's long-term scope from obscuring the minimum evidence required for a useful and dependable first release. Define release readiness by product capability, not by the number of documented features.

## 2. Release units

Assess CMR Wiki, CMR Maps, CMR Navigation, CMR What If? and Those Old Times as independently gated release tracks, with shared foundation gates. A track may be useful before the other tracks are complete. Those Old Times remains a dedicated experience within CMR, not a fifth product area. What If? and Those Old Times retain strict separation from operational routing.

A CMR-wide launch is not required before individual products can enter alpha, pilot or beta. Each release track and each geographic coverage increment must have a separately defined scope and acceptance decision. A beta in one track or area does not imply that other tracks, regions, modes or datasets are ready.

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

## 6.1 What If? readiness

CMR What If? may progress through alpha, pilot, closed beta, public beta and stable release independently when its own evidence and the shared foundation gates pass. Its release scope must include:

- A bounded set of projects, places, modes and time periods, with excluded coverage stated.
- A dated project-status history supported by authoritative sources. Distinguish proposed, under assessment, approved, delayed, modified, cancelled, under construction, completed and never built where the canonical specification supports those states.
- Evidence class kept separate from project status. Label documented, reconstructed and hypothetical content explicitly.
- Source title, publisher, publication date, relevant event/effective date, access date, licence or rights status, claim coverage and unresolved uncertainty for every material claim.
- Geometry provenance, date, precision, confidence and whether it is exact, approximate, reconstructed or hypothetical. Preserve competing alignments and design revisions separately.
- Clear visual conventions, accessible labels and a legend that does not rely on colour alone.
- Editorial review of status, chronology, source conflicts and public-facing descriptions.
- Tests proving that proposed, cancelled, incomplete and hypothetical infrastructure cannot enter operational maps, destination search or active routing.
- User-facing scope, known limitations, source coverage, correction process, support, incident handling and rollback arrangements.

A planning approval, procurement award, construction announcement or project-status label does not prove that infrastructure is complete, open or operational. A What If? release cannot provide operational route guidance for unverified infrastructure.

## 6.2 Those Old Times readiness

CMR Those Old Times may progress through alpha, pilot, closed beta, public beta and stable release independently when its own evidence and the shared foundation gates pass. Its release scope must include:

- A bounded historical period, geographic area, transport modes and record families, with evidence gaps and excluded periods stated.
- Dated historical states for roads, routes, facilities, signs and relevant territorial entities. Record date precision and distinguish exact dates from ranges or estimates.
- Source provenance for each material historical claim, including creator or authority, publication date, source date, archive or repository, relevant passage or record, rights status and confidence.
- Historical geometry stored as a dated state. It must not overwrite current geometry or appear as current operational infrastructure.
- Separate dates for the historical network state and any aerial or satellite image capture. Never imply that an image date and network date are identical unless evidence establishes that relationship.
- Clear distinctions between documented originals, corroborated claims, reconstructions, disputed interpretations and hypothetical illustrations.
- Rights review for maps, aerial and satellite imagery, photographs, archival documents, literary extracts and other media. Public availability alone does not establish reuse permission.
- Editorial review of chronology, historical names, geographic relationships, source conflicts and sensitive historical context.
- Tests proving that historical roads, facilities, signs and services cannot enter current destination search or active routing, and that historical signage is never presented as current legal guidance.
- User-facing scope, known limitations, source coverage, correction process, support, incident handling and rollback arrangements.

A historical experience may release with incomplete coverage when the limits are explicit and the published records meet their evidence and rights requirements. It must never imply complete historical coverage for a period or region without quantified evidence.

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

The monthly beta planning rhythm, between-milestone updates and urgent-fix handling are defined exclusively in [the strategic roadmap](ROADMAP.md). This document owns release acceptance evidence, not release scheduling.

## 9. Release timing

Use [the strategic roadmap](ROADMAP.md) as the sole source of release windows, target dates, sequencing and schedule estimates. Do not copy those dates into acceptance documents or infer a release commitment from a target window. Reassess timing through the roadmap's review process. All releases remain subject to the product-specific evidence in this document and explicit project-owner approval.

## 10. Release candidate and public launch

A release candidate requires completed acceptance tests, no unresolved blocking defects, documented known issues, security review, privacy review, accessibility evidence, licence approval, operational ownership, support arrangements and owner sign-off.

Public launch additionally requires approved distribution, signing, update, rollback, status and incident processes.

## 11. Feature maturity labels

Use consistent states such as proposed, researched, specified, prototype, internally tested, owner-reviewed, release candidate, released, deprecated and withdrawn. A feature's presence in documentation must never imply implementation.

## 12. Decision record

Each release decision must record scope, excluded capabilities, evidence, risks, accepted limitations, test results, data coverage, responsible owner and explicit approval date.

## 13. Dependencies

Depends on all product specifications, QA, Security, Operations, Coverage Metrics and Cost Sustainability. Release gates cannot be bypassed by roadmap pressure.
