# Milestone 27-07: Made-up Examples

**Everything on this page is made up.** The places, sources, people, numbers and dates are not real. They only show how the rules in the [first data slice](27-07-data-slice.md) work.

**Status:** Approved by the project owner on 1 January 2027 (DEC-028).

**Prepared:** 1 January 2027 by Claude Code.

## How to read the tables

- Each row with a code such as N1 or A5 is one claim. Real claims would have a full identifier. Short codes are used here for easy reading.
- "From" and "To" say when the fact was true. "Still true" means that it has not ended. "Unknown" means that nobody knows.
- "Source" gives the source and the place in it.
- Every Verified, Provisional and Disputed claim was last checked on 7 January 2026 by "example reviewer", also an invention. The exceptions are A14, A6 and A7, which were checked again for versions 2 and 3. Unverified and Unknown claims were not checked.

## 1. Sources

| Source | Title | Kind | Published | Read by CMR | Rights |
|---|---|---|---|---|---|
| S1 | Register of Example Roads | Official record | 12 March 2025 | 3 January 2026 | Confirmed |
| S2 | Bridge Inspection Report 17 | Survey | March 2025 | 3 January 2026 | Confirmed |
| S3 | Municipal Minutes of Amostra | Archive record | 1949 to 1952 | 5 January 2026 | Cite only |
| S4 | Example Railway Network List | Official record | 1 October 2025 | 4 January 2026 | Confirmed |
| S5 | The Crossings of Amostra | Book | 1968 | 5 January 2026 | Cite only |
| S6 | Example Census Tables | Official record | 2022 | 4 January 2026 | Confirmed |
| S7 | Example Boundaries, 2025 edition | Official record | February 2025 | 4 January 2026 | Confirmed |
| S8 | Bridge Reopening Notice | News report | unknown | 21 January 2026 | Cite only |

## 2. Things

| Identifier | Type | Name shown |
|---|---|---|
| `pdfcw-r7fmf` | Administrative area | Distrito do Exemplo |
| `mxr4m-hwpm4` | Administrative area | Amostra |
| `6hyxx-t5bbq` | Administrative area | Freguesia da Prova |
| `p88yj-wdzdy` | Settlement | Vila Amostra |
| `c5qxs-kg93f` | Road | Estrada do Exemplo |
| `4bg7a-secaa` | Bridge | Ponte Velha |
| `39r7z-c5sqd` | Bridge | Ponte de São Exemplo |
| `nk9hy-0253d` | Railway line | Linha do Exemplo |
| `wbjfs-7cby5` | Station | Estação de Vila Amostra |
| `qnp13-g19bk` | Station | Apeadeiro do Fim |
| `dztqh-55t6j` | Tunnel | Túnel da Prova |

**A duplicate:** somebody once recorded the station twice. The identifier `qjb4f-26fx1` is not used again. It points to `wbjfs-7cby5` (R2).

## 3. Names and codes

| Claim | Thing | Name | Language | Kind | From | To | Evidence | Source |
|---|---|---|---|---|---|---|---|---|
| N1 | Distrito do Exemplo | Distrito do Exemplo | pt | official | unknown | still true | Verified | S7, row 1 |
| N2 | Amostra | Amostra | pt | official | unknown | still true | Verified | S7, row 4 |
| N3 | Freguesia da Prova | Freguesia da Prova | pt | official | unknown | still true | Verified | S7, row 9 |
| N4 | Vila Amostra | Vila Amostra | pt | official | unknown | still true | Verified | S6, table 2, row 4 |
| N5 | Vila Amostra | Sample Town | en | exonym | unknown | still true | Unverified | none |
| N6 | Estrada do Exemplo | Estrada do Exemplo | pt | official | 1936 | still true | Verified | S1, page 12 |
| N7 | Ponte Velha | Ponte Velha | pt | informal | unknown | unknown | Provisional | S5, page 41 |
| N8 | Ponte de São Exemplo | Ponte de São Exemplo | pt | official | 4 May 1952 | still true | Verified | S2, page 1 |
| N9 | Linha do Exemplo | Linha do Exemplo | pt | official | unknown | still true | Verified | S4, row 2 |
| N10 | Estação de Vila Amostra | Amostra-Rio | pt | historical form | 1890 | 1931 | Provisional | S5, page 77 |
| N11 | Estação de Vila Amostra | Estação de Vila Amostra | pt | official | 1931 | still true | Verified | S4, row 14 |
| N12 | Apeadeiro do Fim | Apeadeiro do Fim | pt | official | unknown | still true | Verified | S4, row 15 |
| N13 | Túnel da Prova | Túnel da Prova | pt | official | unknown | still true | Verified | S4, row 20 |

| Claim | Thing | Code | Issuer | From | To | Evidence | Source |
|---|---|---|---|---|---|---|---|
| K1 | Estrada do Exemplo | `EX 12` | Example Roads Office | 1936 | still true | Verified | S1, page 12 |
| K2 | Amostra | `0904` | Example Boundary Office | unknown | still true | Verified | S7, row 4 |
| K3 | Estação de Vila Amostra | `VAM` | Example Railways | unknown | still true | Provisional | S4, row 14 |

