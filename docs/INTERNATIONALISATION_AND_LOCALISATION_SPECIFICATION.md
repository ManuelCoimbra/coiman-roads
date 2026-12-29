# Internationalisation and Localisation Specification

**Status: Approved concept-stage requirements.** Language coverage and regional legal content require separate research and approval.

## 1. Purpose

Prepare CMR for multilingual interfaces and country-specific transport, address, legal and cultural information without embedding Portugal-specific assumptions in shared application logic.

## 2. Language separation

Treat interface language, content language, search language, navigation voice language and preferred source language as separate settings. Provide explicit language selection and predictable fallback. Never silently change voice language or regional variant during an instruction.

## 3. Regional formats

Support locale-specific dates, times, calendars, number formats, decimal separators, currencies, distances, speeds, temperatures, addresses and telephone formats. Store canonical machine values independently of display formatting. Use correct time zones and daylight-saving rules for each location and service.

## 4. Terminology

Maintain reviewed glossaries for road classifications, signs, public transport, accessibility, legal terms, fares and infrastructure. Distinguish European Portuguese from Brazilian Portuguese. Preserve official names in their original form and provide translated display labels where appropriate.

## 5. Country-specific rules

Represent traffic laws, access restrictions, toll systems, emissions zones, vehicle classes, public transport fare rules, emergency numbers and road signage as jurisdiction-specific datasets with effective dates and authoritative sources. Do not generalise Portuguese rules to Spain or other countries.

## 6. Translation workflow

Use stable message identifiers, context notes, plural rules, variable-safe formatting, translation status and reviewer approval. Test truncation, text expansion, right-to-left layout if later supported, voice pronunciation and screen-reader output.

Machine translation may assist drafting but must not publish legal, safety-critical or navigational content without review.

## 7. Search and voice

Support local names, aliases, accents, transliteration where appropriate and pronunciation metadata. Voice packs need versioned scripts, regional review and explicit compatibility with interface terminology.

## 8. Expansion readiness

Country expansion requires a country pack covering administrative geography, road rules, transport operators, data licences, address formats, languages, legal review and coverage quality. Internationalisation infrastructure does not itself approve a new country launch.

## 9. Dependencies

Depends on Search, Wiki Editorial, Navigation Voice, Data Standards, Product Requirements and country coverage plans.
