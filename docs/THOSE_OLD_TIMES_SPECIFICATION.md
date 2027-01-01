# CMR Those Old Times Specification

**Status: Approved concept and requirements. This document does not authorise implementation.**

## 1. Purpose

CMR Those Old Times is the historical road-infrastructure experience within Coiman Roads. It lets users explore how roads, routes, bridges, crossings, transport corridors, signage and related infrastructure developed over time.

It combines three connected experiences:
- Historical articles, which the Wiki owns, and structured records.
- A historical map that displays the network and infrastructure for a selected date or period.
- A curated timeline of important events, projects, changes and milestones.

The experience should work as a dedicated historical experience within the CMR ecosystem, linking to CMR Wiki, CMR Maps and CMR What If? through stable entity identifiers.

## 2. Historical scope and chronology

The initial research focus is Portugal. The chronology should be broad and evidence-led, rather than limited to modern motorways.

Suggested periods and themes:
1. **Prehistoric routes and early settlement** — known paths, passes, river crossings, settlement links and trade corridors where evidence exists.
2. **Roman Hispania** — Roman roads, milestones, bridges, settlements, road stations and links to wider Iberian networks.
3. **Late Antiquity and transition** — changes in routes and infrastructure after Roman administration.
4. **Al-Andalus** — routes, crossings, urban connections and infrastructure under Muslim rule, with regional and chronological precision.
5. **Portuguese Kingdom** — formation and evolution of the kingdom, royal roads, bridges, ports, inland connections and changing administrative networks.
6. **Portuguese overseas history** — transport routes and road infrastructure in territories connected to Portuguese rule and influence. Potential research regions include Angola, Mozambique, Cape Verde, Guinea-Bissau, São Tomé and Príncipe, Goa, Macau, East Timor and other historically relevant territories. Coverage must be individually scoped and must not imply that all territories had the same status, administration or infrastructure.
7. **Spain and wider Iberian connections** — cross-border routes, historical roads and infrastructure relevant to Portugal. Spain is a possible parallel geographic scope, not part of the initial Portugal-only release.
8. **Constitutional Monarchy and First Republic** — road administration, early motor transport, legislation and infrastructure programmes.
9. **Estado Novo dictatorship** — road plans, national roads, bridges, major works, institutional changes and the growth of motor transport. Present the historical context accurately and without political glorification.
10. **Carnation Revolution and democratic period** — institutional changes, infrastructure policy, road planning and construction.
11. **Expo 98 and its legacy** — road and transport works associated with Expo 98, the Parque das Nações and wider metropolitan changes.
12. **Contemporary Portugal** — motorways, IP/IC networks, concessions, bridges, tunnels, bypasses, reclassifications and major upgrades.
13. **Recent history** — allow the user to inspect the network as it existed one month before the current date. This is a rolling historical snapshot, not a fixed year or a claim that complete monthly archives already exist.

These are research categories, not a claim that every period has complete surviving evidence. Dates, names and political or administrative labels must follow credible historical sources.

## 3. Historical articles

CMR Wiki owns every article, also about the past. Those Old Times owns the dated map, timeline and events, and shows those articles. The [Wiki specification](WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) sets the editorial rules. This section says what historical articles need in addition.

Historical articles should cover:
- Roads and route corridors.
- Bridges, fords, ferries, tunnels and other crossings.
- Historic road signs and signage systems.
- Road-building techniques and materials.
- Transport and road authorities.
- Historical road classifications and numbering systems.
- Major construction programmes and public works.
- Important junctions, bypasses and route realignments.
- Abandoned, replaced or converted infrastructure.
- Historical maps, milestones, photographs and documents.
- Events that changed the road network.
- Literary and cultural works that mention, depict or are associated with real places, routes, landscapes and infrastructure.

Each article should support:
- A concise overview.
- Period and date range, including approximate dates where necessary.
- Geographic coverage and related places.
- Historical context.
- Description of the road or infrastructure at that time.
- Construction, opening, closure, renaming or alteration events.
- Related historical and present-day entities.
- Sources, citations, licence and rights information.
- Evidence quality, unresolved questions and editorial review state.
- Images and maps with captions, dates, provenance and permitted reuse terms.
- Bibliographic references to relevant literary and cultural works, including the cited edition and exact passage location.
- Short, rights-reviewed quotations or attributed paraphrases, with a clear explanation of the work's relationship to the place.

