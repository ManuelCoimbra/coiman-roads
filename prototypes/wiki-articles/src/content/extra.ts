// Everything here is made up. These additions test cases that the approved examples do not have:
// a long article, a shared name, an overdue check and an article that needs correction.
import type { Article, Claim, Content, EarlierClaim, Source } from "../model";
import { base, code, fact, ID, name, refs, relation, row, version } from "./base";

const LONG = "m2hqa-v6x0p";
const CHECKED = "2026-02-02";

// Name, distance in km, and the state when it is not "Operational".
const exits: [string, number | "?", string?][] = [
  ["Rua do Moinho", 1.2], ["Largo da Fonte", 2.6], ["Estrada da Ribeira", 4.1], ["Quinta do Vento", 5.9],
  ["Bairro da Encosta", 7.3], ["Rua das Oliveiras", 8.8], ["Parque Industrial", "?", "Not opened"], ["Ribeira Seca", 11.4],
  ["Casal do Pinheiro", 13.0], ["Monte do Sobreiro", 14.7], ["Aldeia da Serra", 16.5], ["Caminho do Pastor", 18.1],
  ["Miradouro do Norte", 19.6], ["Vale Fundo", 21.3], ["Fonte Fria", 23.2], ["Alto da Cruz", 24.9],
  ["Estrada da Barragem", 26.4, "Closed"], ["Barragem Inventada", 28.0], ["Pinhal Novo do Exemplo", 30.1], ["Rua da Escola", 31.7],
  ["Lugar de Baixo", 33.5], ["Lugar de Cima", 35.2], ["Ponte do Ribeiro", 36.8], ["Campo da Feira", 38.9],
  ["Estrada do Mosteiro", 40.3], ["Vila Fictícia", 42.6], ["Zona Escolar", 44.0], ["Hospital de Exemplo", 45.5],
  ["Rua do Mercado", 47.1], ["Praça Imaginada", 48.7], ["Estrada do Litoral", 50.9], ["Praia do Exemplo", 53.4],
  ["Farol Inventado", 55.8], ["Dunas do Sul", 58.2], ["Pinhal do Sul", 60.7], ["Foz do Rio Inventado", 63.1],
];

// Year or period, what happened, the text of the sentence and its place in the source.
const history: [string, string, string, string][] = [
  ["inicio", "1921", "O primeiro estudo da estrada foi apresentado em 1921", "S10, página 4"],
  ["inicio", "1924", "O traçado pela serra foi escolhido em 1924, em vez de um traçado junto à costa", "S10, página 7"],
  ["inicio", "1926", "As obras começaram em 1926, junto à Rua do Moinho", "S10, página 9"],
  ["inicio", "1929", "Uma cheia destruiu a primeira ponte de madeira em 1929", "S10, página 15"],
  ["inicio", "1931", "O primeiro troço, até à Aldeia da Serra, abriu em 1931", "S10, página 18"],
  ["ampliacao", "1938", "O troço até Vila Fictícia abriu em 1938", "S10, página 26"],
  ["ampliacao", "1947", "O pavimento de terra foi substituído entre Vale Fundo e Alto da Cruz em 1947", "S10, página 33"],
  ["ampliacao", "1955", "A estrada chegou à Foz do Rio Inventado em 1955", "S10, página 41"],
  ["ampliacao", "1961", "A barragem obrigou a mudar dois quilómetros da estrada em 1961", "S10, página 52"],
  ["ampliacao", "1968", "As curvas da Fonte Fria foram alargadas em 1968", "S10, página 60"],
  ["recente", "1983", "A saída para o Hospital de Exemplo abriu em 1983", "S1, página 21"],
  ["recente", "1994", "A Estrada da Barragem foi encerrada em 1994", "S1, página 21"],
  ["recente", "2003", "Os muros de suporte do Vale Fundo foram reparados em 2003", "S1, página 22"],
  ["recente", "2011", "Um deslizamento de terras cortou a estrada durante três dias em 2011", "S1, página 22"],
  ["recente", "2019", "A sinalização entre Lugar de Baixo e Campo da Feira foi substituída em 2019", "S1, página 23"],
];

