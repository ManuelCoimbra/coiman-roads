# Finding Review Batch: AML Play and Recreation Register, 1 January 2027

**Status:** Owner review completed on 1 January 2027. The project owner confirmed all 58 reported findings and accepted 7 missed findings. Claude Code drafted the dispositions.
**Template:** [Manual calibration observation template](CLAUDE_CODE_CALIBRATION_OBSERVATION_TEMPLATE.md), section 2.
**Scope:** Every warning produced for one register. No toolkit, register or test was changed.

## 1. Review batch

- Review batch ID: FQ-2027-01-01-01
- Date (local): 2027-01-01
- Toolkit and command: Research and Evidence 0.1.0, `python -m cmr_audit research validate --profile aml --register data/research/aml-play-recreation-register.json --format json`
- Repository commit: `584d7c88c718c398fbccc5f798f02419924482f4`
- Task category: audit toolkit calibration
- Input class: project artefact merged to `main`. The owner should confirm that it counts as an approved project artefact.
- Number of findings reviewed: 58 reported, from 22 source records (0 errors, 58 warnings). The 7 missed findings below are additional.
- Confirmed findings: 58, all owner-confirmed (26 through decision D1, 32 after the owner read the rows)
- False positives: 0
- Duplicate or redundant findings: 0. Warnings on the same source concern different fields.
- Independently identified missed findings: 7, accepted through decision D2 (4 resource identifiers, 3 licence references). One further candidate was not counted. See section 4.
- Findings not assessable: 0
- Review method: each reported condition was re-tested against the register fields, then compared with the [toolkit contract](RESEARCH_AUDIT_TOOLKIT.md) and existing repository audits. No external source was opened.
- Draft prepared by: Claude Code (`claude-opus-5-6`)
- Reviewer: CMR project owner, 2027-01-01. 26 findings confirmed as a group through decision D1, 32 confirmed together after reading, and 7 missed findings accepted through decision D2.

## 2. How to read the dispositions

**Confirmed** means that the reported condition is true and the contract requires a warning for it. It does not mean that the source is defective or that the warning is equally useful in every case. The Gap column separates the two situations:

| Gap | Meaning | Count |
|---|---|---:|
| E | Evidence gap. Closing it needs public metadata or terms that the repository does not hold. | 32 |
| L | Recording gap. The source is a page, directory or PDF with no claimed dataset or geometry. A local register edit could state that the field does not apply. | 26 |

The L group is the main judgement in this batch. The contract exempts non-geospatial documents and directories from feature dates only, not from resource identifiers or CRS values. The emergency and safety register already records an explicit not-applicable CRS for 29 non-geospatial sources, which clears the warning. On that basis the L findings are confirmed recording gaps, not false positives. The owner accepted this reading in decision D1.

| Options for decision D1 | Confirmed | False positive |
|---|---:|---:|
| Keep the current contract (owner decision) | 58 | 0 |
| Exempt non-geospatial documents and directories (not chosen) | 32 | 26 |

All 58 findings share the rule code `research.metadata.incomplete`. The ID column gives the last four digits of `research-metadata-warning-NNNN`. Those numbers are positional and change when earlier records change, so use the source ID with the warning type as the lasting reference.

## 3. Individual findings

Reported severity is warning for every finding. Follow-up status is not started for every finding, and no issue or test has been created.

### 3.1 Reuse rights unknown (18)

- Expected behaviour: A source whose licence status is unknown or restricted produces a warning.
- Observed behaviour: The status is unknown in every listed record. The warning is accurate.
- Follow-up: Check published reuse terms only. No provider contact.

| ID | Source | Proposed disposition | Gap | Rationale | Owner review |
|---|---|---|---|---|---|
| 0001 | `alcochete-valbom` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0004 | `almada-parks` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0007 | `amadora-parks` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0010 | `barreiro-city-park` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0015 | `lisboa-fitness` | confirmed | E | State is unknown. Rights for other Lisboa datasets must not be assumed to apply here. | confirmed |
| 0018 | `loures-equipment-gis` | confirmed | E | State is unknown. The [Priority A audit](../data/portugal/aml-priority-a-dataset-audit.md) found no licence in the inspected municipal service. | confirmed |
| 0020 | `mafra-sports-park` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0023 | `moita-playgrounds` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0026 | `moita-park-guide` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0029 | `montijo-playgrounds` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0032 | `odivelas-sports-charter` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0039 | `palmela-infobase` | confirmed | E | State is unknown. The [category audit](../data/portugal/aml-play-recreation-category-audit.md) records that reuse terms are not established. | confirmed |
| 0042 | `seixal-recreation-gis` | confirmed | E | State is unknown. The [Priority A audit](../data/portugal/aml-priority-a-dataset-audit.md) found no licence in the service metadata. | confirmed |
| 0044 | `seixal-parks` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0047 | `sesimbra-augusto-polvora` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0050 | `setubal-sports` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0053 | `sintra-playgrounds` | confirmed | E | State is unknown. No reuse terms for this source are recorded in the repository. | confirmed |
| 0056 | `vfx-recreation-inventory` | confirmed | E | State is unknown. The [category audit](../data/portugal/aml-play-recreation-category-audit.md) records that public sharing and licence are not established. | confirmed |

