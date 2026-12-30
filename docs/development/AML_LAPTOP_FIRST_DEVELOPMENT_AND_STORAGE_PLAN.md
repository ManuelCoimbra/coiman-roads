# AML Laptop-First Development and Storage Plan

**Planning horizon:** rolling, with no fixed end date.  
**Starting constraint:** the laptop is the primary development machine. Available SSD capacity must be measured before storage-sensitive work.  
**Execution environment:** laptop-first local development. A separate NAS is under conditional evaluation for a possible July 2027 purchase; it is not assumed to be available.  
**Repository:** https://github.com/ManuelCoimbra/coiman-roads

This guide defines a capacity-aware development process. It does not assume that a provisional free-space estimate will remain accurate or that a fixed storage budget will support a predetermined period. Reassess the plan whenever the operating system, partition layout, installed applications, project footprint or workload changes.

## 1. Capacity policy

Do not treat any earlier free-space estimate or CMR footprint limit as a permanent budget. After operating-system or partition changes, measure the actual free SSD space and the current footprint of the repository, tools, dependencies and existing project data.

- Preserve at least 5 GB of free SSD space as the current minimum safety reserve. Reassess this reserve if the operating system or measured workload requires more headroom.
- Calculate the usable CMR budget from measured free space, minus the safety reserve and any capacity needed for normal operating-system and unrelated user activity.
- Do not set a fixed CMR footprint ceiling until the current machine state and representative workload have been measured.
- Recheck actual free space before each storage-intensive operation. A budget is a ceiling, not a target to fill.
- If unrelated laptop use reduces available space, reduce or defer CMR work. Never consume the reserve to force a task through.
- Stop or defer any operation whose estimated peak disk use would breach the reserve.
- Do not assume the laptop's advertised SSD capacity equals available working capacity.

### Establishing the current capacity budget

Record the following after any operating-system removal, partition resize, storage upgrade or major change to installed applications:

| Measurement | Required value |
| --- | --- |
| Total SSD capacity | GB |
| Free SSD space | GB |
| Operating system and installed applications | GB, where measurable |
| CMR repository and tools | GB |
| Existing CMR datasets and generated files | GB |
| Other user data occupying the SSD | GB, where relevant |
| Safety reserve | At least 5 GB |
| Available CMR working capacity | Calculated from the measurements above |

Do not estimate a multi-month or multi-year capacity horizon from one measurement. Recalculate the usable budget as actual storage use changes.

## 2. Development environment

- Use the currently available laptop as the primary development and validation machine. After the planned June 2027 laptop purchase, the existing laptop may become primarily dedicated to CMR.
- A NAS may be considered separately under the [Home NAS, Remote Administration and Community Hosting Plan](HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md). Do not assume it has been purchased, configured or approved for data storage.
- Keep the CMR Git repository limited to source code, specifications, small synthetic fixtures and lightweight manifests.
- Do not commit geographic extracts, imagery, database dumps, routing graphs, generated tiles, caches or build outputs.
- Keep datasets outside the repository in a clearly separated local working directory.
- Prefer small, bounded extracts for the current task. Avoid downloading national datasets.
- Use incremental imports and rebuild derived outputs only when required.
- Prefer compressed source packages and remove only verified disposable extraction copies or reproducible outputs.
- Do not run multiple large processing jobs concurrently unless their combined peak disk use has been measured.
- Record actual storage before and after each import, transformation, index build and export.

## 3. Mandatory preflight before data operations

Before downloading, extracting, importing, indexing, tiling, routing or exporting a dataset, Claude Code must:

1. Identify the exact dataset, geographic extent, version and licence.
2. Check the current available disk space on the laptop.
3. Estimate download size, extracted size, final output size and peak temporary space.
4. Identify which existing files will remain during processing.
5. Include database expansion, indexes, caches, staging and rollback copies where applicable.
6. Confirm the operation will preserve at least 5 GB of free SSD space.
7. Present the estimate before any operation that could materially consume the remaining budget.
8. Stop and request owner direction if the estimate is uncertain or the reserve cannot be preserved.