Articles must distinguish contemporary evidence from later interpretation. An approximate date must never be displayed as an exact date.

### 3.1 Literary and cultural evidence

Literary works can provide valuable evidence of how a place was named, imagined, experienced or represented in a particular period. They are primary sources for what the work says, but are not automatically reliable evidence for every historical or geographic claim within the narrative.

For each literary reference:
- Verify the author, title, publication date and edition.
- Record publisher, year, ISBN or catalogue identifier where available.
- Record page, chapter or other passage location in that exact edition.
- Identify the real place or CMR entity and describe the relationship.
- Distinguish direct geographical mention, fictional setting, historical representation, author biography and later cultural association.
- Preserve the original language and wording of a quotation. Translations must identify the translator and edition.
- Check copyright and quotation rights before public display. Do not assume that a digitised or freely accessible text is in the public domain.
- Keep quotations short and use paraphrase when the exact wording is not essential.
- Corroborate historical claims with archival, archaeological, official or scholarly sources where appropriate.

A literary work can be linked to multiple geographic entities. Articles may link to mapped places where that relationship is verified, but must not imply that an author visited a place or that fictional characters travelled through real places.

Example for research validation, not a finished Wiki article:
- **Work:** *Memorial do Convento*, José Saramago, first published in 1982.
- **Mafra:** the novel's central historical setting, built around the royal promise and construction of the Franciscan convent. A short passage in the opening chapter refers to “um convento de franciscanos na vila de Mafra”. Verify the exact page against the edition cited before publication.
- **Azeitão:** the novel refers to the king recovering in “naqueles felizes campos de Azeitão”. A source citing the 27th Caminho edition (1998) gives page 113. Confirm the bibliographic details and passage against the exact copy used by CMR before publication.
- These references demonstrate two distinct place relationships in the same novel. They do not prove every narrative detail as historical fact.

### 3.2 Historical research methods and names

Build historical records from dated primary sources, historical maps and aerial photographs, newspapers, archaeological and architectural reports, academic research, legislation, oral testimony and field evidence. Compare independent sources and preserve uncertainty, conflicting accounts and failed searches. Oral testimony must retain attribution, consent and access conditions; it is evidence of a person's recollection, not automatic proof of every date or event.

Record historical place names and spellings with language, source, date or period, geographic entity and confidence. Keep historical names separate from current official names. See `docs/RESEARCH_AND_DATA_SOURCES.md` for the concise method list, source starting points and multilingual-name classifications.

## 4. Historical map

The map is a central feature, not a decorative illustration.

It should display the road network and infrastructure as they are known to have existed at the selected date or period. Depending on the evidence, map layers may include:
- Known routes and road corridors.
- Roman roads and associated sites.
- Medieval and early modern routes.
- Royal and state road networks.
- Historical road classifications and route numbers.
- Bridges, crossings, tunnels and milestones.
- Historic signage and road furniture.
- Rail, ferry and port connections where they explain road-network history.
- Construction, opening, closure and realignment events.
- Modern roads for contextual comparison.
- Dated historical aerial and satellite imagery where suitable source coverage and reuse rights exist.
- Historically documented signs and sign systems, displayed at their evidenced locations and valid periods.

### Timeline controls

Provide both:
- A draggable timeline or time slider for moving through years and periods.
- A manual date selector for entering or choosing a specific date.

The timeline should support year-level selection where exact dates are unavailable. It should also support broader named periods and event markers.

When the selected date changes:
- The map updates to the best-supported network state for that date.
- Historical article panels and event highlights update.
- The selected date remains visible.
- The interface indicates whether the map is complete, partial or illustrative for that period.

Do not interpolate a road's existence across a period unless evidence supports that continuity. If a road is only known to have existed between two approximate dates, display the uncertainty.

### Historical imagery

Those Old Times should allow users to inspect dated aerial and satellite imagery alongside the historical road and infrastructure layers. Imagery is a separate evidence layer, not a substitute for the dated historical network model.

- Offer imagery only for dates and geographic extents supported by an identified source.
- Show the image capture or survey date, source, resolution or scale where known, coverage, licence and known limitations.
- Distinguish capture date from publication, upload, processing and catalogue dates.
- Allow users to move through available imagery dates on a timeline. Do not imply continuous annual coverage when only isolated survey years exist.
- Allow comparison of two available dates using a split view or swipe divider, with a clear indication of each side's date and source.
- Preserve the selected historical network date separately from the imagery capture date. They may differ and must not be silently treated as identical.
- Support alignment and georeferencing quality labels. Warn when imagery is not accurately aligned or its spatial reference is uncertain.
- Do not infer road opening dates, signage installation dates or feature existence solely from an image. Treat visual observations as leads requiring corroboration.
- Do not derive or publish CMR geometry from imagery unless its licence and terms permit that use.