### 3.2 Exact resource or layer identifier missing (15)

- Expected behaviour: A record without a resource identifier produces a warning.
- Observed behaviour: The identifier field is empty in every listed record. The warning is accurate.
- Follow-up: E: identify the exact record or layer from public metadata. L: record an explicit not-applicable value. This register edit needs separate approval.

| ID | Source | Proposed disposition | Gap | Rationale | Owner review |
|---|---|---|---|---|---|
| 0002 | `alcochete-valbom` | confirmed | L | Web page; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0005 | `almada-parks` | confirmed | L | Web directory; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0008 | `amadora-parks` | confirmed | L | Web directory; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0011 | `barreiro-city-park` | confirmed | L | Web page; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0016 | `lisboa-fitness` | confirmed | E | Field empty although the record concerns a listed dataset. The URL is a generic catalogue address. | confirmed |
| 0021 | `mafra-sports-park` | confirmed | L | Web directory; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0024 | `moita-playgrounds` | confirmed | L | Web page; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0027 | `moita-park-guide` | confirmed | L | PDF document; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0030 | `montijo-playgrounds` | confirmed | L | PDF document; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0033 | `odivelas-sports-charter` | confirmed | L | PDF document; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0045 | `seixal-parks` | confirmed | L | Web directory; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0048 | `sesimbra-augusto-polvora` | confirmed | L | Web page; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0051 | `setubal-sports` | confirmed | L | Web directory; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0054 | `sintra-playgrounds` | confirmed | L | Web page; field empty. No dataset or layer is claimed, so there is none to identify. | confirmed (D1) |
| 0057 | `vfx-recreation-inventory` | confirmed | E | Field empty. The record concerns GIS inventories whose layer IDs are not established. | confirmed |

### 3.3 CRS missing or not applicable (18)

- Expected behaviour: A record without a CRS value produces a warning.
- Observed behaviour: The CRS field is empty in every listed record. The warning is accurate.
- Follow-up: E: confirm the CRS from resource metadata. L: record an explicit not-applicable value. This register edit needs separate approval.

| ID | Source | Proposed disposition | Gap | Rationale | Owner review |
|---|---|---|---|---|---|
| 0003 | `alcochete-valbom` | confirmed | L | Web page; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0006 | `almada-parks` | confirmed | L | Web directory; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0009 | `amadora-parks` | confirmed | L | Web directory; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0012 | `barreiro-city-park` | confirmed | L | Web page; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0017 | `lisboa-fitness` | confirmed | E | Field empty. The record concerns a GeoJSON dataset whose CRS was not verified. | confirmed |
| 0022 | `mafra-sports-park` | confirmed | L | Web directory; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0025 | `moita-playgrounds` | confirmed | L | Web page; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0028 | `moita-park-guide` | confirmed | L | PDF document; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0031 | `montijo-playgrounds` | confirmed | L | PDF document; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0034 | `odivelas-sports-charter` | confirmed | L | PDF document; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0036 | `oeiras-recreation` | confirmed | E | Field empty. Spatial dataset record with no listed distribution from which to confirm a CRS. | confirmed |
| 0038 | `oeiras-play-equipment` | confirmed | E | Field empty. Spatial dataset record with no listed distribution from which to confirm a CRS. | confirmed |
| 0041 | `palmela-infobase` | confirmed | E | Field empty. EPSG:3763 is recorded for other Palmela services, not for this one. Do not transfer it. | confirmed |
| 0046 | `seixal-parks` | confirmed | L | Web directory; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0049 | `sesimbra-augusto-polvora` | confirmed | L | Web page; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0052 | `setubal-sports` | confirmed | L | Web directory; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0055 | `sintra-playgrounds` | confirmed | L | Web page; field empty. No geometry is claimed, and not-applicable is not recorded. | confirmed (D1) |
| 0058 | `vfx-recreation-inventory` | confirmed | E | Field empty. The record concerns GIS inventories whose CRS is not established. | confirmed |

### 3.4 Feature date unknown (7)