The station was renamed in 1931 and keeps its identifier (R3). A search for `EX12`, `ex 12` or `EX 12` finds the road, and the municipality code keeps its zero at the start (R5).

## 4. Relationships

| Claim | From thing | Relationship | To thing | From | To | Evidence | Source |
|---|---|---|---|---|---|---|---|
| L1 | Amostra | is part of | Distrito do Exemplo | unknown | still true | Verified | S7, row 4 |
| L2 | Freguesia da Prova | is part of | Amostra | unknown | still true | Verified | S7, row 9 |
| L3 | Vila Amostra | is in | Amostra | unknown | still true | Provisional | S7, row 4, with S6 |
| L4 | Estrada do Exemplo | is in | Amostra | unknown | still true | Provisional | S7, row 4, with S1 |
| L5 | Ponte Velha | is in | Amostra | unknown | unknown | Provisional | S7, row 4, with S5 |
| L6 | Ponte de São Exemplo | is in | Amostra | unknown | still true | Provisional | S7, row 4, with S2 |
| L7 | Linha do Exemplo | is in | Amostra | unknown | still true | Provisional | S7, row 4, with S4 |
| L8 | Estação de Vila Amostra | is in | Amostra | unknown | still true | Provisional | S7, row 4, with S4 |
| L9 | Apeadeiro do Fim | is in | Amostra | unknown | still true | Provisional | S7, row 4, with S4 |
| L10 | Túnel da Prova | is in | Amostra | unknown | still true | Provisional | S7, row 4, with S4 |
| L11 | Ponte de São Exemplo | carries | Estrada do Exemplo | 4 May 1952 | still true | Verified | S2, page 2 |
| L12 | Estação de Vila Amostra | serves | Vila Amostra | 1890 | still true | Verified | S4, row 14 |
| L13 | Ponte de São Exemplo | replaces | Ponte Velha | 4 May 1952 | still true | Verified | S3, 4 May 1952, item 3 |
| L14 | Linha do Exemplo | is in | Freguesia da Prova | unknown | still true | Unverified | none |

The "is in" rows use the 2025 edition of the boundaries. The old bridge was removed and its replacement is a different thing, so there are two records joined by "replaces" (R3).

## 5. Ordered lists

**Points along Estrada do Exemplo, from Vila Amostra**

| Claim | Position | What | Thing or words | Distance (km) | State | From | To | Evidence | Source |
|---|---|---|---|---|---|---|---|---|---|
| P1 | 1 | start | Vila Amostra | 0.0 | does not apply | 1936 | still true | Verified | S1, page 12, row 1 |
| P2 | 2 | exit 1 | Estrada da Ribeira (words only) | 3.4 | Operational | 1936 | still true | Verified | S1, page 12, row 2 |
| P3 | 3 | exit 2 | Zona Industrial (words only) | unknown | Not opened | unknown | unknown | Provisional | S5, page 52 |
| P4 | 4 | end | Porto do Exemplo (words only) | 18.2 | Operational | 1936 | still true | Verified | S1, page 12, row 3 |

**Stations along Linha do Exemplo, from Vila Amostra**

| Claim | Position | What | Thing or words | Distance (km) | State | From | To | Evidence | Source |
|---|---|---|---|---|---|---|---|---|---|
| P5 | 1 | station | Estação de Vila Amostra | 0.0 | see the station | 1890 | still true | Verified | S4, row 14 |
| P6 | 2 | station | Apeadeiro do Fim | 7.5 | see the station | 1890 | unknown | Verified | S4, row 15 |

Exit 2 was planned but never opened, and its distance is not known. It still has a place in the order (R9, R10). The state of a station is read from the station itself, so it is stored once (R11).

## 6. Facts

