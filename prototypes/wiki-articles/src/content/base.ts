// Everything here is made up. It comes from docs/planning/27-07-made-up-examples.md and
// docs/planning/27-08-example-articles.md, with the article text translated into Portuguese.
import type { Article, Claim, Content, EarlierClaim, Evidence, Field, Ref, Relation, Version } from "../model";

export const ID = {
  district: "pdfcw-r7fmf", amostra: "mxr4m-hwpm4", parish: "6hyxx-t5bbq", town: "p88yj-wdzdy",
  road: "c5qxs-kg93f", oldBridge: "4bg7a-secaa", bridge: "39r7z-c5sqd", line: "nk9hy-0253d",
  station: "wbjfs-7cby5", halt: "qnp13-g19bk", closedTunnel: "dztqh-55t6j", tunnel: "t3vne-8k2rd",
};

/** "S2, página 3; S8, parágrafo 1" becomes two references. */
export const refs = (text: string): Ref[] =>
  text ? text.split("; ").map((r) => ({ source: r.slice(0, r.indexOf(",")), place: r.slice(r.indexOf(",") + 2) })) : [];

const REVIEWER = "revisor de exemplo";
export const common = (id: string, thing: string, from: string, to: string, evidence: Evidence, source: string, on = "2026-01-07") => ({
  id, thing, from, to, evidence, refs: refs(source),
  ...(evidence === "Unverified" || evidence === "Unknown" ? {} : { checked: { by: REVIEWER, on } }),
});
type Rest = [thing: string, from: string, to: string, evidence: Evidence, source: string, on?: string];
type NameKind = Extract<Claim, { kind: "name" }>["nameKind"];
export const name = (id: string, value: string, nameKind: NameKind, ...rest: Rest): Claim =>
  ({ ...common(id, ...rest), kind: "name", value, nameKind, language: nameKind === "exonym" ? "en" : "pt" });
export const code = (id: string, value: string, issuer: string, ...rest: Rest): Claim =>
  ({ ...common(id, ...rest), kind: "code", value, issuer });
export const relation = (id: string, r: Relation, target: string, ...rest: Rest): Claim =>
  ({ ...common(id, ...rest), kind: "relation", relation: r, target });
export const fact = (id: string, field: Field, value: string | number, unit: string | undefined, ...rest: Rest): Claim =>
  ({ ...common(id, ...rest), kind: "fact", field, value, ...(unit ? { unit } : {}) });
type Row = Extract<Claim, { kind: "row" }>;
export const row = (id: string, list: Row["list"], position: number, what: string, distance: number | "?", to: { target?: string; words?: string; state?: string }, ...rest: Rest): Claim =>
  ({ ...common(id, ...rest), kind: "row", list, position, what, distance, unit: "km", ...to });

export const version = (number: number, date: string, kind: Version["kind"], reason: string, changed: string[], text?: Version["text"]): Version =>
  ({ number, date, kind, reason, changed, author: "autor de exemplo", reviewer: REVIEWER, ...(text ? { text } : {}) });
const first = (thing: string, title: string, intro: string, sections: NonNullable<Version["text"]>["sections"]): Article =>
  ({ thing, title, status: "published", versions: [version(1, "2026-01-08", "first", "Primeira versão.", [], { intro, sections })] });

const { district, amostra, parish, town, road, oldBridge, bridge, line, station, halt, closedTunnel, tunnel } = ID;
const V: Evidence = "Verified";
const P: Evidence = "Provisional";

