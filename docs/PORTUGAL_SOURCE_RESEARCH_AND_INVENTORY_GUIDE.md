# CMR Portugal Source Research and Inventory Guide

This document owns Portugal source discovery, inventory navigation, provider correspondence boundaries and specialist multimodal source research. Use the [Research and Data Sources index](RESEARCH_AND_DATA_SOURCES.md) to select related research guidance.

## Portugal research sources and inventories

Use the focused inventories as the authoritative working records. This document defines research methods, source assessment and evidence rules; it is not a second copy of every provider register.

- [Portugal territorial inventory](PORTUGAL_TERRITORIAL_DATA_INVENTORY.md) and [focused domain files](data/README.md): geographic, administrative, transport, public-service, environmental, economic and cultural datasets.
- [Places and public transport](PLACES_AND_PUBLIC_TRANSPORT_SPECIFICATION.md): settlements, operators, schedules, passenger facilities and wayfinding.
- [Journey costs, vehicles and alerts](JOURNEY_COSTS_VEHICLES_AND_ALERTS_SPECIFICATION.md): tariffs, vehicle data, tolls and cost-source requirements.
- [Aviation coverage plan](AVIATION_COVERAGE_PLAN.md): aerodromes, aviation facilities and authoritative source workflow.
- [Territorial context](TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md): essential services, land use, environment, hazards and safe public information.
- [Live disruption intelligence](LIVE_DISRUPTION_INTELLIGENCE_SPECIFICATION.md): authorised operational sources, incident states and freshness.

Start with competent public authorities and service operators. For each resource, verify the exact dataset or endpoint, geographic and temporal coverage, licence, attribution, permitted collection and reuse, update cadence, known gaps and last verification. Portal presence or public visibility does not grant reuse permission. Treat these links as research routes, not blanket approval to download, contact providers or integrate services.

## Specialist source inventories

Use the [Aviation Coverage Plan](AVIATION_COVERAGE_PLAN.md) for aviation authorities, aerodrome inventories, aeronautical information sources, permissions and verification workflow. Use the [Territorial Context specification](TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md) and Portugal inventory for essential services, utilities, environment and hazards. Use the [Additional Mobility Services specification](ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md) for cross-modal source requirements.

Do not duplicate detailed provider findings here. Preserve source-specific licensing, update-cycle, geographic-coverage and redistribution restrictions in the canonical inventory. In particular, do not redistribute protected AIP/eAIP publications, aeronautical charts or airport plans without permission.

## Portugal source register and detailed findings

The canonical record for Portuguese dataset discoveries is `docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md`. Use the section references below rather than copying detailed source descriptions into this index.

| Inventory section | Research domain |
|---|---|
| 3 | Initial cross-sector candidate source register |
| 5–6 | Geographic completeness, evidence states and validation rules |
| 10 | Addresses, buildings, essential services, connectivity, energy, environment, hazards, tourism, culture and planning |
| 11 | Employment, enterprises, agriculture, irrigation, bathing waters, sport and recreation |
| 12 | National road and railway geometry, public transport datasets, ports, marinas and recreational docks |
| 13 | Water, waste, wastewater, emergency response and public safety services |
| 14 | Postal services, public amenities, libraries, museums, trails, police and justice facilities |
| 15 | Provider correspondence, permission workflow, contact priorities and approval states |
| 16 | Road-fuel stations, fuel prices and public EV charging data |
| 17 | Physical accessibility, public Wi-Fi, markets, fairs and cemeteries |
| 18 | Protected areas, nature trails, outdoor recreation and camping research |
| 19 | Inland navigation, religious heritage and electricity distribution infrastructure |
| 20 | National RNET tourism register, camping establishments and energy/water infrastructure context |
| 21 | Motorhome service areas, religious directories, DGEG energy layers and public river access |

The inventory records the exact source URLs, dates, geographic scope, formats, licence evidence, technical limitations, readiness decisions and next checks. Its detailed findings take precedence over this index and over the initial candidate overview in section 3.

### Research-use rules

- A catalogue entry, public map, downloadable file or queryable service does not by itself grant permission to reuse or redistribute its content.
- Assess the exact resource and intended use, including caching, transformation, public display and redistribution.
- Preserve the source's actual geographic and temporal coverage. A national portal or national statistical dataset does not prove complete facility-level coverage.
- Keep source publication date, retrieval date, effective date, operational status and last verification distinct.
- Keep unknown, stale, incomplete, inaccessible and unavailable states distinct.
- Do not infer facility presence, public access, opening hours, service availability, legal access or operational status from a map marker alone.
- Keep aggregate statistics separate from geocoded facility records.
- Do not copy detailed source findings into this index. Update the inventory first, then revise this index only when its section map, source categories or navigation links change.

### Provider correspondence

The inventory's section 15 is the single operational record for provider correspondence. It defines when to contact a provider, the register fields, draft and owner-approval process, contact priorities, candidate providers and correspondence statuses.

The project owner prepares and sends approved messages, unless another sender is explicitly authorised. No message is sent automatically. Approval to send a message does not approve data ingestion, publication or production integration. Keep confidential correspondence and agreements outside the public repository.

## Additional environmental and multimodal source research

The Portugal Territorial Data Inventory now includes a dedicated section for the ten environmental, roadside, active-mobility, logistics and maritime research areas. Use [section 22, Environmental Exposure and Specialist Mobility](data/portugal/specialist-mobility-and-environmental-exposure.md#22-environmental-exposure-roadside-assets-and-specialist-mobility) as the canonical source register. Do not duplicate its detailed source records here.

Research conclusions and source limitations must remain explicit: air-quality stations do not provide measured values for every street; strategic noise maps are not live measurements; coarse heat products do not establish pedestrian-level shade; flood-risk maps do not prove current flooding; tree inventories do not prove visibility obstruction; mapped cycleways do not establish safety or continuity; GBFS does not provide historical trip or maintenance records; project announcements do not prove a logistics facility is operating; and scheduled ferry feeds do not prove live sailing status.


## Entertainment, culture and audio data sources

The entertainment domain has a dedicated canonical specification at `docs/ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md` and a source inventory in [section 24, Entertainment, Cultural Events and Audio Sources](data/portugal/legal-tolls-and-audio.md#24-entertainment-cultural-events-and-audio-sources). The inventory records candidate Portuguese event datasets, their formats, update claims and reuse constraints.

Treat provider catalogues, radio streams, event listings and ticket links as externally governed content. Verify resource-level licences and provider terms before ingestion, caching, display, transformation or redistribution. Public accessibility does not establish reuse rights. Record source publication and retrieval times, event validity, territorial coverage and verification state. Recheck API terms and platform policies before implementation because provider rules can change.
