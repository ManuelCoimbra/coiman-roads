# AML Laptop-First Development and Storage Plan

**Planning period:** 1 January to 30 September 2027  
**Starting constraint:** approximately 20 GB of free space on the project owner's laptop SSD.  
**Execution environment:** local laptop development. No dedicated home server is available or assumed.  
**Repository:** https://github.com/ManuelCoimbra/coiman-roads

This guide makes the current laptop capacity a planning constraint. It does not claim that 20 GB is enough for all AML data or all CMR products. The objective is to complete useful, validated development during the first nine months without requiring a new SSD, a home server, paid cloud storage or paid infrastructure.

## 1. Capacity policy

Treat the 20 GB as the total free space currently available on the laptop, not as 20 GB reserved exclusively for CMR.

- Keep at least 5 GB free as a laptop and operating-system safety reserve.
- Set an initial maximum CMR working footprint of 15 GB, including project-specific datasets, temporary processing files, dependencies and generated outputs stored on the SSD.
- Recheck actual free space before each large operation. The 15 GB is a ceiling, not a target to fill.
- If unrelated laptop use reduces available space, reduce the CMR footprint. Never consume the 5 GB reserve to force a task through.
- Stop or defer any operation whose estimated peak disk use would breach the reserve.
- Do not assume the laptop's advertised SSD capacity equals available working capacity.

### Initial 15 GB CMR planning envelope

| Category | Provisional ceiling |
| --- | ---: |
| Raw AML source samples | 4 GB |
| Accepted regional working data | 3 GB |
| Temporary extraction and processing | 3 GB |
| Project dependencies, builds and generated test outputs | 2 GB |
| Repository checkout, fixtures and other project files | 2 GB |
| Unallocated CMR contingency | 1 GB |
| **Maximum CMR footprint** | **15 GB** |
| **Laptop free-space reserve** | **5 GB** |
| **Total initial free-space budget** | **20 GB** |

These are allocation limits for planning, not measured dataset sizes. Categories must be counted only once. For example, a temporary file moved into accepted regional storage must not be counted as two simultaneous retained copies after the temporary copy is removed. If dependencies or existing project files already occupy space, measure them and reduce other allocations.

## 2. Development environment

- Use the laptop as the primary development and validation machine.
- Do not make a dedicated home server a prerequisite.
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

## 4. Nine-month work strategy

### January 2027: establish the baseline

- Audit the repository and current documentation.
- Confirm the official AML administrative boundary source, version, licence and effective date.
- Verify the 18-municipality scope and validate parish membership against the selected authoritative boundary release. Treat the often-cited 118 parishes as provisional until verified.
- Inventory candidate data sources without bulk downloading them.
- Measure the repository, development tools and existing project footprint.
- Create small synthetic fixtures and one or more tiny representative samples only when justified.
- Establish a storage measurement log and a repeatable preflight checklist.

### February to March 2027: build the regional data foundation

- Define the AML data model and provenance manifest.
- Implement or prototype bounded ingestion using synthetic data first.
- Validate geometry, identifiers, topology and administrative relationships using small samples.
- Measure source-to-import expansion on representative extracts.
- Keep both banks of the Tagus and all 18 municipalities in the AML scope.
- Preserve cross-boundary connections for continuity without expanding the AML administrative completion boundary.

### April to May 2027: validate repeatable pipelines

- Run incremental ingestion tests on small AML samples.
- Add automated validation and reproducible test fixtures.
- Measure temporary peak space and generated outputs.
- Remove redundant intermediate copies only after confirming the accepted output and reproducibility.
- Expand samples only when the previous stage fits within the storage envelope.

### June to July 2027: regional product foundations

- Work on approved Wiki and geographic foundation tasks.
- Prepare Maps-related architecture and data validation only within the existing approval boundaries.
- Do not assume that documentation or data preparation authorises a Maps implementation.
- Benchmark selected search, map-tile or routing outputs only where their scope has been explicitly approved.
- Keep each benchmark geographically bounded and record its storage cost.

### August to September 2027: consolidate and recalibrate

