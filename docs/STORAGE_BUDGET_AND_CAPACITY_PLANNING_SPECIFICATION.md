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
- Never delete source material, user work or uncommitted changes automatically to free space.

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
- Use spatial and temporal partitioning for large datasets.
- Generate map tiles, search indexes and routing graphs on demand or in controlled regional batches where practical.
- Retain only the intermediate outputs needed for reproducibility, audit or recovery.
- Apply cache size limits, expiry rules and user-visible cache controls.
- Keep raw source snapshots only when licence, privacy, retention and project policy permit.
- Separate authoritative geometry from display simplification and generated tiles.
- Avoid storing multiple equivalent copies across products. Shared canonical data should serve multiple products through versioned interfaces.
- Keep historical versions only to the level justified by legal, editorial, analytical and recovery needs.
- Track storage growth by dataset, region, version, product and environment.

## 7. Repository and version-control policy

Git repositories must contain source code, specifications, small test fixtures and lightweight metadata. Large data assets must use a separately approved storage mechanism.

Do not put national map extracts, imagery collections, generated tiles, routing graphs, database dumps, build outputs, caches or routine backups into ordinary Git history. Git LFS is not an automatic solution: assess repository limits, bandwidth, retention, access and long-term cost before approval.

Every external dataset must have a manifest recording source, licence, version/date, geographic extent, checksum, size, processing recipe and storage location. Store the manifest in version control when it contains no secrets or restricted information.

## 8. Low-budget development policy

The project must remain viable without purchasing a new SSD or other storage hardware.

Prioritise:
1. Code, documentation, tests and synthetic fixtures.
2. Small representative extracts for the feature currently being developed.
3. One-region or one-island datasets for geographic validation.
4. Reproducible scripts that can rebuild derived outputs when required.
5. Remote or shared capacity only for tasks that cannot reasonably run locally and only after cost and access review.
6. National bulk processing after the data model, pipeline and storage requirements have been benchmarked.

Use existing available storage first. Clean only reproducible build caches and temporary files after confirming they are safe to remove. An external HDD may be considered later for cold archives if suitable and affordable; it is not a substitute for a tested independent backup. No purchase is required by this specification.

## 9. Regional-first development and storage strategy

The **Área Metropolitana de Lisboa (AML)** is the first target for a fully completed CMR region. It is the initial end-to-end regional benchmark before geographic expansion to the rest of Portugal.

Use the current official AML boundary and administrative membership. The AML currently comprises 18 municipalities and 118 parishes, split between Grande Lisboa and the Península de Setúbal. The official municipality list and boundary reference are maintained by the [Área Metropolitana de Lisboa](https://www.aml.pt/municipios/). Record the boundary dataset, version, licence and effective date used by CMR.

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
3. Measure import expansion in PostgreSQL/PostGIS.
4. Measure routing graph, search index and tile generation sizes.
5. Measure peak temporary disk use during full and incremental updates.
6. Measure offline package sizes by region and selected content.
7. Measure historical-version and backup growth under a proposed retention policy.
8. Repeat on the supported low-end development profile.
9. Publish methodology, date, dataset versions and results.
10. Revise this specification using measured values.

A national estimate must not be extrapolated from one dense urban area alone. Include rural areas, islands, coastlines and mountainous terrain.

## 12. Procurement and spending gates

No hardware purchase, cloud storage subscription, paid dataset, hosting commitment or provider integration is authorised by this specification.

A future proposal must include:
- The measured capacity shortfall and why selective local work is insufficient.
- Required performance and reliability characteristics.
- Purchase and recurring costs, including backup and replacement costs.
- Free, existing-hardware, lower-cost and open-source alternatives.
- Data portability and exit plan.
- Security, privacy, licence and operational ownership.
- Approval from the project owner before any spending or account commitment.

## 13. Dependencies

This specification complements:
- [Performance and Resource Management](PERFORMANCE_AND_RESOURCE_MANAGEMENT_SPECIFICATION.md)
- [Offline and Resilience](OFFLINE_AND_RESILIENCE_SPECIFICATION.md)
- [Data Foundation](CMR_DATA_FOUNDATION_SPECIFICATION.md)
- [Data Ingestion and Lifecycle](DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md)
- [Operations and Service Reliability](OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md)
- [Operational Cost and Sustainability](OPERATIONAL_COST_AND_SUSTAINABILITY_SPECIFICATION.md)

The documents remain authoritative for their respective domains. This specification owns storage capacity estimation, allocation, efficiency, monitoring and procurement gates.
