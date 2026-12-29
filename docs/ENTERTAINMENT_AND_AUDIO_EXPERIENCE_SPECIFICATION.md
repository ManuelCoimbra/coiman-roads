# Entertainment and Audio Experience Specification

**Status: Approved concept and requirements.** This document records the approved product direction. It does not authorise implementation, provider integration, paid services, content acquisition, public performance, background data collection or release.

## 1. Purpose and scope

CMR may connect mobility with music, spoken audio, local culture and entertainment discovery. The experience should help users find something to listen to, discover events and cultural destinations, and enrich road trips without compromising navigation safety or content rights.

The capability is shared across CMR Wiki, Maps, Navigation, What If? and Those Old Times. It reuses canonical places, events, accounts, preferences, notifications, routes, source provenance and accessibility models. It is not a separate mapping, event-location or identity platform.

## 2. Music services

- Provide a provider-independent media integration boundary.
- Prefer opening or handing off to an authorised provider app or native system media session.
- Where a provider explicitly permits it, support catalogue discovery, playlists, user-library access, playback control or recommendations within the provider's authorised scope.
- Require user authorisation and respect subscription tier, territory, device and account restrictions.
- Keep provider-specific capabilities and limitations visible. Do not promise feature parity across services.
- Do not scrape catalogues, extract audio, bypass DRM, copy recordings or build an unlicensed streaming catalogue.
- Recheck current provider developer terms, commercial-use rules and platform policies before each integration decision. Provider terms may change.

Apple MusicKit is a candidate for a future authorised integration, subject to current platform, entitlement and commercial requirements. Spotify is a candidate only after a fresh review of its API access, playback eligibility and developer policy. Its Web API playback controls have been documented as requiring Premium, and its policy page has displayed a future effective date of 7 January 2027. That future policy must not be treated as already effective on 29 December 2026. Revalidate it after its effective date and before implementation.

## 3. Podcasts and audiobooks

- Support discovery and hand-off to authorised podcast and audiobook providers.
- Allow users to save links or listening destinations where provider terms permit.
- Support local history, regional culture, geography, transport, education and travel-related content discovery.
- Preserve provider identity, content identifier, language, territory, availability and external destination.
- Do not host, copy, download, transcribe, cache or redistribute third-party audio without explicit rights.
- Resume-position synchronisation is provider-dependent and must not be promised unless supported by an authorised API.

## 4. Location-based audio guides

CMR may offer original or licensed audio guides linked to cities, regions, roads, heritage sites, museums, monuments, viewpoints, nature trails and other public destinations.

- Link each guide to canonical place and Wiki records.
- Support multilingual narration, transcripts, captions or text alternatives, adjustable playback and accessible controls.
- Connect historical narration to CMR Those Old Times and geographical or cultural explanations to CMR Wiki.
- Allow manual playback. Optional location-triggered playback must be opt-in and configurable.
- Explain trigger behaviour, radius and repeat rules. Avoid repeated or unexpected playback.
- Give navigation, hazard and emergency instructions audio priority. Pause or lower guide volume where platform capabilities allow.
- Offline storage is permitted only where the content licence explicitly allows it. Record expiry, territory, attribution and permitted use.
- Distinguish CMR-original content, commissioned content, public-domain works and third-party licensed content.

## 5. Radio and local audio directory

Provide a directory of Portuguese and international radio stations where reliable metadata is available. A station record may include name, location, language, broadcast area, programme or music categories, official website, verified frequency, authorised stream link, source and last verification.

- Prefer official station links and external playback.
- Do not retransmit, rebroadcast, record or redistribute streams without the required rights.
- Mark stream availability and frequency as unknown when not verified.
- Distinguish terrestrial frequency information from online stream availability.
- Respect geographic restrictions and station terms.

## 6. Entertainment and event discovery

Support discovery of:
- Concerts and live music.
- Festivals, fairs and local celebrations.
- Theatre, comedy, dance and performing arts.
- Cinema and film events.
- Museums, exhibitions and galleries.
- Sporting events and competitions.
- Nightlife and live venue programmes.
- Family activities, workshops and community events.
- Cultural, heritage and educational activities.