const claims: Claim[] = [
  name("N1", "Distrito do Exemplo", "official", district, "?", "..", V, "S7, linha 1"),
  name("N2", "Amostra", "official", amostra, "?", "..", V, "S7, linha 4"),
  name("N3", "Freguesia da Prova", "official", parish, "?", "..", V, "S7, linha 9"),
  name("N4", "Vila Amostra", "official", town, "?", "..", V, "S6, quadro 2, linha 4"),
  name("N5", "Sample Town", "exonym", town, "?", "..", "Unverified", ""),
  name("N6", "Estrada do Exemplo", "official", road, "1936", "..", V, "S1, página 12"),
  name("N7", "Ponte Velha", "informal", oldBridge, "?", "?", P, "S5, página 41"),
  name("N8", "Ponte de São Exemplo", "official", bridge, "1952-05-04", "..", V, "S2, página 1"),
  name("N9", "Linha do Exemplo", "official", line, "?", "..", V, "S4, linha 2"),
  name("N10", "Amostra-Rio", "historical form", station, "1890", "1931", P, "S5, página 77"),
  name("N11", "Estação de Vila Amostra", "official", station, "1931", "..", V, "S4, linha 14"),
  name("N12", "Apeadeiro do Fim", "official", halt, "?", "..", V, "S4, linha 15"),
  name("N13", "Túnel da Prova", "official", closedTunnel, "?", "..", V, "S4, linha 20"),
  code("K1", "EX 12", "Gabinete das Estradas de Exemplo", road, "1936", "..", V, "S1, página 12"),
  code("K2", "0904", "Gabinete dos Limites de Exemplo", amostra, "?", "..", V, "S7, linha 4"),
  code("K3", "VAM", "Caminhos de Ferro de Exemplo", station, "?", "..", P, "S4, linha 14"),
  relation("L1", "is part of", district, amostra, "?", "..", V, "S7, linha 4"),
  relation("L2", "is part of", amostra, parish, "?", "..", V, "S7, linha 9"),
  relation("L3", "is in", amostra, town, "?", "..", P, "S7, linha 4; S6, quadro 2, linha 4"),
  relation("L4", "is in", amostra, road, "?", "..", P, "S7, linha 4; S1, página 12"),
  relation("L5", "is in", amostra, oldBridge, "?", "?", P, "S7, linha 4; S5, página 41"),
  relation("L6", "is in", amostra, bridge, "?", "..", P, "S7, linha 4; S2, página 1"),
  relation("L7", "is in", amostra, line, "?", "..", P, "S7, linha 4; S4, linha 2"),
  relation("L8", "is in", amostra, station, "?", "..", P, "S7, linha 4; S4, linha 14"),
  relation("L9", "is in", amostra, halt, "?", "..", P, "S7, linha 4; S4, linha 15"),
  relation("L10", "is in", amostra, closedTunnel, "?", "..", P, "S7, linha 4; S4, linha 20"),
  relation("L11", "carries", road, bridge, "1952-05-04", "..", V, "S2, página 2"),
  relation("L12", "serves", town, station, "1890", "..", V, "S4, linha 14"),
  relation("L13", "replaces", oldBridge, bridge, "1952-05-04", "..", V, "S3, 4 de maio de 1952, ponto 3"),
  relation("L14", "is in", parish, line, "?", "..", "Unverified", ""),
  row("P1", "points", 1, "Início", 0, { target: town }, road, "1936", "..", V, "S1, página 12, linha 1"),
  row("P2", "points", 2, "Saída 1", 3.4, { words: "Estrada da Ribeira", state: "Operational" }, road, "1936", "..", V, "S1, página 12, linha 2"),
  row("P3", "points", 3, "Saída 2", "?", { words: "Zona Industrial", state: "Not opened" }, road, "?", "?", P, "S5, página 52"),
  row("P4", "points", 4, "Fim", 18.2, { words: "Porto do Exemplo", state: "Operational" }, road, "1936", "..", V, "S1, página 12, linha 3"),
  row("P5", "stations", 1, "Estação", 0, { target: station }, line, "1890", "..", V, "S4, linha 14"),
  row("P6", "stations", 2, "Estação", 7.5, { target: halt }, line, "1890", "?", V, "S4, linha 15"),
  fact("A1", "state", "Operational", undefined, road, "1936", "..", V, "S1, página 12"),
  fact("A2", "state", "Operational", undefined, oldBridge, "~1870", "1948/1950", P, "S5, página 41"),
  fact("A3", "state", "Closed", undefined, oldBridge, "1948/1950", "1952-11", V, "S3, 2 de março de 1950, ponto 1"),
  fact("A4", "state", "Removed", undefined, oldBridge, "1952-11", "..", V, "S3, 6 de novembro de 1952, ponto 2"),
  fact("A5", "state", "Operational", undefined, bridge, "1952-05-04", "2025-02-03", V, "S3, 4 de maio de 1952, ponto 3"),
  fact("A6", "state", "Temporarily closed", undefined, bridge, "2025-02-03", "2026-01-20", P, "S2, página 3; S8, parágrafo 1", "2026-01-22"),
  { ...fact("A7", "state", "Operational", undefined, bridge, "2026-01-20", "..", P, "S8, parágrafo 1", "2026-01-22"), since: "2026-01-22" },
  fact("A8", "state", "Operational", undefined, line, "1890", "..", V, "S4, linha 2"),
  fact("A9", "state", "Operational", undefined, station, "1890", "..", V, "S4, linha 14"),
  fact("A10", "state", "Operational", undefined, halt, "1890", "?", P, "S5, página 78"),
  fact("A11", "state", "Closed", undefined, halt, "?", "..", V, "S4, linha 15"),
  fact("A12", "state", "Not opened", undefined, closedTunnel, "?", "..", V, "S4, linha 20"),
  fact("A13", "length", 18.2, "km", road, "?", "..", V, "S1, página 12"),
  fact("A14", "length", 212, "m", bridge, "1952-05-04", "..", V, "S2, página 2", "2026-01-15"),
  fact("A15", "area", 96.4, "km²", amostra, "2025", "..", V, "S7, linha 4"),
  { ...fact("A16", "population", 5120, "residentes", town, "2011-04-01", "2011-04-01", V, "S6, quadro 2, linha 4"), area: "limites do recenseamento" } as Claim,
  { ...fact("A17", "population", 5376, "residentes", town, "2021-04-01", "2021-04-01", V, "S6, quadro 3, linha 4"), area: "limites do recenseamento" } as Claim,
  { ...fact("A18", "population", "?", "residentes", parish, "2021-04-01", "2021-04-01", "Unknown", ""), area: "freguesia, edição de 2025" } as Claim,
  fact("A19", "platforms", 2, "plataformas", station, "?", "..", P, "S4, linha 14"),
  {
    ...fact("A20", "history", "Ano em que foi colocada a primeira pedra", undefined, bridge, "?", "?", "Disputed", ""),
    positions: [
      { value: "1949", refs: refs("S3, 9 de junho de 1949, ponto 5") },
      { value: "1950", refs: refs("S5, página 44") },
    ],
    reason: "As duas fontes são credíveis e não foi encontrada uma terceira.",
  },
  fact("A21", "history", "Diz-se que havia um mercado junto ao rio.", undefined, town, "?", "?", "Unverified", ""),
  fact("A22", "crosses", "Rio Inventado", undefined, bridge, "1952-05-04", "..", V, "S2, página 1"),
  { ...fact("A23", "level", "Municipality", undefined, amostra, "2025", "..", V, "S7, linha 4"), edition: "2025" } as Claim,
  { ...fact("A24", "level", "District", undefined, district, "2025", "..", V, "S7, linha 1"), edition: "2025" } as Claim,
  { ...fact("A25", "level", "Parish", undefined, parish, "2025", "..", V, "S7, linha 9"), edition: "2025" } as Claim,
  fact("A26", "manager", "Gabinete das Estradas de Exemplo", undefined, road, "1998", "..", V, "S1, página 3"),
  name("X1", "Túnel do Engano", "official", tunnel, "1931", "..", V, "S9, linha 1"),
  fact("X2", "state", "Operational", undefined, tunnel, "1931", "..", V, "S9, linha 1"),
  relation("X3", "is in", amostra, tunnel, "?", "..", P, "S9, linha 1; S7, linha 4"),
  relation("X4", "carries", line, tunnel, "1931", "..", V, "S9, linha 1"),
  fact("X5", "length", 340, "m", tunnel, "?", "..", P, "S5, página 80"),
];

