# Wiki Editorial and Content Governance Specification

**Status: Approved concept-stage requirements.** Editorial tooling and publication workflows require separate implementation approval.

Section 11 makes these requirements exact for the articles of the first Wiki (DEC-029, DEC-038 and DEC-039).

## 1. Purpose

Define how CMR Wiki content is researched, authored, reviewed, translated, published, corrected and maintained. Wiki content must remain evidence-led and linked to canonical entities without becoming an uncontrolled source of operational facts.

### 1.1 Boundaries with other areas

- **Articles about the past:** the Wiki owns every article, also about the past. [Those Old Times](THOSE_OLD_TIMES_SPECIFICATION.md) owns the dated map, timeline and events, and shows these articles.
- **Unbuilt projects:** [What If?](WHAT_IF_SPECIFICATION.md) owns the one record of an unbuilt project until the work is verified as open. Wiki articles link to that record, and the editorial rules in this document also apply to it.
- **Information that changes often:** in the pilot, the Wiki describes a service and links to the operator's official page. It shows no timetables, fares or alerts of its own.

## 2. Article model and templates

Provide templates for roads, junctions, bridges, tunnels, railways, stations, stops, operators, routes, airports, aerodromes, ports, settlements, administrative areas, public services, projects and historical subjects. Templates should define required fields, optional sections, source expectations, map relationships and domain-specific review.

Do not force unrelated entities into one generic article structure. Use shared metadata and domain-specific sections.

## 3. Evidence and citations

Factual claims must link to sources at claim or section level where practical. Record publisher, title, URL or stable identifier, publication date, access date, licence, relevant excerpt or evidence location and geographic/temporal scope. Distinguish primary sources, secondary research, user observations and interpretation.

A source reference must not imply that every statement in an article is supported by it.

### 3.1 Literary and cultural references

CMR Wiki should be able to document places, roads, landscapes, buildings, journeys and local traditions that appear in novels, poems, travel writing, memoirs, plays, songs and other published cultural works. These references add literary and cultural context to geographic entities. They must remain clearly distinguishable from evidence of present-day conditions or historical fact.

For each reference, record:
- Work title and original publication date.
- Author or creator.
- Work type, language and relevant edition.
- Publisher, publication year, ISBN or stable catalogue identifier where available.
- Exact page, chapter, canto, scene or other location in the cited edition.
- A short quotation or a clearly labelled paraphrase.
- The place or CMR entity referenced, with the relationship type.
- Whether the work describes a real place, fictionalises it, refers to it historically or uses it as an imagined setting.
- Context explaining why the reference matters to the place or article.
- Source used to verify the passage and bibliographic details.
- Copyright status, quotation basis, attribution and permitted display or reuse.

Use the edition actually consulted. Page numbers differ between editions and formats. If the exact edition or passage location cannot be verified, record the reference as provisional and do not invent a page number.

Quotations must be proportionate to the editorial purpose, accurately transcribed and attributed. Prefer short extracts and paraphrase where a quotation is unnecessary. Public availability of a book or digitised text does not grant permission to reproduce it. Before publication, assess copyright, applicable quotation exceptions, attribution and the intended use. Do not reproduce substantial passages, complete poems, song lyrics or protected illustrations without permission or a suitable licence.

A literary reference is evidence that a work contains a particular representation or mention. It does not independently prove that the described event happened, that a fictional event is historical, that a route existed as described or that a present-day facility is operating. Corroborate factual and historical claims with suitable primary or scholarly sources.

Where appropriate, connect one work to several places and one place to several works. Show the relationship in the Wiki article and, where useful, link to the corresponding map location. Do not imply that an author visited a place unless a reliable source establishes that fact.

### 3.2 Multilingual place names

Place articles may list verified names used in other languages, historical periods and relevant regional or minority languages. Store each form with its language code, name type (endonym, exonym, official/standardised variant, historical form, transliteration or informal form), source, date or validity period and verification status. Preserve original spelling and diacritics. Link every name to the correct geographic entity; do not conflate a city, municipality, district or region.

Use competent national naming authorities and language institutions where available. GeoNames and Wikidata may help discover variants but do not establish official status by themselves. Never generate or publish a place name through automatic translation alone. Keep verified names distinct from provisional, historical and informal forms.

## 4. Editorial lifecycle

Support draft, submitted, in review, accepted, published, needs correction, archived and rejected states. These are editorial steps, not evidence words. Record author, reviewer, dates, reason for change and affected entities. Safety-critical, legal, access and operational claims require domain-appropriate review.

