# AML Drinking-Water Points Category Audit

Status: first category-led public-source pass across all 18 AML municipalities.

## 1. Scope

This audit covers public drinking fountains and other publicly accessible points intended to provide drinking water. It separates potable drinking-water points from ornamental fountains, historic water structures, animal-only equipment and explicitly non-potable sources.

The audit is a source-discovery and evidence assessment. It is not a complete facility census, a water-quality certification, a live operational feed or permission to acquire data.

## 2. Regional result

The first pass identified category-related evidence in **12 of 18 municipalities**, with different evidence strengths:

- One exact municipal drinking-fountain dataset: Cascais.
- One municipal water-feature dataset with public drinking-fountain evidence but unresolved feature classification: Lisboa.
- Six municipalities with official evidence of drinking-fountain facilities or equipment: Almada, Amadora, Loures, Odivelas, Setúbal and Vila Franca de Xira.
- Two municipalities with evidence requiring explicit exclusion or qualification: Barreiro has four named fountains officially classified as non-potable; Seixal has a drinking fountain in a dog park, with general human drinking use unconfirmed.
- Two municipalities with historical fountain evidence but no current potability confirmation: Palmela and Sintra.
- No category-specific public drinking-fountain source identified in this pass for Alcochete, Mafra, Moita, Montijo, Oeiras or Sesimbra.

These are municipalities with source evidence, not comparable counts of facilities. A missing source does not prove that a municipality has no drinking fountains.

## 3. Municipality findings

Detailed records are split by the existing discovery groups:

- [Priority A findings](aml-drinking-water-points-priority-a-findings.md): Lisboa, Cascais, Almada, Loures and Seixal.
- [Priority B findings](aml-drinking-water-points-priority-b-findings.md): Alcochete, Barreiro, Mafra, Montijo, Odivelas, Palmela and Sintra.
- [Priority C findings](aml-drinking-water-points-priority-c-findings.md): Amadora, Moita, Oeiras, Sesimbra, Setúbal and Vila Franca de Xira.

The priority labels reflect the original municipal discovery batches. They do not rank municipal service quality or coverage.

## 4. Cross-municipality assessment

### 4.1 Reusable geospatial data

- **Cascais** has the strongest exact municipal dataset: the linked Open Definition entry identifies CC BY 4.0 for data, with WGS84 and GeoJSON, GeoPackage, CSV and other formats. Dataset-specific attribution wording, feature dates and operational-state semantics remain to verify.
- **Lisboa** has a CC0 municipal water-feature dataset and public evidence of a georeferenced drinking-fountain network. Its GeoJSON resource metadata reports an unknown data-update date, 14 September 2016 metadata date, inactive datastore and unconfirmed source-file completeness. The ArcGIS water-elements layer was edited on 28 December 2026, but the layer mixes fountains, taps, wells, lakes and other water structures. The generic dataset must be reconciled with actual drinking-fountain features and potability evidence.
- **Vila Franca de Xira** has an official georeferenced water-structures inventory with individual records and coordinates. It mixes active fountains, historic structures and other water features; potability and reuse rights remain unresolved.
- No other reviewed municipality established a public drinking-fountain dataset or reusable GIS service with confirmed resource-level rights.

### 4.2 Strongest facility evidence

- **Loures:** municipal announcement reported approximately 300 fountains across schools, gardens and parks in 2019. This is a historical count and includes facilities that may not be freely accessible.
- **Amadora:** official municipal list names seven dual-use fountains; later notices describe additional dog-park facilities and planned inclusive installations.
- **Setúbal:** first inclusive municipal fountain inaugurated at Praça do Bocage in March 2026; ten were planned for the first phase, not all confirmed installed.
- **Almada:** official 2023 recommendation records existing park and garden fountains, while a 2026 public-health warning requires uncontrolled traditional sources to be treated separately.
- **Odivelas:** official maintenance guidance confirms drinking-fountain equipment is a municipal concern, but does not provide locations or a count.
- **Barreiro:** four Mata Nacional da Machada fountains are explicitly non-potable. Exclude from drinking-water mapping.
- **Seixal:** the identified Amora facility is a dog-park fountain. General public drinking use is not established.
- **Palmela and Sintra:** historical and heritage sources describe fountains, but current potable status is unknown.

These are evidence strengths, not rankings of the municipalities.

## 5. Required data attributes

Before a point can be shown as an operational drinking-water location, establish:

- Unique source and feature identifier.
- Exact coordinates, CRS and positional accuracy.
- Facility type: drinking fountain, bottle filler, tap, animal fountain, historic fontanário, ornamental fountain or other.
- Water source and potable status, supported by the responsible water entity or current signage.
- Public access conditions, opening hours and seasonal restrictions.
- Current operational state, temporary closure and last verified date.
- Maintenance responsibility and last maintenance/inspection date.
- Accessibility of the route, controls, drinking outlet and bottle-filling function.
- Animal-use facilities as a separate attribute.
- Source licence, attribution, export conditions and redistribution rights.
- Feature survey date, dataset update cadence and source version.

Do not infer potability from the words bebedouro, fonte, fontanário or chafariz alone. Do not infer availability from a historic record or a planned installation.

## 6. Product suitability

- **Wiki:** suitable for sourced descriptions of public fountains and historic water heritage, with explicit dates and water-quality uncertainty.
- **Maps:** only verified potable, publicly accessible and accurately located points should appear in the drinking-water layer. Keep non-potable and historical features in separate layers.
- **Navigation:** only points with current public access and reliable operational status should be recommended as hydration stops. Seasonal and temporary closures must be represented.
- **What If?:** service coverage and accessibility analysis require comparable point inventories and a defensible population or pedestrian-demand denominator. Current evidence is insufficient for regional coverage claims.

## 7. Next verification sequence

1. **Cascais:** confirm dataset-specific attribution wording, inspect the current GeoJSON/GeoPackage schema, feature dates, fountain types and operational-state fields.
2. **Lisboa:** reconcile the stale/incomplete GeoJSON resource metadata with the ArcGIS layer metadata and georeferenced drinking-fountain evidence; identify potable features, accessibility attributes, feature dates and any status fields. Do not query or import features without separate approval.
3. **Vila Franca de Xira:** classify the official water-structures inventory into active public drinking points, non-potable or unverified sources, animal facilities and historic features. Confirm reuse rights.
4. **Loures and Amadora:** verify whether the older counts and named installations remain current, distinguish school-only equipment from public facilities and identify any public GIS records.
5. **Setúbal:** verify delivery and exact locations of the ten planned installations, starting with the Praça do Bocage unit.
6. **Almada and Odivelas:** identify specific public points and current water-quality/maintenance responsibilities.
7. **Remaining six municipalities:** continue balanced discovery in Alcochete, Mafra, Moita, Montijo, Oeiras and Sesimbra, checking parks, beaches, sports facilities, public buildings and municipal GIS catalogues.
8. Compare all 18 municipalities using the same evidence thresholds. Do not allow the strongest open-data portal to dominate research time.

## 8. Research and approval boundary

This audit records public-source research only. No facility feature records were downloaded, queried in bulk, imported, cached, transformed or published. No provider was contacted and no credentials were used.

The findings do not authorise data acquisition, API integration, redistribution, public-facing availability claims, production use or deployment. Any such work requires separate source, licence, technical, privacy, security and owner-approval gates.

The [AML municipal category coverage matrix](aml-municipal-category-coverage-matrix.md) remains the canonical regional comparison. This audit owns the detailed drinking-water point findings.