Never automatically delete source material, accepted datasets, user files, uncommitted changes or backups. Cleanup must identify exact paths, explain why each item is reproducible or disposable, and obtain approval before deletion.

## 4. Rolling development strategy

Use these stages in dependency order. They are work stages, not calendar commitments. Reassess priorities and capacity after each meaningful checkpoint.

### Stage A: establish the baseline

- Audit the repository and current documentation.
- Confirm the official AML administrative boundary source, version, licence and effective date.
- Verify the 18-municipality scope and validate parish membership against the selected authoritative boundary release. Treat the often-cited 118 parishes as provisional until verified.
- Inventory candidate data sources without bulk downloading them.
- Measure the operating system, development tools, repository and existing project footprint.
- Re-measure free SSD space after any OS or partition changes before setting a CMR working budget.
- Create small synthetic fixtures and tiny representative samples only when justified.
- Establish a storage measurement log and a repeatable preflight checklist.

### Stage B: build the regional data foundation

- Define the AML data model and provenance manifest.
- Implement or prototype bounded ingestion using synthetic data first.
- Validate geometry, identifiers, topology and administrative relationships using small samples.
- Measure source-to-import expansion on representative extracts.
- Keep both banks of the Tagus and all 18 municipalities in the AML scope.
- Preserve cross-boundary connections for continuity without expanding the AML administrative completion boundary.

### Stage C: validate repeatable pipelines

- Run incremental ingestion tests on AML samples sized to fit the measured capacity budget.
- Add automated validation and reproducible test fixtures.
- Measure temporary peak space and generated outputs.
- Remove redundant intermediate copies only after confirming the accepted output and reproducibility.
- Expand samples only when the previous stage fits within the current storage budget.

### Stage D: develop approved regional product foundations

- Work on approved Wiki and geographic foundation tasks.
- Prepare Maps-related architecture and data validation only within the existing approval boundaries.
- Do not assume that documentation or data preparation authorises a Maps implementation.
- Benchmark selected search, map-tile or routing outputs only where their scope has been explicitly approved.
- Keep each benchmark geographically bounded and record its storage cost.

### Stage E: audit and recalibrate

- Audit AML data provenance, coverage, quality and known gaps.
- Re-run representative ingestion and validation benchmarks when the pipeline or data changes materially.
- Measure retained source, canonical, derived and temporary storage separately.
- Update the capacity estimate from measured results.
- Decide the next development scope from actual capacity, dependencies, quality and project priorities. Any remote capacity, paid service or hardware proposal requires a separate owner decision.

AML remains the first full regional completion target. A small sample, prototype or rendered map does not constitute regional completion. No stage has a fixed completion date, and completing a stage does not authorise a release.

## 5. Storage measurement log

Maintain a lightweight record for every meaningful data operation:

| Field | Required record |
| --- | --- |
| Measurement date | Date and time |
| Dataset | Name and version |
| Geographic extent | AML, municipality, parish or sample bounds |
| Source and licence | Publisher, source URL and reuse conditions |
| Compressed source | GB |
| Extracted source | GB |
| Accepted/imported data | GB |
| Derived outputs | GB by type |
| Peak temporary usage | GB |
| Free SSD before and after | GB |
| Processing method | Reproducible command or pipeline version |
| Retention decision | Keep, regenerate or remove after approval |

Do not infer national capacity from one AML sample. AML is dense and varied, and its results must be supplemented with rural, coastal and cross-boundary samples before wider extrapolation.

## 6. Escalation thresholds

- **15 GB or less free on the laptop:** remeasure and keep the CMR footprint within the available budget.
- **10 GB or less free:** pause optional dataset expansion and generated-output growth. Prioritise code, documentation, tests and small fixtures.
- **7 GB or less free:** do not start large imports, builds or transformations. Review safe, approved cleanup candidates.
- **5 GB free:** hard stop for any operation that could consume additional reserved space. Preserve system operation and user data.

These are conservative operating thresholds for this laptop constraint. Recalibrate them if the operating system, installed applications or actual workload requires more headroom. Never treat a threshold as permission to delete files.

## 7. Remote and external storage