const own = (from: string, to: string) => [LONG, from, to] as const;
const longClaims: Claim[] = [
  name("E1", "Estrada da Serra Inventada", "official", ...own("1926", ".."), "Verified", "S1, página 20", CHECKED),
  code("E2", "EX 7", "Gabinete das Estradas de Exemplo", ...own("1936", ".."), "Verified", "S1, página 20", CHECKED),
  relation("E3", "is in", ID.amostra, ...own("?", ".."), "Provisional", "S7, linha 4; S1, página 20", CHECKED),
  fact("E4", "state", "Operational", undefined, ...own("1931", ".."), "Verified", "S1, página 20", CHECKED),
  fact("E5", "length", 65.3, "km", ...own("1955", ".."), "Verified", "S1, página 20", CHECKED),
  // Its source is older, so this check is overdue.
  fact("E6", "manager", "Gabinete das Estradas de Exemplo", undefined, ...own("1998", ".."), "Verified", "S11, página 2", "2025-10-02"),
  fact("E7", "history", "Passa por baixo da Ponte de São Exemplo", undefined, ...own("?", ".."), "Provisional", "S2, página 4", CHECKED),
  {
    ...fact("E8", "history", "Número de trabalhadores na obra de 1926", undefined, ...own("?", "?"), "Disputed", "", CHECKED),
    positions: [{ value: "cerca de 300", refs: refs("S10, página 10") }, { value: "cerca de 450", refs: refs("S3, 3 de maio de 1950, ponto 2") }],
    reason: "As duas fontes são posteriores à obra e nenhuma indica de onde vem o número.",
  },
  row("R0", "points", 1, "Início", 0, { target: ID.town }, ...own("1931", ".."), "Verified", "S1, página 20, linha 1", CHECKED),
  ...exits.map(([words, distance, state = "Operational"], i) =>
    row(`R${i + 1}`, "points", i + 2, `Saída ${i + 1}`, distance, { words, state }, ...own("?", state === "Operational" ? ".." : "?"),
      state === "Not opened" ? "Provisional" : "Verified", state === "Not opened" ? "S10, página 66" : `S1, página 20, linha ${i + 2}`, CHECKED)),
  row("R99", "points", exits.length + 2, "Fim", 65.3, { words: "Porto Imaginado", state: "Operational" }, ...own("1955", ".."), "Verified", `S1, página 20, linha ${exits.length + 2}`, CHECKED),
  ...history.map(([, year, text, source], i) =>
    fact(`H${i + 1}`, "history", text, undefined, LONG, year, year, source.startsWith("S10") ? "Provisional" : "Verified", source, CHECKED)),
];

const period = (id: string) => [history.flatMap(([p, , text], i) => (p === id ? [`{H${i + 1}|${text}}.`] : [])).join(" ")];
const longArticle: Article = {
  thing: LONG, title: "Estrada da Serra Inventada", status: "published",
  versions: [version(1, "2026-02-03", "first", "Primeira versão.", [], {
    intro: `{E1|Estrada da Serra Inventada} é uma estrada no município de {E3|[Amostra](${ID.amostra})}. Está {E4|em serviço} e tem {E5}.`,
    sections: [
      { id: "descricao", title: "Descrição", paragraphs: [`A estrada {E7|passa por baixo da [Ponte de São Exemplo](${ID.bridge})}, que tem {A14}.`] },
      { id: "pontos", title: "Pontos por ordem", list: "points" },
      { id: "inicio", title: "Estudos e primeiro troço, 1921 a 1931", paragraphs: [...period("inicio"), "O número de trabalhadores está {E8|disputado: uma fonte indica cerca de 300 e a outra cerca de 450}."] },
      { id: "ampliacao", title: "Ampliação, 1938 a 1968", paragraphs: period("ampliacao") },
      { id: "recente", title: "Desde 1983", paragraphs: period("recente") },
    ],
  })],
};