Each event record should preserve, where supplied:
- Stable source and event identifiers.
- Event title, description, category and language.
- Organiser and authoritative publisher.
- Venue, canonical place, entrance and geographic position.
- Start and end timestamps with timezone.
- Recurrence rules and individual occurrence identity.
- Announced, scheduled, updated, postponed, cancelled, completed or unverified state.
- Age restrictions, accessibility, admission conditions and ticket link.
- Source licence, publication time, retrieval time and last verification.

A listing does not establish that an event is proceeding, that tickets remain available, or that a user has admission rights. Ticket transactions and reservations remain with authorised providers unless separately approved and integrated.

## 7. Road-trip and journey experiences

Road-trip experiences may combine:
- Scenic route preferences and verified viewpoints.
- Cultural, historical and natural destinations.
- Optional audio guides and local stories.
- Music, podcast or audiobook hand-off.
- Events near a route or destination.
- Rest areas and journey breaks.
- Event-aware arrival and return planning.

Recommendations must respect route relevance, opening times, event validity, access restrictions, accessibility preferences and user-selected filters. Do not encourage unsafe stops or interaction while driving. Offline access applies only to CMR data and audio content with explicit offline rights.

## 8. Portuguese data sources and initial research register

Candidate sources include:

| Source | Potential use | Initial constraints |
|---|---|---|
| National Inventory of Festivals, Fairs and Pilgrimages, DGE | National and municipal festivals, fairs and pilgrimages | Confirm publication format, access, update process and reuse terms before ingestion. |
| Lisboa Aberta Cultural Agenda | Lisbon cultural events | JSON dataset; published as Creative Commons Attribution. Verify current resource metadata and attribution requirements. |
| Lisboa Aberta temporary public-space occupation | Licensed cultural, sports and other temporary events and spatial impacts | GeoJSON, CC0; reported weekly updates. It is an event-impact source, not a complete cultural agenda. |
| Viral Agenda API | Structured events, venues, organisers, artists and locations | API access and reuse terms depend on use. No assumption of free or unrestricted access. |
| vadi.agem | Event discovery across Portuguese regions | Provider claims broad coverage and an API. Verify access, accuracy, coverage and reuse terms. |
| Official venue, municipality and organiser feeds | Authoritative event and programme details | Source-specific format, licence and update frequency must be checked. |

Initial source links:
- DGE National Inventory announcement: https://areadocomerciante.dgae.gov.pt/noticias/a-direcao-geral-da-economia-dge-apresenta-aos-municipios-a-nova-plataforma-do-inventario-nacional-de-festas-feiras-e-romarias.aspx
- Lisboa Aberta Cultural Agenda: https://dados.cm-lisboa.pt/dataset/agenda-cultural-de-lisboa
- Lisboa Aberta temporary public-space occupation: https://dados.cm-lisboa.pt/dataset/ocupacoes-temporarias-de-espaco-publico
- Viral Agenda API: https://www.viralagenda.com/pt/info/viral-api
- vadi.agem: https://vadi.agem.pt/en/sobre

Do not infer national completeness from a national platform's existence or from a provider's coverage claim. Validate mainland, Azores and Madeira separately. Preserve source-specific coverage and gaps.

## 9. Rights, licensing and provider governance

Every audio or event source must record:
- Rights holder or publisher.
- Provider and applicable terms.
- Licence and permitted territories.
- Permitted display, linking, caching, transformation and redistribution.
- Playback, public performance and commercial-use permissions.
- Offline storage and expiry permissions.
- Attribution and branding requirements.
- User authorisation requirements.
- Source publication, retrieval and last-verification timestamps.

Private playback through a user's own authorised subscription is distinct from public performance in a CMR-operated venue, vehicle service or public installation. Public performance, background music, retransmission, radio broadcasting, commercial distribution and offline copying require their own rights assessment. SPA's published fee categories illustrate that public-use contexts can have distinct licensing treatment. Do not infer that a personal subscription grants CMR public-performance rights.

Reference: SPA 2026 Public Performance Minimum Fees, https://www.spautores.pt/wp-content/uploads/2026/01/SPAPublicPerformanceMinimumFees_2026.pdf. Recheck the current tariff and applicable collecting-society requirements before any public-use activity.

## 10. Safety, accessibility and privacy

