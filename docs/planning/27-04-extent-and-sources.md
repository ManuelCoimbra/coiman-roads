# Milestone 27-04: Test Area, Sources and Map Deferral

**Status:** Approved by the project owner on 1 January 2027, with all four recommendations. Milestone 27-04 is closed. See DEC-020 in the [decision log](decision-log.md).

**Updated:** S15 is added. Five sources now have confirmed rights, and S15 is used instead of S12. See DEC-022 and the [source evaluations](27-05-source-evaluations.md), which are newer than the source facts below.

**Tasks:** CMR-0031, CMR-0032 and CMR-0040 in the [27-04 task list](milestones/2027-H1-parents-01.md#parent-27-04), as documentation only. This is work item W12 in the [work breakdown](27-01-work-breakdown-and-capacity.md).

**Prepared:** 1 January 2027 by Claude Code, only from audits already in this repository. No website was opened and no data was downloaded. The source facts were recorded on 29 and 30 December 2026 and were not checked again.

## 1. Result

- **Test area:** the municipality of Oeiras, for the first Wiki work (Q1).
- **Sources:** 14 are listed. For eight of them, the audits record the open licence CC BY 4.0. None has confirmed rights yet, so blocker BL1 stays open.
- **New finding:** the best candidates for Wiki articles are national sources. Assumption A7 counted open licences only in the four category registers, which cover local amenities such as playgrounds and trees.
- **Map release:** deferred (Q3).

## 2. Test area, version 1 (CMR-0031)

The [coverage plan](../PORTUGAL_COVERAGE_PLAN.md) makes the Lisbon metropolitan area (AML) the first region. The [pilot scope in 27-11](milestones/2027-Jan-Apr.md) must be chosen for source quality and manageable review effort. One municipality keeps the review small.

| Option | For | Against |
|---|---|---|
| **1. Oeiras** | The audits record open licences for many subjects, including railway stations and street names. It is the only one of the three with a recorded open licence for stations. | Many records lack a download link, dates or an update frequency. |
| **2. Lisboa** | Several records are declared CC0, the most open licence. | The recorded datasets are mostly amenities. As the capital, it probably needs the most review work. |
| **3. Cascais** | It has the clearest licence evidence for single datasets. | Those datasets cover fountains, sport, health and defibrillators, not roads or stations. |

**Recommendation: 1.** The evidence is in the [Oeiras findings](../data/portugal/aml-priority-c-oeiras-datasets-and-sources.md), the [Priority A audit](../data/portugal/aml-priority-a-dataset-audit.md) and the [readiness backlog](../data/portugal/aml-cross-category-source-readiness-backlog.md).

Nobody has checked yet whether Oeiras has a good example of every type of article. 27-11 must check this, and can choose another area if it does not.

| Item | Extent |
|---|---|
| Boundary | The official boundary of the municipality. The edition is recorded when it is first used. |
| Things that cross the boundary | Included if any part is inside. The article may describe the whole road, line or bridge. |
| Types of things | Roads, bridges and tunnels, railway lines, stations, towns, administrative areas, and things from the past |
| Time | Present and past, always with dates |
| Scale | None. The first work has no map of a real place, unless PB7 decides otherwise. |
| Number of articles | Set in 27-11 |

**Excluded:** other municipalities, maps and shapes, routing, timetables, fares, live information, unbuilt projects, individual buildings and addresses, and any personal or health data.

This is a test area. It promises no coverage and does not replace the approval of the pilot scope in 27-11.

## 3. Sources from existing audits (CMR-0032)

"Licence recorded" is what the audit saw on a catalogue page. It is not a confirmed right to use the data. "Updated" is the date of the catalogue record, not the date when somebody checked the facts.

### National and regional sources

| ID | Source | What it covers | Licence recorded | Updated | Scale or accuracy | Main gap |
|---|---|---|---|---|---|---|
| S1 | Administrative boundaries (CAOP), DGT | Municipalities and parishes | DGT states CC BY 4.0 for its open-data downloads. This dataset was not checked. | Not recorded | Not recorded | Exact licence, edition and islands |
| S2 | [Resident population, Census 2021](https://dados.gov.pt/pt/datasets/populacao-residente-n-o-104), INE | Population by area, for 2021 | CC BY 4.0 | Not recorded | Totals by area, no shapes | Which areas and fields it includes |
| S3 | [National road network](https://dados.gov.pt/pt/datasets/rede-rodoviaria-nacional/), Infraestruturas de Portugal | National roads, including concessions. No municipal streets. | CC BY 4.0 | 15 April 2026 | Not recorded | Update frequency and accuracy |
| S4 | [National railway network](https://dados.gov.pt/pt/datasets/rede-ferroviaria-nacional/), Infraestruturas de Portugal | Railway lines in operation. No timetables. | CC BY 4.0 | 15 April 2026 | Not recorded | Whether stations are included. Closed lines need another source. |
| S5 | [Transport networks](https://dados.gov.pt/pt/datasets/redes-de-transporte-de-portugal-continental-1-200-000), DGT | Mainland roads, railways, airports and sea transport | CC BY 4.0 | 3 December 2026 | 1:200 000, for overview only | Too general for details |
| S6 | [National address base](https://dados.gov.pt/en/datasets/base-nacional-de-moradas), INE | Mainland addresses | CC BY 4.0 | 8 January 2025 | Not recorded | Download links and islands |
| S7 | [Building base](https://dados.gov.pt/pt/datasets/base-geografica-de-edificios/), INE | Buildings | **None recorded** | Not recorded | Not recorded | Licence, files and coverage. The audit says not to use it yet. |
| S8 | [Bus stops](https://dados.gov.pt/pt/datasets/stops), TML | Carris Metropolitana stops in the 18 AML municipalities | CC BY 4.0 | 23 November 2026 | Not recorded | Bus stops only. Each version has its own validity dates. |
| S9 | [Cultural Heritage Geoportal](https://www.patrimoniocultural.gov.pt/geoportal-do-patrimonio-cultural/) | Protected heritage, mainly on the mainland | **None for reuse** | Said to be updated daily | Not recorded | Permission to reuse text, pictures and shapes |
| S10 | [Digitarq](https://digitarq.arquivos.pt/en) and other archives | Historical documents, maps and photographs | **Not recorded** | Does not apply | Does not apply | Rights must be checked for each item |
| S11 | [Road network statute](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2015-105652086), Diário da República | Legal rules for the road network | **Not recorded** | Not recorded | Does not apply | Reuse terms, and the version that applies |
| S15 | [Stations and halts](https://dados.gov.pt/pt/datasets/estacoes-e-apeadeiros), Infraestruturas de Portugal | Places of stations and halts in Portugal. Added by DEC-022. | CC BY 4.0 | 15 April 2026 | Not recorded | Date of the facts, and completeness |

### Oeiras sources

| ID | Source | What it covers | Licence recorded | Updated | Scale or accuracy | Main gap |
|---|---|---|---|---|---|---|
| S12 | [CP stations](https://dados.gov.pt/pt/datasets/mobilidade-estacoes-da-cp) | Station locations on the Cascais and Sintra lines | CC BY 4.0 | Not recorded | Not recorded | Service address, dates and station codes |
| S13 | [Street names and building numbers](https://dados.gov.pt/pt/datasets/lugares-estatisticos-toponimia-e-n-s-de-policia) | Street names and numbers | CC BY 4.0 | Not recorded | Based on 2016 mapping | Current names and accuracy |
| S14 | [Topographic mapping 2016](https://dados.gov.pt/pt/datasets/cartografia-topografica-2016-altimetria-e-planimetria) | Detailed mapping | Creative Commons with share-alike. The version is not recorded. | 2016 edition | 1:2 000 | Share-alike terms, which could apply to CMR data made from it |

The details stay in their own audits: [transport](../data/portugal/portugal-transport-networks-and-public-transport.md), [territory](../data/portugal/territorial-services-and-economy.md), [culture](../data/portugal/portugal-postal-public-amenities-and-culture.md), [first candidates](../data/portugal/portugal-initial-candidate-source-register.md), [road rules](../data/portugal/portugal-environmental-exposure-and-roadside-assets.md), [research methods](../RESEARCH_METHODS_AND_EVIDENCE_SPECIFICATION.md) and Oeiras, linked above. If they differ from this table, the audits are right.

### What is missing

- **Official place names:** the audits name no national source for them, only the need to use one.
- **History of roads, bridges and stations:** only archives and the heritage portal are listed. None has confirmed reuse rights. A fact can still be cited from a source that may not be copied, but text and pictures cannot be reused.
- **Bridges and tunnels:** the audits name only toll pages from one bridge operator and an old municipal map of Sintra. No reusable source is recorded.
- **Accuracy:** it is recorded for almost no source. This matters for maps, not for the first articles.
- **OpenStreetMap:** no audit assesses it. Its licence has share-alike conditions, so it needs its own review before any use.
- **Two lists of readiness states:** the [source register](../data/portugal/source-register-and-coverage.md), section 5, and the [AML inventory](../data/portugal/aml-municipal-source-inventory.md), section 7, use different words. W13 should use the AML list, which has clear steps from "discovery" to "validated".

## 4. Sources to evaluate first in W14

W14 reads published web pages only. It checks exact terms and downloads nothing.

| Order | Source | Why |
|---|---|---|
| 1 | S2, population | Numbers without shapes. It fits town articles and needs no map, so it may also suit the import test in 27-15. |
| 2 | S1, boundaries | Every article names its municipality (DG8). |
| 3 | S4, railways | The licence and a recent date are recorded. |
| 4 | S3, roads | The same reasons as S4 |
| 5 | S12, Oeiras stations | Small, and inside the test area |

S3, S4 and S12 hold shapes. Checking their terms needs no Maps approval, but showing them on a map would.

## 5. Map release decision (CMR-0040)

| Question | Answer now |
|---|---|
| Is there a map to release? | No. There is no map prototype, pipeline or approved map data. |
| Is Maps work approved? | No. It needs its own approval at the gate in 27-32. |
| Can quality, freshness or accessibility be assessed? | No. There is nothing to test. |

**Recommendation: defer.** Look again with the map test area in 27-26, and decide at the Maps gate in 27-32. The six map and data tasks deferred in DEC-009 (CMR-0033 and CMR-0035 to CMR-0039) stay deferred.

## 6. Decisions by the project owner

The owner accepted every recommendation on 1 January 2027 (DEC-020).

| ID | Question | Options | Recommendation |
|---|---|---|---|
| Q1 | Which test area? | Oeiras, Lisboa or Cascais | Oeiras, with the extent in section 2 |
| Q2 | Evaluate the five sources in section 4 first? | Yes, or choose others | Yes |
| Q3 | Defer the map release? | Defer, or prepare one now | Defer to 27-26 and 27-32 |
| Q4 | Close 27-04? | Close, or keep it open | Close. The gap list is approved (DEC-019), and this document completes the rest. |

27-05 is already approved as documentation only (DEC-018). These answers approve no download, real data, provider contact, map, implementation or release.

## 7. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0031 | A versioned extent and feature-scope file is reviewed | Approved, section 2 |
| CMR-0032 | Source records include licence, positional accuracy, update frequency and coverage | Approved, section 3. Missing facts are marked "Not recorded". Update frequency is rarely recorded. W13 and W14 fill the gaps for the strongest candidates. |
| CMR-0040 | A map-readiness report supports a bounded go or defer decision | Approved, section 5: deferred |
