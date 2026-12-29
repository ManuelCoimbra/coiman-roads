# Data Ingestion and Lifecycle Specification

**Status: Approved concept-stage requirements.** This document does not authorise automated collection, scraping, provider access or production ingestion.

## 1. Purpose and ownership

Define the controlled lifecycle through which external and internally collected information becomes CMR data. CMR Data Foundation and Data Standards remain canonical for entity identity, provenance, temporal records, licences and quality states. This document governs pipelines and workflow, not a second data model.

## 2. Source registration

Every source or feed requires a source record containing owner/publisher, official URL or endpoint, contact where available, licence and terms, permitted purposes, geographic coverage, data categories, publication cadence, expected update interval, access method, authentication requirements, attribution, retention constraints and review date.

A source must not enter production ingestion until its rights, technical access and operational ownership are approved.

## 3. Pipeline stages

Use explicit stages: discovery, permission review, acquisition, immutable raw capture where permitted, parsing, schema validation, normalisation, entity matching, spatial and temporal validation, quality assessment, conflict detection, human review where required, publication and monitoring.

Each stage must be repeatable and observable. Preserve source payloads only where licence, privacy, security and retention rules permit. Store derived records with lineage to their input versions.

## 4. Update and change detection

Support full snapshots, incremental updates, change feeds and manual submissions. Record retrieval time separately from source publication and effective dates. Detect missing, delayed, partial, duplicated and unexpectedly changed feeds. A failed update must not erase the last valid published dataset.

Use source-specific schedules and rate limits. Do not assume a feed's advertised cadence equals actual freshness.

## 5. Entity matching and conflicts

Match records using stable identifiers first, then reviewed combinations of names, geometry, operator, address and temporal context. Similarity scores may propose matches but must not merge safety-critical or legally significant entities automatically.

When sources disagree, preserve competing evidence, source authority, effective dates and confidence. Apply a documented precedence policy per data domain. Do not silently overwrite a verified record with a less authoritative source.

## 6. Validation

Validate schemas, identifiers, referential integrity, coordinates, geometry validity, topology, units, time zones, date ranges, service calendars, licence metadata and mandatory provenance. Domain checks must include plausible road connectivity, valid public transport relationships and mode-specific access rules.

Safety-critical changes require human review. Validation failure must quarantine the affected records and explain the reason.

## 7. Publication and rollback

Publish versioned datasets atomically where possible. Record dataset version, source versions, transformation version, validation results, publication time and change summary. Support rollback to the last accepted version without losing audit history.

Consumers must be able to identify the dataset version used in a route, map view, analysis or Wiki article.

## 8. Retention and deletion

Define retention per source and data category. Honour licence expiry, withdrawal, correction, privacy deletion and legal holds. Removing a source record must trigger a dependency assessment for derived datasets and published outputs. Preserve only information that may lawfully be retained.

## 9. Monitoring

Monitor pipeline success, latency, record counts, schema drift, rejected records, source outages, unexpected geographic gaps and stale datasets. Alert maintainers when quality or freshness thresholds fail. Provide a data-source status view without exposing credentials or sensitive endpoints.

## 10. Human review and corrections

Provide queues for new, changed, disputed and safety-critical records. Reviewers need before/after comparison, source evidence, geometry preview, confidence, licence and rollback context. A user correction remains a report until reviewed and accepted.

## 11. Dependencies and approval

Depends on Data Foundation, Data Standards, Research and Data Sources, Network Change Intelligence, Field Survey and Evidence Studio, Security and Operations. Each connector and scheduled collection process requires a separate approved scope.
