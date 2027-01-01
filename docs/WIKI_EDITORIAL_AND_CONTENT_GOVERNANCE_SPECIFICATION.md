# Wiki Editorial and Content Governance Specification

**Status: Approved concept-stage requirements.** Editorial tooling and publication workflows require separate implementation approval.

The [first article families and editorial rules](planning/27-08-article-families.md) make these requirements exact for the first Wiki work (DEC-029). They move here after the test in 27-13.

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