| Claim | Thing | Fact | Value | From | To | Evidence | Source |
|---|---|---|---|---|---|---|---|
| A1 | Estrada do Exemplo | State in time | Operational | 1936 | still true | Verified | S1, page 12 |
| A2 | Ponte Velha | State in time | Operational | about 1870 | between 1948 and 1950 | Provisional | S5, page 41 |
| A3 | Ponte Velha | State in time | Closed | between 1948 and 1950 | November 1952 | Verified | S3, 2 March 1950, item 1 |
| A4 | Ponte Velha | State in time | Removed | November 1952 | still true | Verified | S3, 6 November 1952, item 2 |
| A5 | Ponte de São Exemplo | State in time | Operational | 4 May 1952 | 3 February 2025 | Verified | S3, 4 May 1952, item 3 |
| A6 | Ponte de São Exemplo | State in time | Temporarily closed | 3 February 2025 | 20 January 2026 | Provisional | S2, page 3; S8, paragraph 1 |
| A7 | Ponte de São Exemplo | State in time | Operational | 20 January 2026 | still true | Provisional | S8, paragraph 1 |
| A8 | Linha do Exemplo | State in time | Operational | 1890 | still true | Verified | S4, row 2 |
| A9 | Estação de Vila Amostra | State in time | Operational | 1890 | still true | Verified | S4, row 14 |
| A10 | Apeadeiro do Fim | State in time | Operational | 1890 | unknown | Provisional | S5, page 78 |
| A11 | Apeadeiro do Fim | State in time | Closed | unknown | still true | Verified | S4, row 15 |
| A12 | Túnel da Prova | State in time | Not opened | unknown | still true | Verified | S4, row 20 |
| A13 | Estrada do Exemplo | Length | 18.2 km | unknown | still true | Verified | S1, page 12 |
| A14 | Ponte de São Exemplo | Length | 212 m | 4 May 1952 | still true | Verified | S2, page 2 |
| A15 | Amostra | Area | 96.4 km² | 2025 | still true | Verified | S7, row 4 |
| A16 | Vila Amostra | Population | 5,120 residents | on 1 April 2011 | on 1 April 2011 | Verified | S6, table 2, row 4 |
| A17 | Vila Amostra | Population | 5,376 residents | on 1 April 2021 | on 1 April 2021 | Verified | S6, table 3, row 4 |
| A18 | Freguesia da Prova | Population | unknown | on 1 April 2021 | on 1 April 2021 | Unknown | none |
| A19 | Estação de Vila Amostra | Number of platforms | 2 platforms | unknown | still true | Provisional | S4, row 14 |
| A20 | Ponte de São Exemplo | History | Year when the first stone was laid | unknown | unknown | Disputed | see below |
| A21 | Vila Amostra | History | A market is said to have been held beside the river. | unknown | unknown | Unverified | none |
| A22 | Ponte de São Exemplo | What it crosses | Rio Inventado | 4 May 1952 | still true | Verified | S2, page 1 |
| A23 | Amostra | Level | Municipality | 2025 | still true | Verified | S7, row 4 |
| A24 | Distrito do Exemplo | Level | District | 2025 | still true | Verified | S7, row 1 |
| A25 | Freguesia da Prova | Level | Parish | 2025 | still true | Verified | S7, row 9 |
| A26 | Estrada do Exemplo | Who manages it | Example Roads Office | 1998 | still true | Verified | S1, page 3 |

The populations describe the settlement inside the limits of the made-up census, or the parish in the 2025 edition (R18).

**One source, two claims (R12):** A16 and A17 both use S6, but from different tables.

**Shown twice, stored once (R11):** the introduction and the fact box of the bridge article both show A14.

**Calculated, not stored (R17):** the population of Vila Amostra grew by 256 residents between 2011 and 2021, which is 5.0%. This is worked out from A16 and A17 when it is shown.

### A disputed claim (R16)

A20: when was the first stone of Ponte de São Exemplo laid?

| Position | Source |
|---|---|
| 1949 | S3, 9 June 1949, item 5 |
| 1950 | S5, page 44 |

**Why it is not settled:** both sources are credible, and no third source was found.

## 7. Versions of the article about Ponte de São Exemplo

| Version | Date | Kind | Reason | Claims changed |
|---|---|---|---|---|
| 1 | 8 January 2026 | First | First version | All |
| 2 | 15 January 2026 | Correction | A14 said 221 m. The digits were swapped when the report was read. | A14 |
| 3 | 22 January 2026 | Update | The bridge opened again on 20 January 2026. A6 gets an end date, and A7 is new. | A6, A7 |

Author and reviewer of every version: "example author" and "example reviewer".

- **Version 2 is a correction.** CMR was wrong, so A14 changes from 221 m to 212 m. The earlier value stays in the history (R24).
- **Version 3 is an update.** The world changed after version 1. A6 ends and A7 starts. Nothing was wrong before.
- **Going back:** version 1 uses A14 with 221 m and A6 without an end date. It can be shown exactly as it was (R25).

## 8. Changes of state

| Thing | States in order | Allowed by |
|---|---|---|
| Ponte Velha | Operational, Closed, Removed | R26 |
| Ponte de São Exemplo | Operational, Temporarily closed, Operational | R26 |
| Apeadeiro do Fim | Operational, Closed. The date of the change is unknown. | R21, R26 |

**Evidence:** A19 is Provisional. It becomes Verified only when a person checks it. N5 is Unverified. With a source, it would become Provisional.

## 9. Dates

| Case | Example |
|---|---|
| A day | A5, from 4 May 1952 |
| A month | A4, from November 1952 |
| A year | N6, from 1936 |
| About | A2, from about 1870. The source gives no margin. |
| Between | A2, to between 1948 and 1950 |
| Unknown | A11, from unknown |
| Still true | A7 |
| One day for a count | A17, on 1 April 2021 |
| Unknown publication date of a source | S8 |

## 10. Which example shows which rule

| Rules | Where |
|---|---|
| R1, R2, R3 | Sections 2, 3 and 4 |
| R4, R5 | Section 3 |
| R6, R7, R8 | Section 4 |
| R9, R10 | Section 5 |
| R11, R12, R16, R17, R18 | Section 6 |
| R13 | Section 1 |
| R14 | N5, L14, A18 and A21, which have no source |
| R15 | Every Verified claim has a reviewer and a date |
| R19, R20, R21, R22 | Sections 1 and 9 |
| R23, R24, R25 | Section 7 |
| R26 | Section 8 |