- Navigation, hazard and emergency guidance take priority over entertainment audio.
- Driver-facing interfaces must follow Android Auto, Android Automotive OS and CarPlay restrictions.
- Do not expose detailed event browsing, text entry or media catalogue navigation while driving.
- Provide transcripts and accessible alternatives for audio-only information.
- Respect language, hearing, visual, cognitive and motor accessibility needs.
- Location-triggered playback must be opt-in. Process location only under the platform's approved privacy model and only to the extent required.
- Do not build listening-history profiling or behavioural advertising without separate approval and transparent user controls.
- User preferences, saved items and history must follow account, sync, deletion and retention rules in the canonical account and privacy specifications.

## 11. Platform coverage

| Capability | Phone | Tablet | Car display | Web | Desktop |
|---|---|---|---|---|---|
| Provider hand-off and basic media controls | Full where provider and OS permit | Full | Restricted native controls | Provider-dependent | Full where provider permits |
| Podcast and audiobook discovery | Full | Full | Limited, parked or voice-safe flows only | Full | Full |
| Audio-guide browsing and selection | Full | Full | No detailed browsing while moving | Full | Full |
| Audio-guide playback | Full | Full | Limited, safety-prioritised | Full | Full |
| Event discovery | Full | Full | Concise contextual information only | Full | Full |
| Radio directory | Full | Full | Preset or voice-safe access only | Full | Full |
| Guide and event authoring | Limited | Full | Not supported | Full | Full |

“Full” describes intended capability, subject to provider rights, platform APIs, device support, territory and user authorisation. It is not a guarantee of identical functionality.

## 12. Dependencies and ownership

- Places and event geometry: Places and Public Transport and Territorial Context specifications.
- Media and audio-guide experience: this specification.
- Journey relevance and safe playback: Navigation Experience and Distribution.
- Historical narration: Those Old Times.
- Cultural and geographical content: Wiki Editorial and Territorial Context.
- Accounts, saved items and preferences: Accounts, Synchronisation and Personalisation.
- Notifications: Notifications and User Preferences.
- Source rights and provenance: Data Standards, Data Ingestion and Research and Data Sources.
- Platform safety and accessibility: Application UX, Accessibility and platform-specific distribution rules.

## 13. Delivery sequence and approval gates

1. Establish canonical event, venue and media-reference data contracts. No provider ingestion is implied.
2. Validate Portuguese event sources, resource licences, geographic coverage and update frequency.
3. Design discovery, saved-item and road-trip journeys.
4. Evaluate provider hand-off and native media-session capabilities on each target platform.
5. Create CMR-original audio-guide pilot content only after editorial, rights and production approval.
6. Evaluate direct music, podcast, audiobook or radio integrations individually against current provider terms.
7. Consider offline audio, public performance, ticket transactions or commercial distribution only through separate explicit approval.

The project owner must separately approve implementation scope, provider integrations, paid services, content acquisition, personal-data processing, public performance, offline redistribution and release. This specification approves the concept and requirements only.

## 14. Acceptance criteria

- Every event and venue links to canonical place identifiers and retains source provenance.
- Event states, timestamps, timezone, coverage and verification are visible and unambiguous.
- No source is ingested or redistributed without a documented rights assessment.
- Provider capabilities are represented accurately and do not imply unsupported playback or subscription entitlements.
- Navigation and emergency audio always receive priority in supported vehicle contexts.
- Driver-facing interfaces comply with the applicable platform rules.
- Audio guides provide accessible text alternatives and clearly state language and content ownership.
- Location-triggered playback is opt-in and has repeat and interruption controls.
- Offline audio is unavailable unless explicit offline rights are recorded.
- Event discovery reports geographic gaps and does not claim complete national coverage without evidence.
- Provider failure, stale data and unavailable streams are presented as such, not as confirmed availability.

## Health alert audio interoperability

Entertainment audio must yield to authorised health alerts when the user has enabled the relevant integration and the platform permits it. The proposed Driver Health Audio Bridge is specified in `HEALTH_AND_MEDICAL_DEVICE_INTEGRATION_SPECIFICATION.md`.

Use platform-supported audio focus, ducking, pause and resume. Preserve navigation and emergency priority. Never promise that a provider stream resumes unless the platform confirms it. Health announcements must identify the source context, avoid exposing sensitive details to passengers by default and follow user-configured privacy settings. This does not authorise a medical provider integration or a CMR streaming service.
