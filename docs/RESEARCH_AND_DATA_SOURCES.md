# Research and Data Sources

**Status: Research framework. Each source requires a current licence and suitability check.**

## Source categories
1. Official geographic and road-network datasets.
2. Aerial imagery, orthophotos, LiDAR and terrain models.
3. Street-level observations and user-provided photographs or videos.
4. Official infrastructure documents, plans and technical standards.
5. Community contributions with traceable provenance and rights.
6. Books and other literary or cultural works that mention, depict or are associated with geographic places, routes, landscapes, buildings and infrastructure.

## Literary and cultural sources

Use literary and cultural works as a distinct research source category for CMR Wiki and CMR Those Old Times. Relevant formats include novels, poetry, travel writing, memoirs, plays, historical accounts, songs and other published works.

For every work, record:
- Author or creator, title, original publication date and work type.
- Language and the exact edition consulted.
- Publisher, publication year, ISBN or stable catalogue identifier where available.
- Page, chapter, canto, scene or other passage location in that edition.
- The place or CMR entity referenced and the relationship type.
- Whether the passage is a direct place mention, fictional setting, historical representation, author biography or later cultural association.
- A short quotation or paraphrase, with attribution and context.
- Copyright status, licence or quotation basis, attribution requirements and permitted display/reuse.
- Verification source and date checked.

A literary source is authoritative for the fact that the work contains a particular passage. It does not automatically establish that the passage describes a real event accurately, that a fictional event happened or that an author personally visited the place. Corroborate historical and geographic claims with archival, official, archaeological or scholarly evidence where appropriate.

Use the exact edition consulted. Page numbers vary across editions and formats. Do not invent page references. Preserve original-language quotations and identify the translator and translated edition when using a translation. Keep extracts proportionate to the editorial purpose. Prefer short quotations or paraphrases. Public access to a book or digitised text does not grant permission to reproduce it. Assess copyright and quotation exceptions before public display, and obtain permission or a suitable licence for substantial extracts, illustrations or other protected material.

### Initial Portugal research example: *Memorial do Convento*

José Saramago's *Memorial do Convento* (first published in 1982) offers a useful example of one literary work connecting multiple Portuguese places:
- **Mafra:** central to the novel through the royal promise and construction of the Franciscan convent. The opening chapter includes the phrase “um convento de franciscanos na vila de Mafra”. Verify the page number against the precise edition used.
- **Azeitão:** appears in the passage describing D. João V recovering in the area, attended by Franciscan friars of Arrábida. The short phrase “naqueles felizes campos de Azeitão” is cited on page 113 in the 27th Caminho edition (1998). Verify the bibliographic record and passage against the exact copy before publication.

