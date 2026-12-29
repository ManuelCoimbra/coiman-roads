# Operations and Service Reliability Specification

**Status: Approved concept-stage requirements.** No hosting provider, service-level commitment or production operation is authorised.

## 1. Purpose

Define how future CMR services are operated, monitored, recovered and maintained. Operational targets must be based on measured needs, costs and provider capability.

## 2. Service inventory and ownership

Maintain a service catalogue identifying purpose, owner, dependencies, data classification, criticality, deployment environments, support hours, recovery requirements and external providers. Each production service requires an accountable owner and escalation path.

## 3. Availability and service objectives

Set service-level indicators and objectives for availability, latency, successful requests, route calculation, search, data freshness and recovery. Define targets separately for critical navigation functions, public Wiki content, maps, APIs and background pipelines.

Do not promise a service level before monitoring and operational capacity exist. Publish current status and known incidents when a public service is launched.

## 4. Observability

Collect structured logs, metrics and traces with correlation identifiers. Monitor application errors, resource use, queue depth, pipeline freshness, provider failures, data-quality regressions, API latency and map/routing health. Avoid logging sensitive journey content or credentials.

## 5. Incident management

Define severity, incident commander, communications, escalation, mitigation, recovery and post-incident review. Distinguish CMR service failures from external data-provider outages. User-facing status must explain which capabilities are affected and when information was last reliable.

## 6. Backup and disaster recovery

Define backup scope, frequency, encryption, access, retention, off-site strategy, restoration tests, recovery time objective and recovery point objective. Back up configuration, schemas, source metadata, audit history and essential content according to their classification and legal constraints.

A backup is not considered valid until restoration has been tested.

## 7. Deployment and change management

Use reviewed releases, staged deployment, health checks, rollback and compatibility checks. Keep data migrations reversible where feasible. Separate application release from dataset publication so a software rollback does not corrupt newer valid data.

## 8. External dependency management

Maintain a register of APIs, feeds, hosting, identity, mapping, payment and notification providers. Record contracts, quotas, rate limits, costs, data rights, failure modes, contacts and exit strategy. Provide fallback behaviour where feasible.

## 9. Capacity and continuity

Forecast storage, bandwidth, compute, map tile generation, search indexing, routing load and peak event demand. Test scaling assumptions. Define continuity plans for provider withdrawal, funding interruption, maintainer absence and critical vulnerability response.

## 10. Cost and operational sustainability

Track cost by service and capability. Include hosting, storage, bandwidth, data licences, API calls, monitoring, backups, support and compliance. Set budget alerts and approval thresholds before enabling paid usage.

## 11. Dependencies

Depends on Platform Architecture, Data Ingestion, Security, Performance and Cost Sustainability. Production operations require separate owner approval and documented funding.
