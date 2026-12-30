# AML Waste and Recycling: Priority C Findings

**Municipalities:** Oeiras, Amadora, Vila Franca de Xira, Sesimbra, Setúbal and Moita.  
**Research date:** 30 December 2026.

## Oeiras

- **Evidence:** R. The exact [Equipamentos de Recolha - Indiferenciado](https://dados.gov.pt/pt/datasets/indiferenciado/) record describes locations and characteristics of public residual-waste collection equipment. It declares CC0.
- **Freshness:** record last updated 27 November 2017. Temporal coverage and update frequency are missing. Treat it as stale until the current municipal layer is verified.
- **System:** Câmara Municipal de Oeiras is lower-tier collection; Tratolixo is upper-tier treatment, according to the [AML responsibility table](https://www.aml.pt/iniciativas/gestao-de-residuos-solidos/).
- **Next check:** establish whether a current municipal source layer replaces the 2017 record. Provider contact requires separate approval.

## Amadora

- **Evidence:** P. The municipality provides an Ecocentro at Carenque for paper/cardboard, glass, packaging, electrical/electronic equipment, wood packaging, green waste, bulky household waste, small quantities of construction waste, batteries and oils. [Municipal ecocentre information](https://www.cm-amadora.pt/pt/territorio/informacao-geografica/286-conteudos/territorio/ambiente/r-l-u/8808-residuos-valorizaveis-ecocentro-novo.html).
- **Mobile facilities:** from September 2025, the municipality reports two Maxi mobile ecocentres and 18 Mini units. It names three Mini locations in each of the six parishes. Accepted materials vary by equipment size. [Municipal mobile ecocentre directory](https://www.cm-amadora.pt/pt/territorio/ambiente-novo/residuos-e-limpeza-urbana/9779-ecocentros-moveis.html).
- **System:** Amadora is lower-tier collection municipality and Valorsul upper-tier treatment system.
- **Limitations:** named locations do not establish an openly licensed downloadable dataset, current occupancy or service status. Maxi units' current stops/schedule require verification.
- **Next check:** determine whether the municipal portal provides machine-readable coordinates and an explicit reuse licence.

## Vila Franca de Xira

- **Evidence:** P/H. The municipality is responsible for urban-waste collection and transport, with Valorsul handling treatment. [Municipal waste service page](https://www.cm-vfxira.pt/viver/ambiente/residuos).
- **Mobile ecocentres:** the [mobile ecocentre page](https://www.cm-vfxira.pt/viver/ambiente/residuos/ecocentros-moveis) lists two itinerant units and scheduled stops. The [other waste collection page](https://www.cm-vfxira.pt/viver/ambiente/residuos/recolha-de-outros-residuos) was updated 7 October 2026.
- **Dated counts:** a 2021 service specification lists 960 surface selective containers across named parishes. A 2015 PAPERSU lists 1,164 surface ecopoints and 466 semi-underground/underground mixed or selective units. Keep these as separate snapshots; neither is a current count. [2021 specification](https://www.cm-vfxira.pt/cmvfxira/uploads/document/file/3680/pt_11_servicos_de_lavagem.pdf); [2015 PAPERSU](https://www.cm-vfxira.pt/cmvfxira/uploads/writer_file/document/11539/papersu_vf.pdf).
- **Limitations:** Valorsul directs users to the municipality for ecopoint locations in Vila Franca de Xira. No exact current open ecopoint dataset was verified. Mobile stops are time-bounded, not permanent.
- **Next check:** inspect the current municipal location service and reconcile fixed-container inventory with dated contract snapshots.

## Sesimbra

- **Evidence:** P. The [Amarsul installations directory](https://www.amarsul.pt/pt/contactos/instalacoes/) lists the Ecocentro de Sesimbra at Pinhal do Cabedal, with coordinates and hours. The municipal [service specification](https://servicosonline.cm-sesimbra.pt/servicos-airc/GetRes.asp?docPop=ES_33+-+Pedido+Recolha+de+Monos.pdf) describes free delivery of bulky items and electrical/electronic equipment under volume limits, appointment-based municipal collection and the Amarsul-managed ecocentre.
- **Limitations:** no exact reusable ecopoint/container dataset was identified. Verify current access rules before using published hours or accepted streams.
- **Next check:** compare municipal and Amarsul location sources and check for a documented municipal geospatial layer.

## Setúbal

- **Evidence:** P. The municipal 2025 [Climate Action Plan](https://www.mun-setubal.pt/wp-content/uploads/2025/09/05_Delib.-17-2025-AM_Delib.-CM-164-2025-Plano-Municipal-de-Acao-Climatica.pdf) describes more than 400 ecopoints, around 50 single-stream container locations, and collective plus door-to-door selective collection. It directs users to the SMS map for ecopoint locations.
- **System:** SMS Setúbal is identified by AML as lower-tier municipal service; Amarsul is upper-tier treatment.
- **Limitations:** these are dated report figures, not a verified current inventory. The SMS map has not been inspected for machine-readable export or reuse terms.
- **Next check:** inspect the SMS map and verify whether door-to-door coverage is published separately.

## Moita

- **Evidence:** P/H. Moita belongs to the Amarsul system. The [Amarsul installations directory](https://www.amarsul.pt/pt/contactos/instalacoes/) lists the Ecocentro da Moita in Alhos Vedros with address, coordinates and hours.
- **Dated operational baseline:** the municipal [PAPERSU report](https://www.cm-moita.pt/cmmoita/uploads/writer_file/document/8489/memoria_descritiva_papersu_moita.pdf) describes 1,697 residual-waste containers; 589 ecopoints with reported 86% accessibility; 30 used-oil containers; 32 textile containers; six points for electrical/electronic equipment, batteries and lamps; two Eletrão points; and four mobile ecocentre collection points. The technical baseline refers to 2022/2023 service data and includes projections. These are not current verified counts.
- **Limitations:** no complete public geospatial inventory or exact reuse licence was established. The 86% accessibility figure's denominator and method need checking before comparison with other municipalities.
- **Next check:** inspect current municipal/Amarsul maps and verify which reported service counts remain valid, with exact source dates and definitions.
