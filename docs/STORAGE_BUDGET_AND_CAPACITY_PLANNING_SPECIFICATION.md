# Storage Budget and Capacity Planning Specification

**Status: Planning specification.** All figures are provisional capacity estimates, not measured dataset sizes, procurement instructions or spending authorisations. No new hardware, paid storage, hosting contract or data acquisition is required or authorised by this document.

## 1. Purpose

Define how CMR estimates, allocates, controls and expands storage across development machines, data-processing environments, production services, backups and user offline downloads.

Storage must scale with verified requirements. CMR must remain developable on constrained hardware and must not require the project owner or contributors to purchase additional SSD capacity before it is demonstrably necessary.

## 2. Units and estimation rules

Use decimal GB and TB for capacity planning unless a platform reports binary GiB or TiB. State the unit in every measurement.

Keep these quantities separate:
- Source size: downloaded or received source datasets in their original form.
- Working size: temporary extraction, conversion, validation and processing files.
- Canonical size: accepted records and authoritative geometries in databases.
- Derived size: routing graphs, search indexes, vector/raster tiles, previews and other generated outputs.
- Archive size: retained historical versions and source snapshots where permitted.
- Backup size: independently restorable copies, including required metadata and configuration.
- User package size: data selected for a device's offline use.

Never estimate total storage by adding overlapping copies without identifying whether they are retained simultaneously. Measure compression ratios and temporary peak usage on representative samples. Record dataset version, geographic scope, resolution, licence, processing method and measurement date.

## 3. Provisional Portugal-wide capacity model

The following ranges are initial planning envelopes for mainland Portugal, the Azores, Madeira and Porto Santo. They are not validated measurements and must not be interpreted as a commitment to collect every listed dataset.

| Storage category | Initial planning range |
| --- | ---: |
| Road, junction, sign and transport network data | 5–20 GB |
| Buildings, addresses, places and public services | 5–20 GB |
| Terrain, elevation and environmental data | 10–40 GB |
| Public transport and mobility datasets | 2–10 GB |
| Wiki content, historical records and media | 5–30 GB |
| Historical map and infrastructure material | 10–50 GB |
| Search indexes, routing graphs and processed datasets | 10–40 GB |
| Audio and language resources | 2–10 GB |
| **Indicative combined working dataset** | **49–220 GB** |

The combined range is a rough envelope. Category ranges may overlap, and some material may be generated from other categories. Do not use the sum as a procurement figure.

High-resolution imagery, repeated historical snapshots, extensive raster coverage, backups and parallel processing environments may increase retained capacity substantially. A broader long-term archive could reach 0.5–2 TB or more, depending on scope, retention and licensing. This is a scenario for capacity planning, not a target that must be reached.

## 4. Storage environments and capacity tiers

### 4.1 Contributor and development machine

The development workflow must support selective regional work. Contributors must not need a complete national dataset to work on an isolated feature or region.

Provisional guidance:
- Keep the source repository and active code checkout small. Do not commit generated national datasets, raw imagery, database dumps or build caches to Git.
- Aim to keep at least 20–30 GB of free working space where practical for the application, dependencies, tests and a limited regional data sample. This is a planning recommendation, not a hard minimum or a requirement to buy hardware.
- Keep only the current task's sample datasets and generated outputs locally.
- Allow temporary processing to be paused, moved or cleaned safely.
- Provide documented setup profiles for code-only work, small sample data, one-region work and full data engineering.
- Detect low disk space before downloads, extraction, database imports and tile generation. Estimate peak temporary space before starting.
- Never delete source material, user work or uncommitted changes automatically.

### 4.2 Shared development and data-processing storage

Use shared or remote processing only when a task exceeds local capacity or benefits materially from centralised data. Keep raw, intermediate and accepted outputs in separate lifecycle areas.

A possible owner-managed residential NAS is covered by the [Home NAS, Remote Administration and Community Hosting Plan](development/HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md). It remains a conditional proposal, not an available service or an approved production environment. Its capacity, remote access, security, backups, household suitability and community isolation must pass separate review before use.

Do not create permanent duplicate copies of every intermediate stage. Use reproducible pipelines, temporary workspaces and explicit retention policies. Shared storage must have access control, cost visibility, integrity checks and a documented owner.

### 4.3 Production storage

Production capacity must be sized from measured traffic, dataset footprint, update frequency, retention, availability requirements and recovery objectives.

An initial 500 GB allocation may be evaluated as a first production planning scenario. A 1 TB allocation offers additional headroom. Neither is a procurement recommendation until representative load and storage tests establish the requirement.

Separate database storage, object/media storage, generated tiles, logs, backups and temporary processing where this improves cost control, recovery or lifecycle management. Do not place all storage in one expensive high-performance tier when lower-cost storage is suitable for infrequently accessed archives.

### 4.4 Backup and archive storage

Backups must be independent of the primary failure domain. A second folder or partition on the same physical drive is not an independent backup.

Set backup frequency, retention, encryption, access controls, off-site location, restore time and restore point objectives according to data criticality. Test restoration. Preserve source provenance and dataset manifests with backups.

The often-used 2–3x capacity allowance is only a rough scenario. Calculate actual backup needs from retained full and incremental copies, compression, database write volume and retention. Avoid blindly tripling every estimate.

## 5. User offline packages

Offline packages must be selectable by region and content category. Users must see package size estimates before downloading and be able to remove packages without losing saved personal content.

Provisional package targets for benchmarking:
- Basic Portugal map coverage: 2–5 GB.
- Maps plus offline navigation: 5–12 GB.
- Broad Portugal offline package: 15–30 GB.
- Extended package with selected imagery and historical content: 30–60 GB.

These are product planning targets, not measured sizes. The full national package must never be mandatory. Users should be able to download only a municipality, island, region or travel corridor where technically supported.

