import { describe, expect, it } from "vitest";
import { articleLink, parseRoute, searchLink } from "../src/router";
import { normalise, search } from "../src/search";
import { content } from "./content";

const find = (query: string) => search(content().articles, query).map(({ article }) => article.id);

describe("C5: search", () => {
  it.each([
    ["Estação de Vila Amostra", "estacao-de-vila-amostra"],
    ["estacao de vila amostra", "estacao-de-vila-amostra"],
    ["ESTAÇÃO", "estacao-de-vila-amostra"],
    ["sao exemplo", "ponte-de-sao-exemplo"],
    ["são exemplo", "ponte-de-sao-exemplo"],
    ["Ponte Nova", "ponte-de-sao-exemplo"],
    ["estrada da camara", "estrada-do-exemplo"],
    ["agua funda", "barca-do-inventado"],
    ["EX 101", "estrada-do-exemplo"],
    ["ex101", "estrada-do-exemplo"],
    ["EX-101", "estrada-do-exemplo"],
    ["VAM", "estacao-de-vila-amostra"],
    ["vila amostra", "vila-amostra"],
  ])("finds %j", (query, expected) => {
    expect(find(query)[0]).toBe(expected);
  });

  it("finds a name typed with separate accent characters", () => {
    expect(find("Estação".normalize("NFD"))).toEqual(find("Estação".normalize("NFC")));
  });

  it("names the alias that matched, and only when the title did not match better", () => {
    const { articles } = content();
    expect(search(articles, "Ponte Nova")[0].matchedAlias?.name).toBe("Ponte Nova");
    expect(search(articles, "Ponte de São Exemplo")[0].matchedAlias).toBeUndefined();
  });

  it("shows everything for an empty search and nothing for an unknown name", () => {
    expect(find("")).toHaveLength(5);
    expect(find("   ")).toHaveLength(5);
    expect(find("zzz")).toEqual([]);
    expect(find("!?")).toEqual([]);
  });

  it("ignores case, accents and punctuation", () => {
    expect(normalise("  Ponte-de SÃO   Exemplo! ")).toBe("ponte de sao exemplo");
  });
});

describe("addresses", () => {
  it.each(["são & exemplo", "a?b=c", "100%", "#1", "+"])("keeps the search %j", (query) => {
    expect(parseRoute(searchLink(query))).toEqual({ page: "search", query });
  });

  it("keeps the section of an article", () => {
    expect(parseRoute(articleLink("a-road", "exits"))).toEqual({ page: "article", id: "a-road", section: "exits" });
    expect(parseRoute(articleLink("a-road"))).toEqual({ page: "article", id: "a-road" });
  });

  it.each(["#/article/", "#/article/a/b", "#/other", "#/article/%E0%A4%A"])("rejects %j", (hash) => {
    expect(parseRoute(hash)).toEqual({ page: "missing" });
  });
});
