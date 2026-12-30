# CMR Maps Basemaps and Historical Imagery Specification

**Status: Proposed requirements for project-owner review. This document does not authorise implementation, imagery acquisition, provider contact or paid services.**

This document owns selectable map basemaps, satellite imagery, imagery-source governance and the relationship between current map imagery and historical imagery in CMR Those Old Times.

## 1. Purpose and product boundaries

CMR Maps should offer a conventional cartographic basemap and a satellite imagery basemap. Users should be able to switch between them without losing map position, selected features, route context or supported overlays.

CMR Those Old Times should provide a separate historical imagery experience using dated aerial photographs, orthophotos and satellite imagery where sources exist and usage rights permit. Its historical imagery timeline complements the historical network timeline; it does not replace it.

Keep three concepts distinct:
- **Current satellite basemap:** a current or latest-available imagery layer used for geographic context.
- **Historical imagery:** a dated image or mosaic representing a specific capture period and coverage.
- **Historical map state:** CMR's evidence-based representation of roads, signs, places and infrastructure that existed during a selected period.

The imagery date and historical map date are independent. They may differ and must both remain visible.

## 2. Current basemap selection

CMR Maps should support:
- Standard vector/cartographic basemap.
- Satellite imagery basemap.
- A clearly labelled hybrid presentation where imagery is combined with legible labels and selected contextual overlays, if source terms and cartographic quality permit.
- A simple basemap selector that does not obscure map content.
- Preservation of zoom, bearing, pitch, selected entity and active route when switching basemaps, where technically supported.

Roads, place labels, administrative context, attribution, current navigation overlays and accessibility information should remain legible when enabled over imagery. Users must be able to disable overlays that obscure the imagery.

Satellite imagery is contextual visual material. It is not automatically authoritative for road access, lane count, legal restrictions, property boundaries, road condition, sign meaning or current operational status. Do not derive routing topology or precise feature geometry from imagery without a separately approved method and suitable evidence.

## 3. Imagery source and rights governance

Before using an imagery provider or dataset, record and review:
- Provider, product, dataset and exact service/resource identifier.
- Geographic coverage and exclusions.
- Capture date or date range, publication date, processing date and catalogue date separately.
- Spatial resolution, pixel size or map scale where supplied.
- Coordinate reference system, tile scheme, projection and known alignment accuracy.
- Licence and applicable service terms.
- Display, attribution, caching, offline storage, derivative-work, digitisation, redistribution and commercial-use permissions.
- Update cadence, historical archive depth, retention and service availability.
- Rate limits, authentication, API requirements, usage quotas and cost.
- Cloud or third-party processing and any data transfer implications.
- Known gaps, cloud cover, seasonal limitations, image seams and positional distortions.