No remote server, cloud bucket, paid storage, paid dataset, hosting subscription or hardware purchase is currently available or authorised by this plan. A possible residential NAS is evaluated separately in the [Home NAS plan](HOME_NAS_REMOTE_ADMINISTRATION_AND_COMMUNITY_HOSTING_PLAN.md).

If a task cannot fit locally:
1. Reduce the geographic extent or resolution where that preserves the task's acceptance criteria.
2. Use synthetic fixtures or a small representative sample to continue pipeline development.
3. Defer national or high-volume processing.
4. Prepare a capacity and cost proposal only if the task remains blocked.
5. Obtain explicit owner approval before creating accounts, uploading project or personal data, contacting providers, using paid services or purchasing hardware.

Any remote environment must have a documented owner, access controls, licence review, cost limits, backup and data deletion policy. A residential NAS must also meet the remote administration, unattended operation and community-isolation requirements in the linked Home NAS plan. Do not upload personal or restricted data as a workaround for local storage limits.

## 8. Claude Code session instructions

At the start of each storage-sensitive session, Claude Code should:

- Read `CLAUDE.md`, this guide, the [storage specification](../../STORAGE_BUDGET_AND_CAPACITY_PLANNING_SPECIFICATION.md), the [Portugal coverage plan](../../PORTUGAL_COVERAGE_PLAN.md), and only the task-specific data or architecture documents.
- Confirm the repository is `https://github.com/ManuelCoimbra/coiman-roads`.
- Treat the laptop as the primary development machine unless the owner explicitly updates this constraint.
- Ask for or inspect the current free-space measurement before planning a disk-intensive operation, especially after OS or partition changes.
- State the estimated final and peak temporary storage before starting that operation.
- Preserve at least 5 GB of free SSD space, or a larger measured reserve if required.
- Calculate the available CMR budget from current measurements. Do not apply a fixed footprint ceiling or assume an earlier free-space estimate remains valid.
- Prefer synthetic data, small AML samples, incremental processing and reproducible pipelines.
- Avoid national bulk downloads and parallel large jobs.
- Never delete files or move data off-device without explicit approval.
- Report actual storage measurements and update the log after meaningful data operations.
- Stop and propose a smaller alternative if the budget or uncertainty prevents safe execution.

### Session prompt

Use the following prompt when starting a storage-sensitive CMR task:

> Work on Coiman Roads in https://github.com/ManuelCoimbra/coiman-roads. My laptop is the primary development machine. A residential NAS is only a conditional July 2027 proposal; do not assume it is available until the owner confirms purchase and operational acceptance. Follow the AML Laptop-First Development and Storage Plan. First inspect current free SSD space and measure the existing CMR footprint. Preserve at least 5 GB of free SSD space, or a larger reserve if measurements show it is needed. Calculate the usable CMR budget from current measurements. Do not assume the previous 20 GB free-space estimate or 15 GB CMR footprint limit is still valid. Before any download, extraction, import, build or data transformation, inspect current free space and estimate final plus peak temporary disk usage. Prefer synthetic fixtures, small AML-only samples, compressed inputs, incremental processing and reproducible pipelines. Do not download national datasets, start overlapping large jobs, delete files, move data to external services, create paid services or purchase hardware. Stop before any operation that could breach the reserve and propose a smaller approach. Keep the 18-municipality AML scope, verify the parish count against the current authoritative boundary dataset, and preserve the existing licensing, provenance, quality and approval gates. Report measured storage use and update the storage log.

## 9. Ongoing acceptance criteria

The laptop-first plan remains effective while:

- CMR development has continued without requiring a new SSD or dedicated home server.
- The repository remains free of large geographic datasets and generated artifacts.
- The AML administrative scope and selected boundary provenance are documented and verified.
- Small, repeatable ingestion and validation workflows exist for approved sample data.
- Peak temporary storage has been measured for representative operations.
- The storage log records source, accepted, derived and temporary sizes.
- The 5 GB laptop reserve has been preserved during planned data operations.
- Capacity decisions use measured evidence rather than provisional estimates.

Review these criteria whenever storage use, the operating environment, data scope or processing workload changes materially. These criteria assess the development process and data foundation. They do not authorise or imply completion of all AML product coverage, a public beta, paid infrastructure or any release.
