# Operational Cost and Sustainability Specification

**Status: Approved concept-stage requirements.** No spending, subscription, paid integration or hosting commitment is authorised.

## 1. Purpose

Assess whether CMR can be operated and maintained over time without hidden costs, unsustainable free tiers or reliance on unavailable contributors.

## 2. Cost categories

Estimate costs for hosting, compute, databases, storage, backups, bandwidth, map tiles, geocoding, routing, search, data licences, imagery, notifications, identity, monitoring, security, app distribution, support, legal review and maintenance.

Separate one-time development costs, recurring fixed costs, usage-based costs and contingency.

## 3. Workload model

Create low, expected and high usage scenarios. Model users, concurrent sessions, map requests, route calculations, search volume, offline downloads, dataset updates, API calls and retained data. State assumptions and sensitivity.

## 4. Provider and licence costs

For each provider, record pricing model, quotas, free-tier restrictions, overage rates, attribution, caching rights, data retention, termination terms and migration effort. A free endpoint is not assumed to be reliable, permanent or free for commercial-scale use.

## 5. Open-source and self-hosted options

Compare managed services, open-source components and self-hosting based on total cost of ownership, operational burden, security, performance, data rights and exit strategy. Include maintenance and staff time, not only licence price.

## 6. Budget controls

Require spending limits, usage alerts, quota controls, cost allocation, approval thresholds and a shutdown plan for runaway usage. Paid features must fail safely when budgets or quotas are reached.

## 7. Sustainability and ownership

Identify who maintains each service, dataset, integration and support channel. Document single-maintainer risks, succession, backups, dependency replacement and minimum maintenance capacity. Do not promise long-term availability without a credible owner and funding model.

## 8. User pricing and monetisation boundaries

Any subscription, advertising, transaction fee, donation or commercial data service requires a separate product and ethics review. Protect core public-interest information from misleading paywalls. Do not sell personal movement histories or use sensitive mobility profiles for advertising.

## 9. Decision record

Every major infrastructure or provider decision must include cost scenarios, assumptions, alternatives, lock-in, operational skills, risks and owner approval. Revisit estimates when usage or provider pricing changes.

## 10. Dependencies

Depends on Platform Architecture, Data Ingestion, Operations, Open Ecosystem, Security and Release Acceptance. This specification does not select a business model.
