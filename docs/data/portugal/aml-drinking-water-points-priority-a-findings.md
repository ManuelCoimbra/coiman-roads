# AML Drinking-Water Points: Priority A Findings

Research group: Lisboa, Cascais, Almada, Loures and Seixal.

## Lisboa — Georeferenced water features and public drinking fountains

The municipal open-data record **Elementos de Água** is declared CC0 and provides a GeoJSON resource. Its description says it identifies water-point locations by type. The underlying ArcGIS source is linked from the catalogue. A cartographic project document describes selecting the Bebedouro typology from this layer, confirming that drinking fountains are a subset of the broader water-feature dataset.

A 2024 investigation citing municipal open data reported 411 georeferenced public drinking fountains, including approximately 200 installed through the Rede de Bebedouros de Lisboa. It reported that 49% were suitable for reduced mobility. The investigation also noted that the data did not expose working/failed status or enough detail to distinguish equipment models. A September 2026 Assembleia Municipal recommendation confirms that geospatial information exists through CML Geodados and third-party tools, while calling for a clearer public map and operational-status information.

- Dataset rights: CC0 declared for the water-feature dataset in the existing municipal audit.
- Resource: GeoJSON identified; exact feature-to-fountain classification and field semantics need inspection.
- Potability: the public drinking-fountain network is described as supplied by EPAL's public network. Do not assume every generic water feature is potable.
- Resource metadata: the [GeoJSON resource record](https://dados.cm-lisboa.pt/dataset/elementos-de-agua/resource/2daf5d1f-76d7-48cd-9c1d-47b8e69e4866) reports data last updated unknown, metadata last updated 14 September 2016, datastore inactive and source-file completeness unconfirmed. The ArcGIS layer reports a service data last-edit timestamp of 28 December 2026. This is not a feature survey date.
- Freshness: individual feature survey dates and operational status remain unresolved.
- Accessibility: secondary reporting gives an approximate 49% reduced-mobility figure; verify field definitions and current state.
- Sources: [Elementos de Água dataset, CC0 and GeoJSON](https://dados.cm-lisboa.pt/dataset/elementos-de-agua); [cartographic project documenting selection of the Bebedouro typology](https://dados.cm-lisboa.pt/dataset/c9699bc1-bbd5-49c7-a234-3fdeeff0b738/resource/b576c939-11bf-4c4b-8a3a-435e942081f9/download/2---relatoriociclisboa.pdf); [2024 investigation of Lisboa and Cascais fountains](https://lisboaparapessoas.pt/2024/08/27/bebedouros-cidade-lisboa-cascais/); [Assembleia Municipal recommendation, 16 September 2026](https://www.am-lisboa.pt/503500/1/029011,000159/index.htm); [community interface using CML Geodados](https://bebedouros.pt/).

**Assessment:** strong candidate for later resource-level verification. Keep ornamental water features separate from potable public drinking fountains. The public dataset's actual layer identity, schema, coordinates, feature dates and operational status need confirmation.

## Cascais — Exact municipal drinking-fountain dataset

The municipal open-data portal publishes the dataset **Bebedouro**, described as geographic data for municipal drinking fountains.

- Licence: the linked Open Definition CC-BY entry identifies CC BY 4.0 for data. The dataset-specific attribution wording remains to be confirmed.
- Source: GeoCascais.
- CRS: WGS84, EPSG:4326.
- Formats: GeoJSON, JSON, CSV, GeoPackage, KML, Shapefile and DXF.
- Publisher and maintainer: Câmara Municipal de Cascais.
- Resource metadata: GeoJSON resource last updated 30 December 2026; GeoPackage resource also lists a 30 December 2026 update. Both report datastore inactive. The GeoJSON resource has a preview; the GeoPackage does not.
- Operational status, feature survey dates and maintenance cadence: not established by the catalogue record.

A 2024 investigation says Cascais provides a public map with fountain type, inclusive design, bottle-filling taps and animal bowls, and that the map is maintained with a public correction form. The municipality and Água de Cascais share responsibility for the infrastructure.

- Sources: [Cascais Bebedouro dataset](https://dadosabertos.cascais.pt/pt_PT/dataset/geocascais-bebedouro); [GeoCascais](https://geocascais.cascais.pt/); [2024 investigation and map description](https://lisboaparapessoas.pt/2024/08/27/bebedouros-cidade-lisboa-cascais/).

**Assessment:** strongest AML candidate for a reusable drinking-fountain layer. Confirm the exact attribution wording, fields, feature dates and operational-state semantics before any acquisition or production use.

## Almada — Existing fountains, but quality warning for uncontrolled sources

A 2023 Assembleia Municipal recommendation states that some drinking fountains already existed, especially in city parks and gardens. It proposed a modern, inclusive municipal network and georeferencing of all fountains and bottle-filling points. The recommendation is evidence of existing facilities and a perceived need for improvement, not proof that the proposed network was implemented.

In July 2026, SMAS Almada advised the public not to consume water from wells, boreholes, mines, fontanários or other sources whose quality is not regularly controlled. This warning must be applied to uncontrolled traditional sources; it does not establish that every piped municipal drinking fountain is unsafe.

- Exact locations, counts, potable status by feature, operational state and reusable GIS resource: not established.
- Sources: [Assembleia Municipal recommendation, 28 June 2023](https://www.am-almada.pt/wp-content/uploads/2024/04/280723.BebedourosemAlmada.AM_.Recomendacao.pdf); [SMAS warning, 10 July 2026](https://www.cm-almada.pt/recomendacao-da-unidade-local-de-saude-sobre-a-utilizacao-de-agua-de-origem-nao-controlada).

**Assessment:** official evidence of existing park and garden fountains. Do not classify unnamed traditional fontanários as potable. A location-by-location water-quality and supply-source check is required.

## Loures — Broad historical count and named park provision

A municipal campaign announced in March 2019 that approximately 300 drinking fountains existed across the municipality, distributed among schools, gardens and parks. The same campaign promoted tap water and stated that the public supply was of good quality at that time.

A municipal page for Quinta dos Remédios in Bobadela lists a drinking fountain in a public picnic area and gives park opening hours. A municipal public-service portal also accepts reports about damaged drinking fountains and fountains, showing an operational maintenance-reporting category.

- Count: approximately 300, reported in 2019; not a current verified count.
- Coverage: includes schools, gardens and parks, so not every point is necessarily freely accessible to the public at all times.
- Exact point locations, dataset, licence, feature dates and operational status: not established.
- Sources: [Loures tap-water campaign, 22 March 2019](https://www.cm-loures.pt/noticia.aspx?displayid=6060); [Quinta dos Remédios](https://www.cm-loures.pt/AreaConteudo.aspx?DisplayId=996); [municipal maintenance reporting](https://balcaounico.cm-loures.pt/Modal.aspx?Admin=1&DisplayId=58).

**Assessment:** strong evidence of substantial provision, but the count is old and mixes public parks with school facilities. Seek a current municipal inventory and access classification.

## Seixal — Animal-park drinking equipment, not a general public network

The municipal page for Parque Canino de Amora identifies drinking fountains in the dog park. The facility is open daily from 08:00 to 23:00. The 2020 inauguration notice also describes the fountains as part of the animal recreation facility.

- Location: Rua Raúl Proença, Amora.
- Intended users: dog-park users and their animals. The page does not specify whether the fountain is designed or approved as a general human drinking-water point.
- Potability, maintenance date and public GIS dataset: not established.
- Sources: [Parque Canino de Amora](https://www.cm-seixal.pt/equipamento/parque-canino-de-amora); [municipal inauguration notice, 15 January 2020](https://www.cm-seixal.pt/noticia/municipio-do-seixal-tem-um-novo-parque-canino).

**Assessment:** retain as an animal-park water facility lead. Do not count it as a verified general-purpose public drinking fountain without confirming its design and water-supply status.
