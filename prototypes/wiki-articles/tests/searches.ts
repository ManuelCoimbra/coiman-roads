// The searches and their expected results (H1). They were written before the search code.
// The rules M1 to M8 are in docs/planning/27-14-search-brief.md. "O" is the order of results.
import { ID } from "../src/content/base";

export const SERRA = "m2hqa-v6x0p";
export const SIMILAR = {
  modelo: "k7n2d-4hv8m", vilaModelo: "e4y7h-n9s3p", oldBridge: "r3c9x-w1tq6", newBridge: "v5j0b-8gk2z", lowBridge: "b6t1f-2mz9d",
};

export type Rule = "M1" | "M2" | "M3" | "M4" | "M5" | "M6" | "M7" | "M8" | "O" | "H4";
export interface Search {
  search: string;
  rules: Rule[];
  /** The first results, in order. */
  first?: string[];
  /** The full number of results, when it matters. */
  total?: number;
  /** The words that explain the first match, such as an old name. */
  matched?: string;
  /** Nothing is found, and these searches are suggested. An empty list means no suggestion. */
  suggests?: string[];
  /** The search is not done, and the page says why. */
  message?: "empty" | "unclear" | "long";
}

const { amostra, town, road, oldBridge, bridge, line, station, halt, closedTunnel, tunnel, district, parish } = ID;
const { modelo, vilaModelo, oldBridge: oldBridgeModelo, newBridge, lowBridge } = SIMILAR;

export const searches: Search[] = [
  // Capital letters and accents
  { search: "estacao", rules: ["M1"], first: [station] },
  { search: "TUNEL DO ENGANO", rules: ["M1"], first: [tunnel], total: 1 },
  { search: "são exemplo", rules: ["M1", "O"], first: [bridge, lowBridge], total: 2 },
  { search: "sao exemplo", rules: ["M1"], first: [bridge, lowBridge], total: 2 },
  // Codes
  { search: "EX 12", rules: ["M2"], first: [road], total: 1, matched: "Código: EX 12" },
  { search: "ex12", rules: ["M2"], first: [road], total: 1, matched: "Código: EX 12" },
  { search: "EX-12", rules: ["M2"], first: [road], total: 1, matched: "Código: EX 12" },
  { search: "ex 7", rules: ["M2"], first: [SERRA], total: 1, matched: "Código: EX 7" },
  { search: "0904", rules: ["M2"], first: [amostra], total: 1, matched: "Código: 0904" },
  { search: "vam", rules: ["M2"], first: [station], total: 1, matched: "Código: VAM" },
  { search: "904", rules: ["M2"], suggests: [] },
  { search: "ex70", rules: ["M2"], suggests: [] },
  // Starts of words, in any order
  { search: "exemplo são", rules: ["M3"], first: [bridge, lowBridge], total: 2 },
  { search: "fim apeadeiro", rules: ["M3"], first: [halt], total: 1 },
  { search: "inven", rules: ["M3"], first: [SERRA], total: 1 },
  { search: "est ser", rules: ["M3"], first: [SERRA], total: 1 },
  { search: "nota", rules: ["M3"], suggests: [] },
  // Small words
  { search: "ponte são exemplo", rules: ["M4", "O"], first: [bridge, lowBridge], total: 2 },
  { search: "ponte da velha", rules: ["M4"], first: [oldBridge] },
  { search: "túnel prova", rules: ["M4"], first: [closedTunnel], total: 1 },
  // Old names and other names
  { search: "Amostra-Rio", rules: ["M5"], first: [station], total: 1, matched: "Antes: Amostra-Rio" },
  { search: "amostra rio", rules: ["M5"], first: [station], total: 1, matched: "Antes: Amostra-Rio" },
  { search: "ponte velha", rules: ["M5", "O"], first: [oldBridge, oldBridgeModelo, newBridge], total: 3 },
  // Type and municipality
  { search: "túnel amostra", rules: ["M6"], first: [tunnel, closedTunnel], total: 2 },
  { search: "município", rules: ["M6"], first: [amostra, modelo], total: 2 },
  { search: "ponte modelo", rules: ["M6", "O"], first: [newBridge, lowBridge, oldBridgeModelo], total: 3 },
  { search: "ponte velha modelo", rules: ["M6", "M5"], first: [oldBridgeModelo, newBridge], total: 2 },
  { search: "povoação", rules: ["M6"], first: [town, vilaModelo], total: 2 },
  // Order
  { search: "amostra", rules: ["O"], first: [amostra, town, station] },
  { search: "vila amostra", rules: ["O"], first: [town, station], total: 2 },
  { search: "vila", rules: ["O"], first: [town, vilaModelo, station], total: 3 },
  { search: "estrada", rules: ["O"], first: [SERRA, road], total: 2 },
  { search: "exemplo", rules: ["O"], first: [road, line, bridge, district, lowBridge, amostra, modelo], total: 7 },
  { search: "freguesia", rules: ["O"], first: [parish], total: 1 },
  // Names without a source, and words that are only in the text of an article
  { search: "Sample Town", rules: ["M7"], suggests: [] },
  { search: "sample", rules: ["M7"], suggests: [] },
  { search: "Rio Inventado", rules: ["M7"], suggests: [] },
  // Typing mistakes
  { search: "Amsotra", rules: ["M8"], suggests: ["Amostra"] },
  { search: "pnote velha", rules: ["M8"], suggests: ["Ponte velha"] },
  { search: "tunle do engano", rules: ["M8"], suggests: ["Túnel do engano"] },
  { search: "exmplo", rules: ["M8"], suggests: ["Exemplo"] },
  { search: "mostra", rules: ["M8", "M3"], suggests: ["Amostra"] },
  { search: "Amsotar", rules: ["M8"], suggests: [] },
  { search: "vlia", rules: ["M8"], suggests: [] },
  { search: "EX 13", rules: ["M8", "M2"], suggests: [] },
  { search: "estação modelo", rules: ["M8", "M6"], suggests: [] },
  // Searches that are not done
  { search: "", rules: ["H4"], message: "empty" },
  { search: "   ", rules: ["H4"], message: "empty" },
  { search: "a", rules: ["H4"], message: "unclear" },
  { search: "?!...", rules: ["H4"], message: "unclear" },
  { search: "de", rules: ["H4", "M4"], message: "unclear" },
  { search: "ponte ".repeat(30), rules: ["H4"], message: "long" },
];