### Map interactions

- Select a road or feature to open its historical record.
- Open a Wiki article from the map.
- Open a historical location on the map from an article.
- Compare two selected dates or periods.
- Show a current-network outline for orientation, clearly distinguished from the selected historical state.
- Toggle layers by period, infrastructure type and evidence class.
- Toggle dated historical imagery independently of historical road, place and signage layers.
- Select a historically documented sign to open its record, image or drawing, source, evidence class and valid period.
- Display historical events and construction milestones.
- Zoom between local, regional, national and Iberian or overseas views when those geographic scopes are available.

## 5. Historical event catalogue

Provide curated events such as:
- Construction and opening of roads, bridges and tunnels.
- Creation or renumbering of road networks.
- Changes in road administration and classification.
- Major engineering works.
- Disasters and damage that caused route changes.
- Political and administrative changes affecting infrastructure.
- Expo 98-related works.
- Opening of major crossings and metropolitan links.
- Decommissioning, replacement or conversion of historic routes.

Each event needs a title, date or date range, location, description, related entities, sources, evidence state and map effect where applicable.

The timeline should make important events discoverable without overwhelming the map. Users should be able to filter events by period, location and category.

## 6. Historical signage

Historical road signs should be documented by country, period, legal framework and road authority where known. Where evidence establishes a sign's former location, Those Old Times should be able to display it on the historical map for its supported validity period. A sign's map position must describe the documented installation location, not the current location of a surviving museum object or archived photograph.

Each mappable sign should retain geographic position or area, positional accuracy, orientation and viewing direction where known, associated road/junction/approach, installation and removal date or date range, date precision, evidence source and confidence. Link the sign to its original photograph, official plan or standard where rights permit. If only a photograph without reliable location evidence exists, keep it as an unlocated historical record rather than inventing a map position.

Historical signage visibility must follow the selected historical date and the sign's supported validity interval. Approximate dates must be shown as approximate. Reconstructed signs must be visually distinct from documented surviving originals and documented historical depictions.

The experience may eventually include signage from:
- Portugal across different historical periods.
- Spain for Iberian comparisons and any separately approved geographic scope.
- Portuguese overseas territories, including Angola and Mozambique, where reliable evidence exists.
- Other historically relevant territories after individual research approval.

Do not assume that Portuguese signage was used uniformly across overseas territories. Record local standards, colonial administration, independent-era changes and local adaptations separately.

Every sign record should identify whether it is:
- A surviving original sign.
- A photograph or drawing of a historical sign.
- A design documented in an official standard or project.
- A reconstruction from reliable documentation.
- A hypothetical illustration.

Never present a reconstruction as an original artefact. Never present historical signage as current legal guidance.

## 7. Data model and relationship to CMR product areas

Use stable identifiers to connect historical records with present-day entities.

A historical feature should support:
- Historical entity ID.
- Related current CMR entity ID, if one exists.
- Valid-from and valid-to dates or date ranges.
- Event dates and date precision.
- Historical geometry and geometry confidence.
- Name and classification at the time.
- Source records and evidence class.
- Editorial and validation history.

Historical geometry must be stored as a dated state. It must not overwrite current geometry.

CMR Those Old Times may link to CMR What If? when a historical proposal, unrealised plan or cancelled project is relevant. They have different purposes:
- Those Old Times documents what existed or is historically evidenced.
- What If? documents proposals, cancelled projects, modified plans and other unrealised infrastructure.

A proposal that was never built must not be represented as an existing historical road. A road that existed and was later removed belongs in historical records.

## 8. Evidence, uncertainty and source policy