- Expected behaviour: A dataset or service record without a feature start or end date produces a warning.
- Observed behaviour: Both feature-date fields are empty in every listed record. The warning is accurate.
- Follow-up: Inspect published metadata for a feature or survey date. Do not substitute a catalogue date.

| ID | Source | Proposed disposition | Gap | Rationale | Owner review |
|---|---|---|---|---|---|
| 0013 | `cascais-sports` | confirmed | E | No feature date. The recorded resource update is not a survey date. | confirmed |
| 0014 | `lisboa-playgrounds` | confirmed | E | No feature date. Date fields exist in the layer, but their values were not inspected. | confirmed |
| 0019 | `loures-equipment-gis` | confirmed | E | No feature date. An update field exists in the audited service, but its values were not inspected. | confirmed |
| 0035 | `oeiras-recreation` | confirmed | E | No feature date. Temporal coverage is blank; the catalogue update is a metadata date. | confirmed |
| 0037 | `oeiras-play-equipment` | confirmed | E | No feature date. Temporal coverage is blank; the catalogue update is a metadata date. | confirmed |
| 0040 | `palmela-infobase` | confirmed | E | No feature date. Only a map legend was inspected. | confirmed |
| 0043 | `seixal-recreation-gis` | confirmed | E | No feature date. None is recorded for the three recreation layers. | confirmed |

## 4. Missed findings (7)

These records produced no warning for the field shown. They were found by reading the 22 records, not by the tool.

- Expected behaviour: under decision D2, a filled identifier that is not exact, or an open licence without a full reference, should produce a warning.
- Observed behaviour: no warning. The validator tests only whether an identifier, a CRS value or an open-licence name is present.
- Rule code and severity reported: none, because nothing was reported.
- Follow-up: a validator rule change needs its own approval and tests. Status: not started. No issue or test has been created.

| Source | Field | Disposition | Rationale |
|---|---|---|---|
| `loures-equipment-gis` | Resource ID | missed finding (D2) | The value describes a service without layer IDs. The [Priority A audit](../data/portugal/aml-priority-a-dataset-audit.md) records layers 1430 (green spaces and recreation) and 1432 (sport), on a different service address from the register. Whether both addresses serve the same data is unverified. |
| `palmela-infobase` | Resource ID | missed finding (D2) | The value describes legend categories, not a layer. |
| `oeiras-recreation` | Resource ID | missed finding (D2) | The value states that distributions are missing and gives no identifier. |
| `oeiras-play-equipment` | Resource ID | missed finding (D2) | The value states that distributions are missing and gives no identifier. |
| `lisboa-playgrounds` | CRS | not counted (D2) | The value covers one layer and states that another layer's CRS is not established. The contract requires a warning only when CRS is missing. |
| `lisboa-playgrounds` | Licence | missed finding (D2) | Open licence named without a licence URL. |
| `oeiras-recreation` | Licence | missed finding (D2) | Open licence named without a licence URL. |
| `oeiras-play-equipment` | Licence | missed finding (D2) | Open licence named without a licence URL. |

One existing lead may help with `lisboa-fitness`: [Territorial services and economy](../data/portugal/territorial-services-and-economy.md) cites a national-catalogue record for Lisboa outdoor fitness equipment. Its relationship to the register entry is unverified.

## 5. Decisions for the project owner

1. **D1. Non-geospatial sources. Decided on 1 January 2027: keep the warnings.** The resource ID and CRS warnings stay in force for web pages, directories and PDFs, and the 26 L findings stand as confirmed. No toolkit change follows. The register is unchanged. Recording explicit not-applicable values in it remains a possible separate task.
2. **D2. Present but inexact values. Decided on 1 January 2027: count 7.** Inexact resource identifiers (4) and licence references without a URL (3) count as missed findings, because the contract asks for exact values in both. The partial Lisboa CRS value does not count. This decision changes this record only. It does not authorise a new validator rule or a register edit.
3. **D3. Record location. Decided on 1 January 2027: `docs/development`.** Completed review records live in this folder, and each batch gets one line in the [documentation index](../README.md). The template stays blank.

## 6. Limitations

- The register and the drafted dispositions both come from this project. Independence rests on the owner's review, and no external party reviewed the batch.
- The owner confirmed the 26 L findings as a group by deciding how the contract applies. This was not a row-by-row check of each source.
- This is one register and one batch, not a random sample. It does not support a false-positive or missed-finding rate.
- Confirmation covers the recorded metadata only. It does not verify source truth, actual licence terms, current operation or completeness.
- The section 4 records were identified while drafting and accepted by the owner as a group. They are not an exhaustive search for missed findings.
- This batch does not close Phase 7 or authorise changes to rules, registers, finding IDs or evidence codes.