These are research leads and an example of a place-to-work relationship, not finished Wiki articles or independent proof of every narrative detail. The [Fundação José Saramago bibliography](https://www.josesaramago.org/livro/memorial-do-convento/) confirms the work and its 1982 publication. The [Rota Memorial do Convento](https://www.rotamemorialdoconvento.pt/) provides a cultural-geographic reference for locations and passages associated with the novel, including its [Mafra route material](https://www.rotamemorialdoconvento.pt/pt/igreja-de-santo-andre-de-mafra/). The [Setúbal municipal library's LASA publication](https://catalogoonline.mun-setubal.pt/Capas/REVISTA%20LASA%20N%C2%BA%2015_INVERNO_2020.PDF#page=31) records the Azeitão passage and page reference. A separate bibliographic citation identifies the 27th Caminho edition (1998), page 113; confirm the bibliographic details and pagination against the exact copy before publication.

Do not assume that *Amor de Perdição* is the source of the Azeitão reference. It is a separate work by Camilo Castelo Branco, and its relevance to any particular place must be established from the text and edition rather than inferred from memory.

## Portugal research starting points

## Cross-sector territorial source inventory

Use `docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md` as the working register for Portuguese datasets covering administrative geography, addresses, buildings, land use, population, housing, healthcare, education, social support, protected areas, flood risk, water, forests, weather, utilities, telecommunications, economy, agriculture, tourism, culture, public spaces and planning. It records source-level limitations and current evidence, including datasets that are only statistical aggregates, geographically limited, outdated or published with unclear licences. Do not treat portal presence as reuse permission.

Investigate Infraestruturas de Portugal road-network datasets and infrastructure information; DGT LiDAR, terrain/surface models and orthophotos; the SNIG catalogue; official municipal and parish datasets; regional and island authorities; OpenStreetMap subject to ODbL compliance and independent validation; municipal parking datasets and operator feeds, including EMEL where applicable.

These are research leads, not blanket approval to import every dataset. Confirm current coverage, version, licence, attribution and permitted derivative uses before adoption.

## Administrative, settlement and statistical sources
Investigate official DGT, INE, CAOP, regional and municipal sources for administrative boundaries, settlement names, population, area and historical boundary changes. Record the statistical unit and reference year for every population figure. Keep settlement footprints distinct from administrative polygons.

## Public transport sources
Investigate official operator and authority feeds first, including CP, Fertagus, TML/Carris Metropolitana, Carris, Metropolitano de Lisboa, Metro do Porto, STCP, UNIR, Transtejo Soflusa and regional or island operators. Check the Portuguese National Access Point (NAP), STePP, official GTFS Schedule feeds, GTFS Realtime, NeTEx, SIRI, APIs and operator live-information pages. Verify current URLs, coverage, update cadence, licence, service validity and permitted use. A published timetable does not prove real-time availability.

## Journey cost and vehicle data sources

Initial Portugal research leads:
- **Fuel:** DGEG fuel-price publications and authorised station-level data. Keep national averages separate from individual station prices and record the publication date.
- **Electric charging:** Mobi.E explains that the charging total can include the CEME energy tariff, charging-point operator tariff, network access tariff, taxes and service-provider fees. Charging prices can vary by kWh, minute and session. Verify the actual tariff at each charging point and its effective time. See https://www.mobie.pt/utilizadores-de-veiculos-eletricos.
- **Public transport fares:** use current official operator tariff tables and validity rules. Examples include CARRIS 2026 fares and CP Lisboa urban fare tables. See https://www.carris.pt/en/discover/prices-table-2026/ and https://www.cp.pt/info/documents/d/cp/precos-comboios-urbanos-lisboa-2.
- **Parking:** investigate municipal datasets such as the regulated on-street parking zones dataset on dados.gov.pt, which includes tariff areas, parking types and charged hours. See https://dados.gov.pt/pt/datasets/parkingzone.
- **Tolls:** use official concessionaire tariffs/calculators and confirm vehicle class, entry/exit, payment method and effective date.
- **Taxi/TVDE:** use authorised provider APIs or published tariff structures, where available and permitted. Treat dynamic quotes as time-sensitive estimates.

These are research leads, not a guarantee of API availability or reuse rights. Verify licence, update cadence, geographic coverage and terms before integration.

## Live road and public transport disruption sources

Research official operational sources for current and planned incidents, not only static infrastructure data. Initial Portugal leads include Infraestruturas de Portugal traffic-control and road-alert services, motorway concessionaires, GNR, PSP, ANEPC, municipal authorities, CP service warnings and real-time information, Fertagus notices and authorised live-information services, TML/Carris Metropolitana open data and alerts, Carris, Metropolitano de Lisboa, Metro do Porto, STCP, Transtejo Soflusa and other regional operators.

Evaluate official GTFS Realtime, NeTEx, SIRI, APIs, RSS/Atom feeds, open-data portals and National Access Point datasets. Check the actual availability of Trip Updates, Vehicle Positions and Service Alerts separately. Static timetables do not establish live status. Research relevant news sources only where feeds, licences or terms permit automated monitoring and retention.

For every source, record authority, coverage, format, licence, permitted collection and reuse, publication and retrieval timestamps, update cadence, freshness limits, known gaps, reliability and last verification date. Prefer official current information. Preserve conflicting evidence and never silently promote an AI inference or single unverified user report to a confirmed incident.

User reports are a supplementary source. Define consent, moderation, provenance, corroboration, abuse prevention and retention before accepting them at scale. Personal recurring-journey alerts require a separate privacy and security assessment.
 
## Historical, cultural and field research methods

Use several independent methods where a claim matters. Select methods to fit the question; do not create a separate large dossier for every method.

- **Archives and primary records:** search municipal minutes, parish and census records, cadastral material, public works files, transport operator archives, maps, permits and historical directories. Start with [Digitarq](https://digitarq.arquivos.pt/en) and [DGLAB](https://dglab.gov.pt/area-arquivos/).
- **Historical cartography and aerial imagery:** compare dated maps, cadastral plans, orthophotos and aerial photographs. Georeference old maps only where control points and scale support it. DGT's [historical aerial photography archive](https://www.dgterritorio.gov.pt/atividades/cartografia/fotografia-aerea) covers 1944–2000; the [IGOT Map Library](https://www.igot.ulisboa.pt/en/map-library) holds extensive nineteenth- and twentieth-century material.
- **Oral history:** interview residents, former workers, operators and local specialists. Record consent, date, interviewer, narrator attribution preference, access restrictions and transcript/audio references. Treat recollection as attributed testimony, then corroborate factual dates and events. Follow [Oral History Association best practices](https://oralhistory.org/best-practices/).
- **Field observation:** record dated and located observations of road access, signs, public transport, facilities, accessibility, structures and discrepancies with existing data. Separate direct observation from interpretation and temporary conditions.
- **Archaeology and architecture:** consult excavation reports, heritage inventories, building surveys, conservation records and archaeological archives for dated physical evidence.
- **Newspapers and periodicals:** search local and national press for openings, closures, accidents, public works, businesses, events and contemporary reactions. Record publication date and distinguish reporting from independently verified fact.
- **Academic and scientific research:** use theses, peer-reviewed papers, technical reports and research datasets. Follow their references to original sources and record study area, method, date and limitations.
- **Legal and administrative records:** trace legislation, planning instruments, public procurement, concessions, boundary changes and administrative decisions. Record issuing authority, publication, effective dates, amendments and geographic scope.
- **Remote sensing:** compare satellite imagery, aerial photographs, elevation models and land-cover datasets to identify change. Image patterns are leads, not proof of a feature's purpose or date.
- **Community research:** accept local identifications, photographs, corrections and memories as research leads. Preserve provenance, consent and rights; moderate and independently verify material before treating claims as established.
- **Comparative research and microhistory:** compare similar settlements or infrastructure to generate questions, then investigate one road, bridge, station, square, business or event in depth. Similarity alone does not prove a shared history.
- **Literary and cultural research:** use books, correspondence, art, film, music, folklore and travel writing under the edition, passage and rights rules above.

For each research task, record the question, geographic and temporal scope, methods used, sources searched, findings, contradictions, gaps and next verification step. Preserve negative results where they prevent repeated work. Do not treat a search result, interview, image interpretation or single community report as independent confirmation.

## Multilingual place names and linguistic variations

Record names used for the same geographic entity in other languages and periods. Include city, town, village, municipality, region, river, mountain, island, road and landmark names where useful.

Classify each form precisely:
- **Endonym:** a name used in an established language in the area where the feature is located.
- **Exonym:** a language-specific name for a place outside the area where that language is widely spoken.
- **Official or standardised variant:** a form recognised by a competent naming authority.
- **Historical name:** a dated former name or spelling.
- **Regional or minority-language name:** a form used in a relevant local language.
- **Transliteration or transcription:** a conversion between writing systems or pronunciation conventions.
- **Informal or literary form:** a documented colloquial, cultural or work-specific form, never presented as official without evidence.

Store the original form, language and language code, script, name type/status, geographic entity, source, source date, period of validity, pronunciation/transcription if sourced, and verification status. Keep municipality, city/settlement and district names as separate entities. Do not infer a localised name by automatic translation or spelling rules.

Use national geographical-name authorities and language institutions first. UNGEGN guidance explains endonyms, exonyms and national naming authority responsibilities: [UNGEGN](https://unstats.un.org/unsd/ungegn/). Use [GeoNames](https://www.geonames.org/) and [Wikidata](https://www.wikidata.org/) as discovery and cross-reference tools, not automatic proof of official status.

Verified examples:
- **Bragança → Bragance** in French. Confirmed by [TERMIUM Plus](https://www.btb.termiumplus.gc.ca/tpv2alpha/alpha-eng.html?i=&index=frr&lang=eng&srchtxt=BRAGANCE) and [Larousse](https://www.larousse.fr/encyclopedie/ville/Bragance/109962).
- **Portimão → Portimáunas** in Lithuanian, recorded by the [Visuotinė lietuvių enciklopedija](https://www.vle.lt/straipsnis/portimao/).
- **Portimão → Portimauna** in Latvian, recorded in the [Latvian geographical names list](https://www.personvarduatveide.lv/uploads/sources/10/pdf/portugalu_ipasvardu_atveide_latviesu_valoda.pdf).

The Portimão examples are different language forms. Do not label Latvian Portimauna as Lithuanian. Preserve diacritics and the source's exact spelling. A form found in a dictionary or publication is evidence of that usage, not automatically a current official exonym.

## Dataset assessment
For each source record publisher and title, URL or identifier, geographic and temporal coverage, coordinate reference system, scale/resolution, update frequency, publication date, licence, attribution, redistribution and derivative-work permissions, known gaps, accuracy, intended CMR use and approval status.

## Imagery and third-party services
Public visibility does not grant reuse rights. Do not trace, digitise or derive CMR geometry from Google Maps or Street View imagery unless the applicable terms explicitly permit it. Do not use third-party imagery to create derivative map data in breach of its terms.

User-provided photos and videos can support visual analysis when rights and provenance are clear. They do not automatically establish precise geometry, dimensions or connectivity.

## Road dossiers
Research one road or bounded road section at a time. A dossier may cover geometry, junctions, lanes, structures, signage, toll systems, service areas, sources, dates, confidence and unresolved issues.

## Evidence discipline
Do not fill gaps by guessing. Preserve conflicting sources, record why a source was selected and distinguish verified facts from inference. Recheck time-sensitive datasets before use. For literary references, distinguish what a work says from independently verified historical or geographic facts.

## Aviation and aerodrome sources

Portugal research starting points:
- ANAC: aerodrome and heliport certification, approvals, ultralight strips, regulated operators and aeronautical restrictions. https://www.anac.pt/
- NAV Portugal AIS: eAIP, AIP amendments and supplements, AIC, eVFR, aeronautical charts, aerodrome information and briefing services. https://ais.nav.pt/
- ANA Aeroportos de Portugal and regional/local airport operators: passenger terminals, facilities, ground access, parking and airport services. https://www.ana.pt/
- EASA: European aerodrome regulatory requirements. https://www.easa.europa.eu/
- EUROCONTROL European AIS Database: aeronautical information framework and access subject to service terms. https://www.eurocontrol.int/service/european-ais-database

Do not assume public availability grants redistribution rights. Record the licence, terms, update cycle, effective date, API availability, attribution requirements and permitted use for every aviation dataset. Separate passenger information from operational aeronautical information. See section 38 of the Additional Mobility Services specification.

## Territorial and essential-service research

Build a Portugal source register beyond transport. Investigate DGT, CAOP, SNIG and municipal GIS for boundaries, land use and planning; INE and Eurostat for population, housing and economic statistics; APA and SNIRH for water and environmental information; IPMA for weather and climate; ICNF and civil-protection authorities for forests, protected areas and hazards; ERSAR and water operators for public water and sanitation information; ERSE, DGEG, REN and E-REDES for energy context; ANACOM for public telecommunications coverage; SNS, education authorities and municipalities for essential destinations; Turismo de Portugal and heritage authorities for tourism and culture. Check each dataset's licence, resolution, update cadence, geographic coverage, API terms and personal-data restrictions. These are research leads, not blanket permission to reuse. See `docs/TERRITORIAL_CONTEXT_AND_ESSENTIAL_SERVICES_SPECIFICATION.md`.

## Whole-network mobility research

Research each transport mode through its competent authorities and operators. In addition to road and public transport sources, assess official aviation, maritime, port, ferry, rail, walking, cycling, freight and accessibility datasets. For each dataset record geographic and temporal coverage, entity types, identifiers, update cadence, licence, attribution, permitted derivative use, API terms, data gaps and responsible publisher. Do not assume that a national portal contains complete regional or island coverage.

The Portuguese aviation facility baseline is documented in `docs/AVIATION_COVERAGE_PLAN.md`. Its aerodrome and heliport index is a research starting point and must be reconciled with current ANAC, NAV Portugal AIS and operator records before user-facing publication.

NAV Portugal's eAIP and eVFR publications are authoritative aeronautical information sources, but they are copyrighted publications. The current eAIP download page identifies AIRAC 008-2026 as effective 26 November 2026 and states that copying or redistribution requires prior agreement. Do not copy AIP facility tables, aeronautical charts, airport plans or detailed entries into CMR's public repository without written permission or an applicable licence. Use the publications for controlled research and validation, and obtain independently reusable facility data from ANAC, DGT/SNIT or operators where available. See `docs/AVIATION_COVERAGE_PLAN.md` for the inventory workflow.

Additional Portuguese cross-checks:
- **DGT, Transport Networks of Mainland Portugal 1:200,000:** includes road, railway, airport and maritime transport layers. Published under CC BY 4.0 and updated 3 December 2026. Use for regional discovery and context, not detailed aerodrome mapping. Metadata does not state temporal coverage or update frequency. https://dados.gov.pt/pt/datasets/redes-de-transporte-de-portugal-continental-1-200-000
- **DGT/SNIT, SRUP Airports and Aerodromes:** aeronautical easements and public-law restrictions for mainland Portugal. Published under CC BY 4.0, metadata updated 6 March 2026. Resource links, documentation, temporal coverage and update frequency are missing from the metadata record. Confirm the actual service and current legal geometry before use. https://dados.gov.pt/pt/datasets/srup-aeroportos-e-aerodromos/
- **ANA airport portfolio:** ANA states that it manages ten airports in Portugal, including the Beja civil terminal and airports in mainland Portugal, the Azores and Madeira. Use the operator's current airport pages to verify services and access. https://www.ana.pt/pt/institucional/a-ana/sobre-a-ana
- **ANAC certified aerodrome flight-information service providers:** use the current ANAC list to cross-check the operators and status of aerodromes offering AFIS. https://www.anac.pt/vPT/OrganizacoeseEmpresas/PrestadoresServicosNavegacaoAerea/CertificacaoPrestadorServicosInformacaoVooAerodromo/Paginas/CertificacaodePrestadordeServicosdeInformacaodeVoodeAerodromo.aspx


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

The Portugal Territorial Data Inventory now includes a dedicated section for the ten environmental, roadside, active-mobility, logistics and maritime research areas. Use section 22 of `docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md` as the canonical source register. Do not duplicate its detailed source records here.

Research conclusions and source limitations must remain explicit: air-quality stations do not provide measured values for every street; strategic noise maps are not live measurements; coarse heat products do not establish pedestrian-level shade; flood-risk maps do not prove current flooding; tree inventories do not prove visibility obstruction; mapped cycleways do not establish safety or continuity; GBFS does not provide historical trip or maintenance records; project announcements do not prove a logistics facility is operating; and scheduled ferry feeds do not prove live sailing status.


## Entertainment, culture and audio data sources

The entertainment domain has a dedicated canonical specification at `docs/ENTERTAINMENT_AND_AUDIO_EXPERIENCE_SPECIFICATION.md` and a source inventory in section 24 of `docs/PORTUGAL_TERRITORIAL_DATA_INVENTORY.md`. The inventory records candidate Portuguese event datasets, their formats, update claims and reuse constraints.

Treat provider catalogues, radio streams, event listings and ticket links as externally governed content. Verify resource-level licences and provider terms before ingestion, caching, display, transformation or redistribution. Public accessibility does not establish reuse rights. Record source publication and retrieval times, event validity, territorial coverage and verification state. Recheck API terms and platform policies before implementation because provider rules can change.