const earlier: EarlierClaim[] = [
  { ...fact("A14", "length", 221, "m", bridge, "1952-05-04", "..", V, "S2, página 2"), until: "2026-01-15" },
  { ...fact("A6", "state", "Temporarily closed", undefined, bridge, "2025-02-03", "..", P, "S2, página 3"), until: "2026-01-22" },
];

const bridgeStart = `{N8|Ponte de São Exemplo} é uma ponte no município de {L6|[Amostra](${amostra})}. Suporta a {L11|[Estrada do Exemplo](${road})} e `;
const bridgeHistory = [
  "O ano em que foi colocada a primeira pedra está {A20|disputado: uma fonte indica 1949 e a outra indica 1950}.",
  `A ponte {A5|abriu a 4 de maio de 1952} e {L13|substituiu a [Ponte Velha](${oldBridge})}.`,
];

export const base: Content = {
  things: [
    { id: district, type: "administrative-area" }, { id: amostra, type: "administrative-area" },
    { id: parish, type: "administrative-area" }, { id: town, type: "settlement" }, { id: road, type: "road" },
    { id: oldBridge, type: "bridge" }, { id: bridge, type: "bridge" }, { id: line, type: "railway-line" },
    { id: station, type: "station" }, { id: halt, type: "station" }, { id: closedTunnel, type: "tunnel" },
    { id: tunnel, type: "tunnel" },
  ],
  retired: { "qjb4f-26fx1": station },
  sources: [
    { id: "S1", title: "Registo das Estradas de Exemplo", kind: "registo oficial", publisher: "Gabinete das Estradas de Exemplo", published: "2025-03-12", read: "2026-01-03", rights: "Confirmed" },
    { id: "S2", title: "Relatório de Inspeção de Pontes 17", kind: "levantamento", publisher: "Gabinete das Estradas de Exemplo", published: "2025-03", read: "2026-01-03", rights: "Confirmed" },
    { id: "S3", title: "Atas Municipais de Amostra", kind: "documento de arquivo", publisher: "Município de Amostra", published: "1949/1952", read: "2026-01-05", rights: "Cite only" },
    { id: "S4", title: "Lista da Rede Ferroviária de Exemplo", kind: "registo oficial", publisher: "Caminhos de Ferro de Exemplo", published: "2025-10-01", read: "2026-01-04", rights: "Confirmed" },
    { id: "S5", title: "As Travessias de Amostra", kind: "livro", publisher: "Editora Inventada", published: "1968", read: "2026-01-05", rights: "Cite only" },
    { id: "S6", title: "Quadros do Recenseamento de Exemplo", kind: "registo oficial", publisher: "Instituto de Exemplo", published: "2022", read: "2026-01-04", rights: "Confirmed" },
    { id: "S7", title: "Limites de Exemplo, edição de 2025", kind: "registo oficial", publisher: "Gabinete dos Limites de Exemplo", published: "2025-02", read: "2026-01-04", rights: "Confirmed" },
    { id: "S8", title: "Aviso de Reabertura da Ponte", kind: "notícia", publisher: "Jornal de Exemplo", published: "?", read: "2026-01-21", rights: "Cite only" },
    { id: "S9", title: "Lista dos Túneis de Exemplo", kind: "registo oficial", publisher: "Caminhos de Ferro de Exemplo", published: "2025-06-10", read: "2026-01-06", rights: "Confirmed" },
  ],
  claims,
  earlier,
  pictures: [],
  articles: [
    first(road, "Estrada do Exemplo",
      `{N6|Estrada do Exemplo} é uma estrada no município de {L4|[Amostra](${amostra})}. Está {A1|em serviço desde 1936}.`,
      [
        { id: "pontos", title: "Pontos por ordem", list: "points" },
        { id: "descricao", title: "Descrição", paragraphs: [`A {L11|[Ponte de São Exemplo](${bridge}) suporta a estrada}.`] },
      ]),
    {
      thing: bridge, title: "Ponte de São Exemplo", status: "published",
      versions: [
        version(1, "2026-01-08", "first", "Primeira versão.", [], {
          intro: `${bridgeStart}está {A6|encerrada temporariamente desde 3 de fevereiro de 2025}.`,
          sections: [{ id: "historia", title: "História", paragraphs: bridgeHistory }],
        }),
        version(2, "2026-01-15", "correction", "A extensão estava errada. Os algarismos foram trocados ao ler o relatório.", ["A14"]),
        version(3, "2026-01-22", "update", "A ponte reabriu a 20 de janeiro de 2026.", ["A6", "A7"], {
          intro: `${bridgeStart}está {A7|em serviço}.`,
          sections: [{
            id: "historia", title: "História",
            paragraphs: [...bridgeHistory, "Esteve {A6|encerrada de 3 de fevereiro de 2025 a 20 de janeiro de 2026}."],
          }],
        }),
      ],
    },
    first(oldBridge, "Ponte Velha",
      `{N7|Ponte Velha} foi uma ponte no município de {L5|[Amostra](${amostra})}. Foi {A4|removida em novembro de 1952}.`,
      [{
        id: "historia", title: "História",
        paragraphs: [`{A2|Abriu cerca de 1870 e encerrou entre 1948 e 1950}. {L13|A [Ponte de São Exemplo](${bridge}) substituiu-a}.`],
      }]),
    first(tunnel, "Túnel do Engano",
      `{X1|Túnel do Engano} é um túnel no município de {X3|[Amostra](${amostra})}. Suporta a {X4|[Linha do Exemplo](${line})} e está {X2|em serviço}.`,
      [{ id: "descricao", title: "Descrição", paragraphs: ["O túnel tem {X5}."] }]),
    first(line, "Linha do Exemplo",
      `{N9|Linha do Exemplo} é uma linha férrea no município de {L7|[Amostra](${amostra})}. Está {A8|em serviço desde 1890}.`,
      [
        { id: "estacoes", title: "Estações por ordem", list: "stations" },
        { id: "descricao", title: "Descrição", paragraphs: [`O {X4|[Túnel do Engano](${tunnel}) suporta a linha}.`] },
      ]),
    first(station, "Estação de Vila Amostra",
      `{N11|Estação de Vila Amostra} é uma estação da {P5|[Linha do Exemplo](${line})}, no município de {L8|[Amostra](${amostra})}. Serve {L12|[Vila Amostra](${town})} e está {A9|em serviço}.`,
      [{ id: "historia", title: "História", paragraphs: ["{N10|De 1890 a 1931 chamou-se Amostra-Rio}."] }]),
    first(town, "Vila Amostra",
      `{N4|Vila Amostra} é uma vila no município de {L3|[Amostra](${amostra})}. É servida pela {L12|[Estação de Vila Amostra](${station})}.`,
      [{ id: "populacao", title: "População", population: true }]),
    first(amostra, "Amostra (município)",
      "{N2|Amostra} é um {A23|município} do {L1|Distrito do Exemplo}.",
      [{ id: "areas", title: "Áreas dentro do município", inside: true }]),
  ],
};
