# Milestone 27-02: Product Boundaries

**Status:** Approved by the project owner on 1 January 2027. PB1 to PB6 are decided. See DEC-013 and DEC-014 in the [decision log](decision-log.md). PB10 was decided later (DEC-023). PB7 was decided in DEC-031. PB8 and PB9 are open.

**Task:** CMR-0015 in the [27-02 task list](milestones/2027-H1-parents-01.md#parent-27-02). This is work item W6 in the [work breakdown](27-01-work-breakdown-and-capacity.md).

**Prepared:** 1 January 2027 by Claude Code, from the specifications linked below. Not every specification was read in full, so other conflicts may exist.

This document shows what belongs where and which decisions are decided or open. It changes no specification. The linked specifications remain the owners of their requirements.

## 1. Product areas

The [product requirements](../PRODUCT_REQUIREMENTS.md) define four product areas, supported by shared foundations.

| Area | What belongs to it | What does not | Owning document | Boundary decisions |
|---|---|---|---|---|
| **Wiki** | Sourced articles about infrastructure, services, places and history. Article templates, citations, versions, corrections and editorial review. | Live or operational facts without control. A map renderer or map database of its own. | [Wiki editorial governance](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) | PB1, PB2, PB3, PB7 |
| **Maps** | The map of current infrastructure and places: geometry, connections, layers, basemaps, map style and the map component that other areas reuse. | The only copy of geographic facts, which belongs to the [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md). Unbuilt projects shown as real. The Flags Revamp renderer. | [Map specification](../MAP_SPECIFICATION.md) | PB7, PB8 |
| **Navigation** | Planning and guiding journeys, with routing, journey costs, vehicles, alerts and disruptions. | Historical or unbuilt infrastructure. Its own map or renderer. Guidance for aircraft pilots. | [Navigation index](../products/navigation/README.md) and [routing engine](../ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md) | PB6, PB10 |
| **What If?** | Projects that were proposed, delayed, changed, cancelled or never built, with their status, evidence and own map experience. | Anything in current networks, routing or live navigation. Things that existed and were later removed. | [What If? specification](../WHAT_IF_SPECIFICATION.md) | PB2, PB7, PB8 |

**Those Old Times** is a historical experience within CMR, not a fifth product.

| Experience | What belongs to it | What does not | Owning document | Boundary decisions |
|---|---|---|---|---|
| **Those Old Times** | What existed in the past, by date: historical map, timeline, events, old signs and dated aerial images. | Projects that were never built. Current routing. Changes to current records. | [Those Old Times specification](../THOSE_OLD_TIMES_SPECIFICATION.md) | PB1, PB7, PB8, PB9 |

The limits on Navigation come from the [project concept](../PROJECT_CONCEPT.md) and the [navigation core document](../products/navigation/navigation-01-1-purpose-and-product-priority.md).

## 2. Shared foundations

They hold what every area uses. They do not hold articles, map design, journeys or project stories.

| Subject | Owning document | Boundary decisions |
|---|---|---|
| Identity, relationships, geometry and time | [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md) | PB5 |
| Evidence, source rights and data quality | [Data Standards](../DATA_STANDARDS.md) | PB4, PB5 |
| Bringing data in and keeping it current | [Data ingestion](../DATA_INGESTION_AND_LIFECYCLE_SPECIFICATION.md) | None found |
| System structure and technology | [Platform architecture](../PLATFORM_ARCHITECTURE_AND_API_CONTRACTS_SPECIFICATION.md), [technology stack](../TECHNOLOGY_STACK_AND_FRAMEWORKS.md) | None found |
| Search | [Search](../SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md) | PB6 |
| Design and accessibility | [UX and design system](../APPLICATION_UX_AND_DESIGN_SYSTEM_SPECIFICATION.md), [accessibility](../ACCESSIBILITY_AND_INCLUSIVE_DESIGN_SPECIFICATION.md) | PB6 |
| Accounts, notifications, offline use and languages | [Accounts](../ACCOUNTS_SYNC_AND_PERSONALISATION_SPECIFICATION.md), [notifications](../NOTIFICATIONS_AND_USER_PREFERENCES_SPECIFICATION.md), [offline](../OFFLINE_AND_RESILIENCE_SPECIFICATION.md), [languages](../INTERNATIONALISATION_AND_LOCALISATION_SPECIFICATION.md) | None found |
| Security and privacy | [Security and privacy](../SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md) | None found |
| Testing, performance and operations | [Testing](../TESTING_ACCEPTANCE_AND_QUALITY_ASSURANCE_SPECIFICATION.md), [performance](../PERFORMANCE_AND_RESOURCE_MANAGEMENT_SPECIFICATION.md), [operations](../OPERATIONS_AND_SERVICE_RELIABILITY_SPECIFICATION.md) | None found |

Some subjects serve several areas, but no document says whether they are foundations. Examples are [places and public transport](../PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md), [territorial context](../TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md), [wellbeing](../JOURNEY_WELLBEING_EXPERIENCE_SPECIFICATION.md), [health](../HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md) and [entertainment](../ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md). See PB6.

## 3. Boundary decisions

| ID | Question | Recommendation | Needed by | State |
|---|---|---|---|---|
| PB1 | Who owns articles about the past? | Wiki | 27-08, February | Decided |
| PB2 | Who owns the record of an unbuilt project? | What If? | 27-08, February | Decided |
| PB3 | May the Wiki show timetables, fares and alerts? | Links only, in the pilot | 27-08, February | Decided |
| PB4 | Which status words does CMR use? | One shared set, in three separate lists | 27-04, January | Decided |
| PB5 | When are the two data documents approved? | After the gap list | 27-04, January | Decided |
| PB6 | What counts as a shared foundation? | Three named groups | 27-06, January to February | Decided |
| PB7 | Which maps need the Maps approval? | Every map of real places | 27-11, March | Decided |
| PB8 | May Maps show historical or unbuilt things? | No, unless approved later | 27-32, September | Open |
| PB9 | Does Those Old Times cover only roads? | No, all transport and its places | Before its first pilot | Open |
| PB10 | May repeated and outdated text be cleaned up? | Yes, once, after the other answers | No deadline | Decided |

### PB1. Articles about the past

**Conflict:** the [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) has a template for historical subjects. [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md), section 3, defines its own "Historical Wiki" with its own article fields. The [territorial governance document](../TERRITORIAL_RELATIONSHIPS_AND_GOVERNANCE_SPECIFICATION.md), section 15, gives articles about history to the Wiki.

1. The Wiki owns every article, also about the past. Those Old Times owns the dated map, timeline and events, and shows those articles.
2. Those Old Times owns articles about things that no longer exist. The Wiki owns the rest.
3. Each keeps its own articles.

**Recommendation: 1.** Each subject then has one article, one set of sources and one history. The [prototype](../../prototypes/wiki-reader/README.md) used the same shared fields for a made-up historical article.

### PB2. Unbuilt projects

**Conflict:** three places describe a project record. They are the "projects" template in the [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md), the [What If? record](../WHAT_IF_SPECIFICATION.md), and the Infrastructure Project Observatory in [section 32 of the mobility extensions](../domains/mobility/mobility-02-26-extensions-to-existing-infrastructure-monitor.md#32-infrastructure-project-observatory).

1. What If? owns the one record until the work is verified as open. Wiki articles link to it, and the same editorial rules apply.
2. The Wiki owns the article, and What If? owns only the map and comparisons.
3. Each keeps its own record.

**Recommendation: 1.** It follows the strict separation in the [project concept](../PROJECT_CONCEPT.md). The first Wiki pilot then needs no project articles.

### PB3. Information that changes often

**Gap:** the [public transport specification](../PUBLIC_TRANSPORT_SERVICE_DATA_AND_DISRUPTION_SPECIFICATION.md), section 4, treats public transport as a Wiki subject and includes timetables, fares and service alerts. The [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) says that the Wiki must not become an uncontrolled source of operational facts. Neither says what a reader may see.

1. The Wiki describes the service and links to the operator's official page.
2. The Wiki also shows dated copies, with the source and the date.
3. The Wiki shows live information.

**Recommendation: 1 for the pilot.** Wrong times harm readers, and options 2 and 3 need data rights that CMR does not have. Option 2 can be reviewed after the pilot.

### PB4. Status words

**Conflict:** the documents use different lists for similar things.

- The [project concept](../PROJECT_CONCEPT.md) has one list of six. It mixes evidence quality, such as "verified", with time or reality, such as "historical" and "hypothetical". A historical bridge can also be verified.
- [Data Standards](../DATA_STANDARDS.md) uses that list and says that status describes evidence quality.
- [What If?](../WHAT_IF_SPECIFICATION.md) has three evidence classes and a separate list of project statuses.
- [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md), section 8, has six other evidence labels.
- The [Wiki specification](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md), section 4, uses "disputed" for a whole article. Prototype findings F2 and F7 say that it describes single claims.

1. Data Standards owns three separate lists for every area: evidence quality, state in time, and project status. The Wiki keeps its own editorial steps.
2. Each area keeps its words, and one table translates between them.
3. Leave the lists as they are.

**Recommendation: 1.** Shared records need shared words. This approves only the split. The exact words are proposed in 27-04.

### PB5. Approval of the data documents

**Gap:** the [product requirements](../PRODUCT_REQUIREMENTS.md) name the [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md) and [Data Standards](../DATA_STANDARDS.md) as canonical. The first is marked "Architecture proposal" and the second "Initial policy proposal". Every area depends on both.

1. Approve both now.
2. Keep them as proposals. Decide on approval after the 27-04 gap list and its corrections.
3. Set no date.

**Recommendation: 2.** The gap list and the prototype findings may change them. Work in 27-04 can use them as proposals.

### PB6. Shared foundations and later capabilities

**Gap:** the [release criteria](../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md), section 3, say what must be ready before a public release, but none of the documents read lists which subjects are shared foundations.

- The [product requirements](../PRODUCT_REQUIREMENTS.md) list wellbeing, health and entertainment beside identity and security, but leave out search and the design system. The [documentation index](../README.md) also has no entry for the [search specification](../SEARCH_GEOCODING_AND_DISCOVERY_SPECIFICATION.md).
- The product requirements place [places](../PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md) and [territorial context](../TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md) under the Wiki. The [roadmap](../ROADMAP.md) treats them as requirements for the whole network.
- The Journey Simulator and Infrastructure Monitor are described in [Navigation part 3](../products/navigation/navigation-03-13-advanced-navigation-capabilities.md), and the Mobility Observatory in [part 4](../products/navigation/navigation-04-19-cmr-travel-memory.md). The [project concept](../PROJECT_CONCEPT.md) calls them shared capabilities.

1. Name three groups. **Foundations** are what the first release of any area needs, as in section 2. **Shared subjects** are places, public transport and territorial context. **Later capabilities** are everything else that crosses areas, and they wait for their own approval.
2. Call everything outside the four areas a foundation.
3. Leave it undefined.

**Recommendation: 1.** It keeps first-quarter work small. It removes no concept and moves no text now.

### PB7. Maps outside CMR Maps

**Gap:** the [project concept](../PROJECT_CONCEPT.md) requires separate approval before work on Maps starts. Other maps are planned, and no document says whether they need that approval:

- "Optional basic locator maps" in the Wiki, in the [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md), section 12.
- The dedicated map in [What If?](../WHAT_IF_SPECIFICATION.md) and the historical map in [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md). The [release criteria](../MVP_AND_RELEASE_ACCEPTANCE_CRITERIA.md) let both be released independently.

1. Every map of real places needs the Maps approval. Articles and records can go ahead without a map.
2. Simple locator maps in the Wiki are exempt, but need their own source and licence review.
3. Each area approves its own maps.

**Recommendation: 1.** The [map core document](../MAP_CORE_GEOGRAPHY_AND_TRANSPORT_SPECIFICATION.md) requires the Wiki to reuse the Maps component, and What If? shares the same base map. The pilot would have no real maps. If that weakens the pilot too much, option 2 is the fallback. The map in the prototype is a drawing of an invented area, so this does not affect it.

### PB8. Historical and unbuilt layers in Maps

**Conflict:** the [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md), section 9, lets Maps show "selectable historical or hypothetical layers". [What If?](../WHAT_IF_SPECIFICATION.md) keeps Maps for existing infrastructure and allows an overlay only if it is approved later, labelled and off by default.

1. Maps shows only what exists now. Any overlay needs its own approval later.
2. Maps offers such layers, labelled and off by default.

**Recommendation: 1.** It is the safer reading, and option 2 can still be approved later.

### PB9. Scope of Those Old Times

**Conflict:** [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md), section 1, calls itself a "historical road-infrastructure experience". Later sections of the same document add railways, ports, aviation, public transport and territorial change. The [project concept](../PROJECT_CONCEPT.md) also covers all of these transport modes.

1. It covers all transport and the places it connected. Each pilot is limited to one period and area.
2. Roads come first, and other modes need a later approval.
3. It covers only roads.

**Recommendation: 1.** It matches the project concept. Only the purpose sentence would change.

### PB10. Repeated and outdated text

**Problem:** these are not disagreements about scope, but they can mislead.

- Requirements for fuel pumps appear in [fuel station data](../FUEL_STATION_AND_PUMP_DATA_SPECIFICATION.md), in [Navigation part 2](../products/navigation/navigation-02-10-petrol-stations-fuel-products-and-individual-pump-gu.md) and in the [specialist map layers](../MAP_SPECIALIST_AND_TERRITORIAL_LAYERS_SPECIFICATION.md). The first one says that it owns them.
- The [health](../HEALTH_INTEGRATION_ARCHITECTURE_AND_GOVERNANCE_SPECIFICATION.md), [wellbeing](../JOURNEY_WELLBEING_CORE_REQUIREMENTS.md) and [territorial](../TERRITORIAL_GEOGRAPHY_AND_LAND_USE_SPECIFICATION.md) documents say "not a sixth product". This suggests five products instead of four.
- [Those Old Times](../THOSE_OLD_TIMES_SPECIFICATION.md), section 7, calls itself and What If? "the two products".

1. Approve one small clean-up after the other decisions. It changes wording and links, not requirements.
2. Leave the text as it is.

**Recommendation: 1.** One clean-up can also apply the other answers.

## 4. What is decided and what is open

- **PB1 to PB6** are decided. The owner accepted every recommendation (DEC-013).
- **PB10** is decided. The owner accepted the recommendation (DEC-023).
- **PB8 and PB9** can stay open until the dates in the table. Recording "no decision yet" is enough for CMR-0015.

Later answers are also recorded in the [decision log](decision-log.md). Changes to specifications follow as a separate task. No answer approves an implementation, real data, provider contact or a release.

The 11 [prototype findings](../../prototypes/wiki-reader/README.md#findings-for-the-specifications) are not boundary decisions. They go to 27-04, 27-07 and 27-08.

## 5. Completion evidence

| Task | Required evidence | State |
|---|---|---|
| CMR-0015 | A decision record with the selected option, or an explicit record that no decision was made | Approved. PB1 to PB6 are decided in DEC-013, PB10 in DEC-023 and PB7 in DEC-031. No decision has been made on PB8 and PB9. |