Use the words in [Data Standards](DATA_STANDARDS.md#status-words):
- **For each claim:** the evidence words. The citations show how many independent sources agree.
- **For each feature:** its state in time, with dates.
- **For pictures, signs and reconstructed geometry:** the label that says how they were made. In this document, "evidence class" means this label for visual material and the evidence words for claims.

"Approximate" describes how exact a location, date or extent is. Show the stated margin. The claim keeps its own evidence word.

Record source title, creator or authority, publication date, source date, archive or repository, licence or rights status, access date and relevant page or reference.

Prioritise archives, legislation, historical maps, public works records, archaeological research, academic publications, museums, municipal archives and contemporary photographs. Literary and cultural works are an additional source category for place representation and historical context. Record the exact edition and passage location, and corroborate factual claims independently where needed. User contributions may identify leads but require review.

Do not invent missing roads, dates, signage or historical details. Do not treat modern map imagery as evidence for historical geometry. Check reuse rights before reproducing maps, photographs, book extracts or documents.

## 9. Geographic expansion

Portugal is the first research and coverage priority, including mainland Portugal, the Azores and Madeira.

Potential later scopes:
- Spain and cross-border Iberian corridors.
- Angola.
- Mozambique.
- Cape Verde.
- Guinea-Bissau.
- São Tomé and Príncipe.
- Goa and other former Portuguese territories in India.
- Macau.
- East Timor.
- Other territories where Portuguese historical connections are relevant.

These are candidate scopes only. Each requires a separate source, language, chronology, administrative-history and data-rights assessment. The existence of a historical connection does not automatically approve a full country rollout.

## 10. User experience and visual direction

The interface should make the selected historical period immediately clear.

Core layout:
- Main historical map.
- Timeline along the bottom or in a dedicated panel.
- Date and period selector.
- Historical event markers.
- Contextual Wiki article panel.
- Layer and evidence controls.
- Compare-date control.

The timeline should be usable with touch, mouse and keyboard. Manual date selection must remain available for accessibility and precision.

Use distinct visual styles for:
- Verified historical geometry.
- Approximate or reconstructed geometry.
- Current infrastructure shown for context.
- Proposed or never-built infrastructure linked from What If?.

Do not rely on colour alone. Include labels, patterns, line styles and a clear legend.

## 11. Non-goals and safeguards

- This specification does not authorise implementation of CMR Maps or CMR Navigation.
- Historical map states must never enter active navigation or routing.
- Historical records must not overwrite current operational records.
- No complete historical coverage is promised for any period.
- Do not infer a road network from an illustrative historical map without traceable evidence.
- Do not assume that the same road classification, signage rules or administrative system existed across all periods.
- Do not treat overseas territories as one uniform historical category.
- Do not expand beyond the approved initial scope without project-owner approval.

## 12. Decisions requiring project-owner approval

The project owner must approve:
- The first historical pilot period and geographic area.
- The source and licensing policy for digitised historical maps and historical aerial/satellite imagery.
- The first satellite basemap provider and permitted usage model for CMR Maps.
- The final historical data model.
- The visual language for uncertain and reconstructed geometry.
- Any country or territory expansion beyond the approved Portugal scope.
- Any implementation start or major scope change.

## Aviation history

Include dated historical records of airports, aerodromes, airfields, heliports, runways, terminals, airlines, regional air links and abandoned aviation infrastructure where reliable evidence exists. Map each facility's geometry and operational period separately from its current state. Record openings, extensions, renamings, closures, transfers of ownership and redevelopment. Historical runways and facilities must never appear as current destinations or enter active navigation. See [Aviation, Aerodromes and Air Mobility Intelligence](domains/mobility/mobility-05-38-aviation-aerodromes-and-air-mobility-intelligence.md#38-aviation-aerodromes-and-air-mobility-intelligence).

## Historical territorial context

Historical coverage should include more than transport assets. Where credible dated sources exist, document changes to administrative boundaries, settlement footprints, land use, public buildings, schools, hospitals, markets, public spaces, industrial and agricultural areas, utilities at a public-interest level, environmental features, protected areas and major development projects. Preserve the date or period represented, source, map scale, uncertainty and historical terminology. Do not project current boundaries, service locations or land use backwards without evidence. Historical records must remain separate from current operational services and navigation. The wider territorial domain model is defined in the Territorial Context and Essential Services specification; this historical specification governs dated evidence and change over time.

## Historical multimodal networks

Historical coverage must extend beyond roads to railways, tramways, ports, ferry routes, airports, aerodromes, heliports, passenger and freight services, public transport and the settlements they connected. Record the opening, expansion, renaming, closure, abandonment and redevelopment of facilities and routes with dated evidence. Preserve historical route alignments and service periods separately from present-day networks. A historical airport, runway, railway or ferry route must never be treated as operational by current Navigation.