const lost = fact("A27", "platforms", 1, "plataforma", ID.halt, "?", "..", "Unverified", "");
const lostBefore: EarlierClaim = {
  ...fact("A27", "platforms", 1, "plataforma", ID.halt, "?", "..", "Provisional", "S5, página 78"), until: "2026-02-10",
};
const haltArticle: Article = {
  thing: ID.halt, title: "Apeadeiro do Fim", status: "needs correction",
  correctionReason: "O número de plataformas ficou sem fonte.",
  versions: [
    version(1, "2026-01-08", "first", "Primeira versão.", [], {
      intro: `{N12|Apeadeiro do Fim} foi um apeadeiro da {P6|[Linha do Exemplo](${ID.line})}, no município de {L9|[Amostra](${ID.amostra})}. {A11|Está encerrado, e a data do encerramento é desconhecida}.`,
      sections: [{ id: "historia", title: "História", paragraphs: ["{A10|Abriu em 1890}."] }],
    }),
    version(2, "2026-02-10", "correction", "A página do livro não indica o número de plataformas. A fonte foi retirada.", ["A27"]),
  ],
};

// Similar names, for the search test of 27-14. None of these things has an article.
const [MODELO, VILA_MODELO, OLD_BRIDGE, NEW_BRIDGE, LOW_BRIDGE] = ["k7n2d-4hv8m", "e4y7h-n9s3p", "r3c9x-w1tq6", "v5j0b-8gk2z", "b6t1f-2mz9d"] as const;
const inModelo = (id: string, thing: string) => relation(id, "is in", MODELO, thing, "?", "..", "Provisional", "S7, linha 5; S2, página 6", CHECKED);
const similarClaims: Claim[] = [
  name("M1", "Modelo", "official", MODELO, "?", "..", "Verified", "S7, linha 5", CHECKED),
  code("M2", "0905", "Gabinete dos Limites de Exemplo", MODELO, "?", "..", "Verified", "S7, linha 5", CHECKED),
  relation("M3", "is part of", ID.district, MODELO, "?", "..", "Verified", "S7, linha 5", CHECKED),
  { ...fact("M4", "level", "Municipality", undefined, MODELO, "2025", "..", "Verified", "S7, linha 5", CHECKED), edition: "2025" } as Claim,
  name("M5", "Vila Modelo", "official", VILA_MODELO, "?", "..", "Verified", "S6, quadro 2, linha 5", CHECKED),
  inModelo("M6", VILA_MODELO),
  name("M7", "Ponte Velha", "official", OLD_BRIDGE, "?", "..", "Verified", "S2, página 6", CHECKED),
  inModelo("M8", OLD_BRIDGE),
  fact("M9", "state", "Operational", undefined, OLD_BRIDGE, "?", "..", "Verified", "S2, página 6", CHECKED),
  name("M10", "Ponte Velha", "historical form", NEW_BRIDGE, "?", "1974", "Provisional", "S5, página 90", CHECKED),
  name("M11", "Ponte Nova de Modelo", "official", NEW_BRIDGE, "1974", "..", "Verified", "S2, página 7", CHECKED),
  inModelo("M12", NEW_BRIDGE),
  fact("M13", "state", "Operational", undefined, NEW_BRIDGE, "?", "..", "Verified", "S2, página 7", CHECKED),
  name("M14", "Ponte de São Exemplo de Baixo", "official", LOW_BRIDGE, "?", "..", "Verified", "S2, página 8", CHECKED),
  inModelo("M15", LOW_BRIDGE),
  fact("M16", "state", "Operational", undefined, LOW_BRIDGE, "?", "..", "Verified", "S2, página 8", CHECKED),
];

const sources: Source[] = [
  { id: "S10", title: "Livro das Estradas Inventadas", kind: "livro", publisher: "Editora Inventada", published: "1975", read: "2026-02-01", rights: "Cite only" },
  { id: "S11", title: "Lista dos Gestores de Estradas", kind: "registo oficial", publisher: "Gabinete das Estradas de Exemplo", published: "2024", read: "2025-10-01", rights: "Confirmed" },
];

export const site: Content = {
  ...base,
  things: [
    ...base.things, { id: LONG, type: "road" }, { id: MODELO, type: "administrative-area" }, { id: VILA_MODELO, type: "settlement" },
    ...[OLD_BRIDGE, NEW_BRIDGE, LOW_BRIDGE].map((id) => ({ id, type: "bridge" as const })),
  ],
  sources: [...base.sources, ...sources],
  claims: [
    ...base.claims, lost, ...longClaims, ...similarClaims,
    name("N14", "Amostra", "informal", ID.town, "?", "..", "Provisional", "S5, página 3"),
  ],
  earlier: [...base.earlier, lostBefore],
  articles: [...base.articles, longArticle, haltArticle],
};