Packages must declare geographic extent, included layers, modes, dataset version, capture/publication dates, licence, size, expiry or refresh guidance and unavailable offline functions. Use resumable, integrity-checked downloads and incremental updates. Show the additional free space required for an update, including temporary staging.

## 6. Storage efficiency requirements

- Prefer incremental updates and content-addressed deduplication where appropriate.
- Compress transfer and archival formats without degrading authoritative source data.
- Retain only the intermediate outputs needed for reproducibility, audit or recovery.
- Use explicit retention periods for logs, caches, temporary data and historical snapshots.
- Separate high-churn working storage from stable canonical datasets.
- Track storage growth and forecast exhaustion before capacity becomes critical.
- Make dataset deletion and replacement auditable and reversible where practical.

## 7. Repository and data separation

Git repositories must contain source code, specifications, small test fixtures and lightweight metadata. Large data assets must use a separately approved storage mechanism.

Every external dataset must have a manifest recording source, licence, version/date, geographic extent, checksum, size, processing recipe and storage location. Store the manifest in version control when it contains no secrets or restricted information.

The project must remain viable without purchasing a new SSD or other storage hardware.

## 8. Capacity acquisition and approval

Use existing available storage first. Clean only reproducible build caches and temporary files after confirming they are safe to remove. An external HDD may be considered later for cold archives if suitable and affordable; it is not a substitute for a tested independent backup. No purchase is required by this specification.

## 9. Regional-first development and storage strategy

The **Área Metropolitana de Lisboa (AML)** is the first target for a fully completed CMR region. It is the initial end-to-end regional benchmark before geographic expansion to the rest of Portugal.

Use the current official AML boundary and administrative membership. The AML comprises 18 municipalities. The parish count and membership must be calculated from the selected authoritative boundary release before being used as a coverage denominator. The often-cited 118-parish count remains provisional until verified. The official municipality list and boundary reference are maintained by the [Área Metropolitana de Lisboa](https://www.aml.pt/municipios/). Record the boundary dataset, version, licence and effective date used by CMR.

Regional-first storage rules:
- Process and retain only the AML datasets required for the current approved workstream.
- Partition source, canonical and derived data by region and dataset version where technically appropriate.
- Build repeatable regional ingestion, validation, tile, search, routing and offline-package pipelines before national bulk processing.
- Include both banks of the Tagus and all 18 municipalities in AML-wide coverage tests. Do not equate central Lisbon coverage with AML completion.
- Preserve cross-boundary connections to adjacent regions where needed for correct transport and routing, without silently expanding the AML completion boundary.
- Measure raw, compressed, imported, indexed, tiled, routed, temporary and offline-package sizes separately.
- Use AML results to calibrate estimates for dense urban, suburban, rural, coastal and protected-area contexts. Do not extrapolate AML storage ratios directly to all Portugal.
- Keep the region's product readiness explicit. Wiki, Maps, Navigation and What If? may reach different readiness states. A regional completion claim requires the relevant agreed acceptance criteria for every included product and data domain; unsupported navigation coverage must remain clearly unavailable.

AML is the first completion priority, not an instruction to collect every possible dataset or to bypass source licensing, quality, privacy, safety, spending or owner-approval gates. No data acquisition, paid service, hardware purchase or implementation is authorised by this prioritisation alone.

## 10. Capacity monitoring and thresholds

Record total capacity, free capacity, growth rate, largest datasets, temporary peak usage, cache size, backup footprint and forecast time to exhaustion.

Define configurable alerts based on remaining capacity and forecast growth. Before a large job, calculate:
- Expected final output size.
- Temporary extraction and conversion space.
- Database/index expansion.
- Update staging space.
- Safety margin and rollback requirements.

Block or pause jobs safely when capacity is insufficient. Do not leave partially published datasets visible as complete. Provide cleanup guidance that distinguishes disposable caches from source data, accepted datasets, audit records and backups.

## 11. Benchmark and validation plan

Before committing to hardware or hosting capacity:
1. Select representative urban, rural, island and cross-region samples.
2. Record compressed and uncompressed source sizes.
3. Measure canonical database size and index overhead.
4. Measure derived tile, search and routing output sizes.
5. Measure peak temporary processing usage.
6. Measure backup and restore footprint.
7. Estimate growth from update cadence and retention.
8. Record CPU, memory, storage throughput and processing duration.
9. Compare local and remote execution only where remote use is approved.
10. Publish a capacity report with assumptions and uncertainty.

Do not use a single dataset or a single urban area as a national storage multiplier. Capacity forecasts must account for source variation, geometry detail, resolution, retention, licensing, derived products and backup policy.

## 12. Storage ownership and lifecycle

Every storage location must have:
- A named owner and administrative contact.
- A documented purpose and permitted data classification.
- Access-control and authentication policy.
- Capacity quota and alert thresholds.
- Retention, deletion and recovery policy.
- Backup and restore responsibilities.
- Cost and power visibility where applicable.

Storage must not be shared with external users until access separation, privacy, legal, operational and recovery requirements have been reviewed and explicitly approved.

## 13. Approval boundaries

This specification defines planning and validation requirements. It does not authorise:
- Purchase of hardware or storage media.
- Paid hosting, cloud subscriptions or datasets.
- Bulk data acquisition or redistribution.
- Uploading private, restricted or personal data to external providers.
- Public hosting or third-party access.
- Production deployment or release.

Each requires separate explicit approval.

## Related specifications
- [Operations and Service Reliability](OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md)
- [Security, Privacy and Account Governance](SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md)
- [Operational Cost and Sustainability](OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md)

The documents remain authoritative for their respective domains. This specification owns storage capacity estimation, allocation, efficiency, monitoring and procurement gates.