Publicly viewable imagery is not automatically reusable. Google Maps Platform content accessed by a customer whose billing account address is in the EEA is governed by the [Google Maps Platform EEA Terms of Service](https://cloud.google.com/terms/maps-platform/eea), subject to the stated legacy-integration exception. Section 3.3.2 prohibits scraping and caching except where service-specific terms permit it, and prohibits creating content from Google Maps Content. Its examples expressly include tracing or digitising roads and buildings from the Maps JavaScript API Satellite basemap or Street View imagery. These terms were checked on 30 December 2026 and may change.

Do not assume that the Google Maps Platform EEA terms automatically govern every standalone Google Earth product or third-party imagery collection. Assess the exact product, agreement, imagery source and intended operation separately. Until that review is complete, CMR must not scrape, copy, cache, trace or derive CMR geographic data from Google imagery. The similarity to Google Earth's historical imagery interaction is a product-experience reference, not permission to use Google's imagery or services.

Prefer authoritative public-sector or appropriately licensed sources where coverage, quality and rights meet the use case. Do not assume that a public portal, WMS, WMTS, XYZ tile endpoint or downloadable image grants caching, offline or derivative rights.

Provider contact, account creation, credentials, paid subscriptions, bulk imagery acquisition and production integration require separate project-owner approval under the supervised workflow.

## 4. Historical imagery catalogue

Each historical imagery collection or scene should preserve, where available:
- Stable CMR imagery record identifier.
- Publisher, provider, collection and source record identifier.
- Source URL or service endpoint reference.
- Capture date or date range and date precision.
- Publication, processing, upload and retrieval dates.
- Geographic footprint and coverage gaps.
- Resolution or scale.
- CRS, projection and georeferencing method.
- Positional accuracy or known alignment limitations.
- Image type, such as aerial photograph, orthophoto, satellite scene or derived mosaic.
- Licence, attribution and permitted operations.
- Cloud cover, seasonal conditions, image quality and other known limitations.
- Transformation, reprojection, stitching, colour correction or other processing history.
- Verification status and reviewer history.

Do not label an image with its catalogue update date as if it were the capture date. If only a year or approximate range is known, display that precision. If capture date is unknown, say so.

A mosaic may combine imagery captured on different dates. Preserve per-area or per-source date information when available. Do not present a mosaic as one uniform-date image if its components have different capture periods.

## 5. Historical imagery timeline and comparison

Those Old Times should provide:
- A timeline or date selector showing available imagery dates for the current map extent.
- A clear indication of gaps where no imagery is available.
- Filters for imagery type, source and date range.
- A selected imagery date label and source attribution.
- A comparison mode for two available imagery dates, using a split-screen or swipe divider.
- Independent controls for historical map date and imagery date.
- A visible indication when imagery is approximate, misaligned, incomplete or from a broad capture period.
- A way to return to the historical road-map view without imagery.

Do not imply annual or continuous coverage when sources contain only isolated survey years. Timeline positions must reflect actual available dates, not interpolated imagery.

When users compare dates, preserve equivalent map extent and scale where possible. If source resolution or coverage differs, communicate that difference. Do not silently stretch, sharpen or resample imagery in a way that suggests greater detail or accuracy than the source provides.

## 6. Historical map and signage integration

Historical imagery should be independently toggleable from dated historical roads, settlements, infrastructure and signage. The selected historical map date must not automatically change to match an imagery capture date.

Historical road signs may appear on the map only where evidence supports their former location and relevant period. Each mapped sign should link to its historical signage record and, where permitted, its photograph, official plan or technical standard.

Distinguish:
- The sign's former installation location.
- The current location of a surviving sign or museum artefact.
- The location where a historical photograph was taken.
- A sign design documented in a standard but not proven to have been installed at a specific location.

An unlocated photograph or design must not be assigned a guessed map position. Record orientation, road approach, positional accuracy, date range and confidence where known. Display signs only for supported validity periods. Reconstructed designs must look different from documented surviving originals and contemporary photographic evidence.

Imagery may help identify research leads for historical sign locations or road changes. It does not alone prove sign wording, legal status, installation date or road classification.

## 7. Relationship to CMR products

- **CMR Maps:** owns current basemap selection, satellite presentation, overlays and map interaction.
- **CMR Those Old Times:** owns the dated historical imagery experience, historical map date, comparison timeline and historical signage presentation.
- **CMR Wiki:** may link to imagery records and embed map views with selected dates, subject to rights and attribution.
- **CMR Navigation:** may use only approved current basemaps and operational overlays. Historical imagery and historical signage must never enter live navigation or imply current road conditions.
- **CMR What If?:** may compare proposed infrastructure with dated imagery as contextual evidence, but imagery does not validate whether a proposal was approved or built.

Use shared stable imagery and entity identifiers. Do not create duplicate imagery catalogues for each product.

## 8. Performance, accessibility and offline behaviour

Imagery can consume substantial bandwidth, storage and rendering resources. Define image resolution and tile selection based on viewport, zoom, device capability and measured performance. Avoid downloading high-resolution imagery outside the visible or explicitly selected area.

Provide loading, unavailable, attribution and source-date states. Keep map controls keyboard- and touch-accessible. The timeline and comparison divider must support keyboard operation and assistive technologies. Do not communicate date, evidence or image-quality differences through colour alone.

Offline availability is permitted only where source terms allow local storage and offline use. Any offline imagery package needs an explicit geographic extent, date/source selection, storage estimate, retention policy and owner approval. Do not silently cache provider imagery beyond permitted limits.

## 9. Validation and acceptance criteria

Before approving an imagery source or implementation scope, verify:
1. Source identity, exact terms and permitted use.
2. Capture dates and geographic coverage.
3. CRS, resolution and alignment quality.
4. Attribution and visible source/date disclosure.
5. Current versus historical imagery separation.
6. Historical map-date independence from imagery date.
7. Comparison behaviour when dates, resolutions or footprints differ.
8. No unsupported feature extraction or inferred road/sign claims.
9. Performance, bandwidth, storage and offline constraints.
10. Accessibility and failure states.

A source that fails rights or provenance review must not be integrated, even if its visual quality is high.

## 10. Approval boundary

This specification records a product direction for review. It does not authorise:
- Selecting or subscribing to a paid imagery provider.
- Contacting imagery providers or requesting access.
- Creating provider accounts or credentials.
- Bulk downloading, caching, importing, processing or redistributing imagery.
- Deriving or publishing geographic features from imagery.
- Production integration, public release or offline imagery distribution.

Each activity requires the relevant separate approval and must pass the applicable source, licensing, privacy, security, storage and implementation gates.
