# W17: Specification Changes

**Status:** Approved by the project owner on 1 January 2027, with all four recommendations. W17 is done. See DEC-024 in the [decision log](decision-log.md).

**Task:** W17 in the [first-quarter tasks](27-03-first-quarter-tasks.md#7-applying-dec-013-to-the-specifications). It applies DEC-013, DEC-019, DEC-021 (Q3) and DEC-023.

**Prepared:** 1 January 2027 by Claude Code.

## 1. Result

- 22 documents changed. Eleven were named in the plan, and one more in DEC-021. The other ten are explained in sections 4 and 5.
- The six boundaries PB1 to PB6 are now in the specifications.
- All areas point to one set of status words in [Data Standards](../DATA_STANDARDS.md#status-words).
- The changes are meant to add no requirement. The owner answered four questions (section 7).

## 2. Boundaries

| Decision | Document | What changed |
|---|---|---|
| PB1 | [Wiki](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md), new section 1.1 | The Wiki owns every article, also about the past. |
| PB1 | [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md), sections 1 and 3 | "Historical Wiki" became "Historical articles". The Wiki owns them, and this area shows them with its map, timeline and events. The list of what an article needs is unchanged. |
| PB1, PB2 | [Territorial governance](../TERRITORIAL_RELATIONSHIPS_AND_GOVERNANCE_SPECIFICATION.md), section 15 | Three lines now match the same split. |
| PB2 | [What If?](../WHAT_IF_SPECIFICATION.md#one-project-record), new section | It owns the one record of an unbuilt project until the work is verified as open. |
| PB2 | Wiki, section 1.1 | Articles link to that record. The same editorial rules apply. |
| PB2 | [Mobility extensions](../domains/mobility/mobility-02-26-extensions-to-existing-infrastructure-monitor.md#32-infrastructure-project-observatory), section 32 | The Infrastructure Project Observatory adds to that record and keeps no second one. |
| PB3 | Wiki, section 1.1, and [public transport](../PUBLIC_TRANSPORT_SERVICE_DATA_AND_DISRUPTION_SPECIFICATION.md), section 4 | In the pilot, readers get a link to the operator. The Wiki shows no timetables, fares or alerts of its own. |
| PB5 | [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md), Data Standards and [product requirements](../PRODUCT_REQUIREMENTS.md) | They now say that the two data documents are still proposals. |
| PB6 | Product requirements, [project concept](../PROJECT_CONCEPT.md) and [documentation index](../README.md) | The three groups have names and members. The index now lists the search specification. |

## 3. Status words

| Document | Before | After |
|---|---|---|
| Data Standards | It used the list in the project concept. | It owns the three lists and the label for pictures and shapes. "Commissioned" is gone. |
| Project concept | One list of six words | A link to Data Standards. It explains "historical" and "hypothetical". |
| What If? | Its own eight statuses and three evidence classes | The shared words. "Delayed" and "modified" are events with a date. Readers still see them and can filter by them. |
| Those Old Times, section 8 | Six evidence labels | The shared words. "Approximate" says how exact a date or place is. |
| Wiki, section 4 | "Disputed" was a step for a whole article. | "Disputed" describes one claim. The article shows it when one of its claims is disputed. |
| Data Foundation, section 2 | Eight mixed states | State in time, project status and label, kept separate |
| [Source register](../data/portugal/source-register-and-coverage.md), section 5 | Ten source states | The seven readiness states of the AML inventory (DEC-021). An unclear licence or a gap becomes a note beside the state. |

Two rules in the source register stay: no source is accepted for use before its rights and the owner's review are complete, and provider permission alone does not approve ingestion.

## 4. Changes in documents that the plan did not name

| Document | Change | Why |
|---|---|---|
| [Release criteria](../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md), sections 6.1 and 6.2 | Old status words replaced with links to the shared words | They would contradict What If? and Those Old Times. |
| [Aviation coverage plan](../AVIATION_COVERAGE_PLAN.md) | One mixed list became two fields: state in time and project status | It mixed "closed" with "proposed". "Abandoned" is now "closed". |
| [Provider correspondence](../data/portugal/portugal-data-provider-correspondence.md), section 15.6 | New name and a link | It pointed to the old source states. |

## 5. Clean-up (PB10)

**Number of products.** Four documents said "not a sixth product". They now say "not a separate product": [health](../HEALTH_INTEGRATION_ARCHITECTURE_AND_GOVERNANCE_SPECIFICATION.md), [wellbeing](../JOURNEY_WELLBEING_CORE_REQUIREMENTS.md), [territorial geography](../TERRITORIAL_GEOGRAPHY_AND_LAND_USE_SPECIFICATION.md) and [airport and port companion](../domains/mobility/mobility-01-12-airport-and-port-companion.md). The last one was not in the PB10 list. Those Old Times no longer calls itself a product in sections 6 and 7.

**Fuel stations and pumps.** Three documents repeated the same record fields. Now [fuel station data](../FUEL_STATION_AND_PUMP_DATA_SPECIFICATION.md) has them all, and the other two link to it.

| Details moved to fuel station data | They were in |
|---|---|
| Station ID, brand, address, effective time of a price, source, retrieval time, confidence, vehicle access limits, the list of facilities, and the rule for live queues | [Navigation part 2](../products/navigation/navigation-02-10-petrol-stations-fuel-products-and-individual-pump-gu.md#10-petrol-stations-fuel-products-and-individual-pump-guidance), section 10 |
| Usable sides, size limits, turning space, access and exit paths, and the rule to mark incomplete layouts | Navigation part 2, section 10 |
| Position accuracy, verification date, period of validity, field checks, and "public visibility does not grant reuse rights" | Navigation part 2 and [specialist map layers](../MAP_SPECIALIST_AND_TERRITORIAL_LAYERS_SPECIFICATION.md) |
| No guessing of pump details from aerial images | Navigation part 2 and specialist map layers |

Navigation keeps its rules for choosing a station and guiding a driver. The map document keeps its rules for the site, the paths and missing coverage.

## 6. What did not change

- **PB7, PB8 and PB9 are open.** The Data Foundation still says that Maps can show historical or hypothetical layers (PB8). Those Old Times still calls itself a road experience in section 1 (PB9).
- **Live incidents and audit tools** keep their own words (DG24 and DG23).
- **Fuel station choice** is still described in both fuel station data and Navigation. The two texts agree, but merging them would change who owns the rule.
- **Literary sources** have similar rules in the Wiki and in Those Old Times. The texts differ in detail, so they need their own review.
- **Road signage** has the same three label words as Data Standards. They agree.
- `CLAUDE.md` was not changed.

## 7. Questions for the owner

The owner accepted every recommendation (DEC-024).

| ID | Question | Recommendation |
|---|---|---|
| Q1 | Do you accept the changes in sections 2, 3 and 5? | Yes |
| Q2 | Do you accept the three extra documents in section 4? | Yes. Without them, the old words stay in the release criteria. |
| Q3 | Is [research and data sources](../RESEARCH_AND_DATA_SOURCES.md) a foundation? It was in the old table, but PB6 does not name it. | Yes. Every area needs it to find and check sources. |
| Q4 | What happens to the two overlaps in section 6, fuel station choice and literary sources? | Leave them. Look again when that work starts. |

An answer approves text only. It approves no implementation, real data, provider contact or release, and it does not start 27-06.