Claims use the evidence words in [Data Standards](DATA_STANDARDS.md#status-words). "Disputed" describes a single claim, not a whole article. An article shows it when one of its claims is disputed.

## 5. Revisions and disputes

Keep revision history and compare changes. Allow disputed claims to preserve competing evidence and explain why no single interpretation has been accepted. Do not silently erase a superseded but historically relevant statement.

## 6. Translation and localisation

Link language versions to a canonical content identity while allowing language-specific terminology and examples. Track translation status and review date. A missing translation must not be generated and published as verified content.

## 7. Images and documents

Record creator, rights holder, licence, attribution, source, capture date and permitted uses. Do not copy images, maps or documents merely because they are publicly viewable. Provide redaction and privacy review for field photographs.

## 8. Quality controls

Run checks for broken links, missing citations, stale dates, duplicate articles, orphaned entities, invalid identifiers, inconsistent names and unsupported claims. Automated checks may flag content but must not approve factual claims.

## 9. Public contributions

Separate public suggestions from editorial authority. Provide correction requests, abuse reporting, contributor attribution controls and moderation. Do not expose private account details or unpublished evidence.

## 10. Dependencies

Depends on Data Foundation, Data Standards, Data Ingestion, Search, Territorial Context and Security. Literary and cultural references also depend on bibliographic verification, source rights review and Wiki editorial approval. Editorial policy, reviewer roles and publication rights require project-owner approval.

## 11. Articles of the first Wiki

These rules make sections 2 to 7 exact for the first Wiki. The owner approved them in DEC-029. Milestone [27-13](../prototypes/wiki-articles/README.md) tested many of them with made-up articles, and DEC-038 changed E10 and added E25 and E26. Real articles, pictures and translations are not tested yet. R1 to R26 are the rules of the [data slice](planning/27-07-data-slice.md).

### 11.1 Article families

| Family | Templates | Type in the slice |
|---|---|---|
| Roads | Road | Road |
| Crossings | Bridge, tunnel | Bridge, tunnel |
| Railways | Railway line | Railway line |
| Stations | Station | Station |
| Places | Settlement, administrative area | Settlement, administrative area |

- **E1.** An article is about one thing. A thing has at most one article, which can exist in several languages. A thing does not need an article.
- **E2.** A thing from the past uses the template of its type. Its first sentence says that it is closed or removed, and when. There is no separate "historical subject" template in this version.
- **E3.** A thing that never opened has no Wiki article. What If? owns its record (PB2). A list can still name it, such as an exit that never opened.
- **E4.** A town and a municipality with the same name are two things, with two articles that link to each other.

**Area:** the articles cover things in the [approved test area](planning/27-04-extent-and-sources.md), including things that cross its boundary. The [pilot scope](planning/27-11-pilot-scope.md) names the articles.

#### What each article contains

Every article needs these parts: title, type, introduction, key facts, at least one section, sources, date of the last review, and history of versions.

| Template | Must have | Can have |
|---|---|---|
| Road | State, municipality, points in order, start and end | Code, length, who manages it, bridges and tunnels on it, history |
| Bridge, tunnel | State, municipality, what it carries | Length, what it crosses, what it replaced, history |
| Railway line | State, municipality, stations in order | Length, who manages it, history |
| Station | State, municipality, its line | Code, platforms, who manages it, places it serves, neighbours in the list, history |
| Settlement | Municipality | Population by date, stations that serve it, other names, history |
| Administrative area | Level, the area above it, edition of the boundaries | Code, area, population by date, areas inside it, history |

- **E5.** If a required fact is not known, the article says "Unknown". It is never left out without a word.
- **E6.** An article needs at least one sourced statement beyond its name, type and place. Otherwise the thing stays a record without an article.

**Not in this version:** junctions, stops, operators, routes, airports, ports, public services and projects as articles, literary references, real maps, and timetables, fares or alerts. Section 2 keeps the full list for later.

### 11.2 Structure of an article

| Order | Part | Rule |
|---|---|---|
| 1 | Title | The official name in use, or the last one. |
| 2 | Notice | Counts the statements by evidence word. It is calculated. |
| 3 | Introduction | One to three sentences: what it is, where it is and its state. |
| 4 | Key facts | The same claims as in the text, stored once (R11). |
| 5 | Sections | Description, ordered list or population, history. An empty section is not shown. |
| 6 | Related articles | Worked out from relationships. |
| 7 | Sources | Each source once, with publisher, date, licence and date read. |
| 8 | Review and versions | Date of the last review, and a link to every version. |

- **E7.** Two articles in one language never have the same title. If two things share a name, the type is added, such as "Amostra (municipality)".
- **E8.** The text states only what its claims say. Opinions, guesses and advice to travellers are not allowed.
- **E9.** Every meaning that colour or a symbol shows is also written in words.

### 11.3 What readers see

| Case | In the article |
|---|---|
| Verified | A source number. The source opens in place and shows the evidence word. |
| Provisional | The same, with the word "Provisional" |
| Disputed | The word "Disputed", every position with its source, and why it is not settled |
| Unknown | "Unknown", and the reason if there is one |
| Without a source | "No source", in a draft or when a published claim lost its source. See E10. |
| Calculated | The word "Calculated" and the numbers it comes from |
| Corrected | The word "Corrected". It opens the earlier wording, the date and the reason. |
| "Cite only" source | The reference and CMR's own words. No copied text, tables or pictures. |

- **E10.** A claim without a source is not published (finding F3). If a published claim loses its source, it is marked "No source" at once, and the article changes to "needs correction". The claim then stays visible with its notice, and this does not stop the article from being built. The history of the claim shows whether it lost its source or never had one. A claim that never had one stays hidden.
- **E11.** One source for a whole list can be shown once above it. A row with another source shows its own.
- **E12.** "Corrected" is shown when the meaning was wrong. It stays until the claim changes again. A spelling correction appears only in the history (finding F6).

#### Pictures (gap DG12, finding F10)

- **E13.** A picture is shown only with all of these: creator, rights holder, licence, source, date if known, permitted uses, caption, a description for people who cannot see it, and a [label](DATA_STANDARDS.md#label-for-pictures-signs-and-reconstructed-shapes) that says how it was made.
- **E14.** An illustration or a reconstruction is never used as evidence for a claim. A photograph is checked for faces, number plates and other private details first.

An article does not need a picture.

### 11.4 Links between articles

| Link | From | To | Comes from |
|---|---|---|---|
| Up | Parish, municipality | The area above it | "is part of" |
| Place | Road, crossing, line, station, settlement | Municipality, or parish | "is in" |
| Carries | Bridge, tunnel | Road or railway line | "carries" |
| Serves | Station | Settlement | "serves" |
| Before and after | Bridge, for example | The thing it replaced | "replaces" |
| Order | Road, railway line | Each thing in its list | Ordered list |

- **E15.** A link points to the identifier and not to the title. A changed title breaks no link.
- **E16.** Each relationship is stored once. The link in the other direction is worked out (R6).
- **E17.** Old names, other names and codes lead to the article. If a name fits several things, the reader chooses from a list with the type and place of each one.
- **E18.** If a thing has no article, its name is plain text. Search still shows its name, type and municipality, and says that there is no article yet.
- **E19.** An article with a broken link is not published. A link to another website is a source or an operator's official page, and says where it leads.

### 11.5 Review and correction

The steps are those of section 4.

| From | To | Who decides | What is needed |
|---|---|---|---|
| Draft | Submitted | Author | Required parts are complete |
| Submitted | In review | Reviewer | The [automatic checks](planning/27-09-quality-checks.md) pass |
| In review | Accepted, draft or rejected | Reviewer | Every claim was compared with its source |
| Accepted | Published | Project owner | The [publication evidence](planning/27-08-article-families.md#9-publication-evidence-cmr-0080) |
| Published | Needs correction | Anyone in CMR | A reason |
| Needs correction | In review | Author | A new version |
| Published, needs correction | Archived | Project owner | A reason. The address says that the article was archived. |
| Rejected, archived | Draft | Project owner | A reason |

- **E20.** One person can check a claim and mark it "Verified" (gap DG15). The record shows who and when. Claude Code can write drafts and run checks, but it never marks a claim as verified, accepts an article or publishes one.
- **E21.** If the same person wrote and reviewed an article, the article says so.
- **E22.** Readers see when AI tools helped to write an article, and that a person reviewed it.
- **E23.** While an article needs correction, readers see a notice. A statement that could harm somebody is hidden at once, and the history records that it was hidden.
- **E24.** Text that must be removed for privacy or legal reasons is also removed from earlier versions. The history shows the date and the kind of reason, but not the text.
- **E25.** When a claim that several articles share is corrected, the history of every affected article records it. Milestone 27-15 tests this rule.
- **E26.** The day when each claim changed is stored, so that an old page can be shown exactly as it was. Milestone 27-15 tests this rule.

**Exception:** rule R25 of the [data slice](planning/27-07-data-slice.md) says that every earlier version can be shown exactly as it was. E24 is an exception to that rule.

**Languages:** claims, numbers, dates and sources are shared between languages. Only the words are translated. Each language version has its own review and date. A missing translation is named as missing and is never filled by an automatic translation.