- Audit AML data provenance, coverage, quality and known gaps.
- Re-run representative ingestion and validation benchmarks.
- Measure retained source, canonical, derived and temporary storage separately.
- Update the capacity estimate from measured results.
- Produce a September storage and development review.
- Decide whether local-only development remains viable for the next period. Any remote capacity, paid service or hardware proposal requires a separate owner decision.

The dates are planning windows, not guarantees of completion or release commitments. AML remains the first full regional completion target. A small sample, prototype or rendered map does not constitute regional completion.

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

No remote server, cloud bucket, paid storage, paid dataset, hosting subscription or hardware purchase is assumed in this plan.

If a task cannot fit locally:
1. Reduce the geographic extent or resolution where that preserves the task's acceptance criteria.
2. Use synthetic fixtures or a small representative sample to continue pipeline development.
3. Defer national or high-volume processing.
4. Prepare a capacity and cost proposal only if the task remains blocked.
5. Obtain explicit owner approval before creating accounts, uploading project or personal data, contacting providers, using paid services or purchasing hardware.

A remote environment must have a documented owner, access controls, licence review, cost limits, backup and data deletion policy. Do not upload personal or restricted data as a workaround for local storage limits.

## 8. Claude Code session instructions

At the start of each storage-sensitive session, Claude Code should:

- Read `CLAUDE.md`, this guide, the [storage specification](../../STORAGE_BUDGET_AND_CAPACITY_PLANNING_SPECIFICATION.md), the [Portugal coverage plan](../../PORTUGAL_COVERAGE_PLAN.md), and only the task-specific data or architecture documents.
- Confirm the repository is `https://github.com/ManuelCoimbra/coiman-roads`.
- Treat the laptop as the only available development machine unless the owner explicitly updates this constraint.
- Ask for or inspect the current free-space measurement before planning a disk-intensive operation.
- State the estimated final and peak temporary storage before starting that operation.
- Preserve at least 5 GB of free SSD space.
- Keep the total CMR footprint within the 15 GB initial envelope, adjusting downward if unrelated laptop use grows.
- Prefer synthetic data, small AML samples, incremental processing and reproducible pipelines.
- Avoid national bulk downloads and parallel large jobs.
- Never delete files or move data off-device without explicit approval.
- Report actual storage measurements and update the log after meaningful data operations.
- Stop and propose a smaller alternative if the budget or uncertainty prevents safe execution.

### Session prompt

Use the following prompt when starting a storage-sensitive CMR task:

> Work on Coiman Roads in https://github.com/ManuelCoimbra/coiman-roads. My only development machine is my laptop. I currently have approximately 20 GB of free SSD space and no dedicated home server. Follow the AML Laptop-First Development and Storage Plan. Preserve at least 5 GB of free SSD space and keep the CMR working footprint within the initial 15 GB envelope, reducing it if other laptop usage increases. Before any download, extraction, import, build or data transformation, inspect or ask me for current free space and estimate final plus peak temporary disk usage. Prefer synthetic fixtures, small AML-only samples, compressed inputs, incremental processing and reproducible pipelines. Do not download national datasets, start overlapping large jobs, delete files, move data to external services, create paid services or purchase hardware. Stop before any operation that could breach the reserve and propose a smaller approach. Keep the 18-municipality AML scope, verify the parish count against the current authoritative boundary dataset, and preserve the existing licensing, provenance, quality and approval gates. Report measured storage use and update the storage log.

## 9. Acceptance criteria for the first nine months

The laptop-first plan is working if, by the end of September 2027:

- CMR development has continued without requiring a new SSD or dedicated home server.
- The repository remains free of large geographic datasets and generated artifacts.
- The AML administrative scope and selected boundary provenance are documented and verified.
- Small, repeatable ingestion and validation workflows exist for approved sample data.
- Peak temporary storage has been measured for representative operations.
- The storage log records source, accepted, derived and temporary sizes.
- The 5 GB laptop reserve has been preserved during planned data operations.
- The next capacity decision uses measured evidence rather than the provisional Portugal-wide estimate.

These criteria assess the development process and data foundation. They do not authorise or imply completion of all AML product coverage, a public beta, paid infrastructure or any release.
