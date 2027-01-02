import axe from "axe-core";
import { afterEach, beforeEach, describe, expect, test, vi } from "vitest";
import { buildSite } from "../src/site";
import { oneMistake, prepare, search, type Entry } from "../src/search";
import { PAUSE, start } from "../src/search-page";
import pageCode from "../src/search-page.ts?raw";
import searchCode from "../src/search.ts?raw";
import { searches, type Rule } from "./searches";

const { pages, searchFile } = buildSite();
const index = prepare(searchFile);
const find = (text: string) => search(index, text);

describe("H1: the searches cover the rules", () => {
  test("at least 40, and at least ten without a result", () => {
    expect(searches.length).toBeGreaterThanOrEqual(40);
    expect(searches.filter((s) => s.suggests).length).toBeGreaterThanOrEqual(10);
  });
  test.each(["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "O", "H4"] as Rule[])("%s has at least two", (rule) => {
    expect(searches.filter((s) => s.rules.includes(rule)).length).toBeGreaterThanOrEqual(2);
  });
});

describe("H2: every search gives what is expected", () => {
  test.each(searches.map((s) => [s.search.slice(0, 40), s] as const))("%j", (_, s) => {
    const answer = find(s.search);
    if (s.message) expect(answer.kind).toBe(s.message);
    else if (s.suggests) expect(answer).toEqual({ kind: "none", suggestions: s.suggests });
    else {
      if (answer.kind !== "results") throw new Error(`No results: ${answer.kind}`);
      expect(answer.hits.slice(0, s.first!.length).map((h) => h.entry.id)).toEqual(s.first);
      if (s.total) expect(answer.total).toBe(s.total);
      if (s.matched) expect(answer.hits[0]!.matched).toBe(s.matched);
    }
  });
});

test("one typing mistake is a wrong, missing, extra or exchanged letter", () => {
  for (const word of ["amstra", "amosstra", "amistra", "amsotra", "amostr"]) expect(oneMistake(word, "amostra"), word).toBe(true);
  for (const word of ["amostra", "amsotar", "amos", "rtsoma"]) expect(oneMistake(word, "amostra"), word).toBe(false);
});

test("DEC-038, Q8: \"e\" before a number is part of a code", () => {
  const roads: [string, string][] = [["E 80", "Estrada Internacional"], ["EX 80", "Estrada Antiga"], ["EX 801", "Estrada Nova"]];
  const codes = prepare([
    ...roads.map(([code, name]): Entry => ({ id: code, n: [[name], [code, "c"]], t: "estrada" })),
    { id: "troço", n: [["Troço 3 e 4"]], t: "estrada" },
  ]);
  const ids = (text: string) => { const a = search(codes, text); return a.kind === "results" ? a.hits.map((h) => h.entry.id) : a.kind; };
  for (const text of ["E 80", "e80", "E-80"]) expect(ids(text), text).toEqual(["E 80"]);
  expect(ids("ex 80")).toEqual(["EX 80", "EX 801"]);
  for (const text of ["troço 3 e 4", "troço 3 4", "troço 4"]) expect(ids(text), text).toEqual(["troço"]);
});

test("M7: the search file has no name without a source", () => {
  expect(JSON.stringify(searchFile)).not.toContain("Sample Town");
});

test("at most 20 results are given, with the full number", () => {
  const many: Entry[] = Array.from({ length: 45 }, (_, i) => ({ id: String(i), n: [[`Ponte ${i}`]], t: "ponte" }));
  const answer = search(prepare(many), "ponte");
  expect(answer.kind === "results" && [answer.hits.length, answer.total]).toEqual([20, 45]);
});

describe("the search page", () => {
  const page = () => document.querySelector("main")!;
  const say = () => document.getElementById("estado")!.textContent!;
  const lines = () => [...document.querySelectorAll(".results li")].map((l) => l.textContent);
  const type = (text: string) => {
    const input = document.querySelector("input")!;
    input.value = text;
    input.dispatchEvent(new Event("input"));
    vi.advanceTimersByTime(PAUSE);
  };
  beforeEach(async () => {
    vi.useFakeTimers();
    document.body.innerHTML = new DOMParser().parseFromString(pages.get("/pesquisa/")!, "text/html").body.innerHTML;
    await start(async () => searchFile);
  });
  afterEach(() => vi.useRealTimers());

  test("H3: things with one name differ in the result", () => {
    type("amostra");
    expect(lines().slice(0, 2)).toEqual(["Amostra, município, em Distrito do Exemplo.", "Vila Amostra, povoação, em Amostra. Outro nome: Amostra."]);
    type("ponte velha");
    expect(lines()).toEqual([
      "Ponte Velha, ponte, em Amostra. Estado: removido.",
      "Ponte Velha, ponte, em Modelo. Ainda não tem artigo.",
      "Ponte Nova de Modelo, ponte, em Modelo. Antes: Ponte Velha. Ainda não tem artigo.",
    ]);
  });
  test("H3: no two lines of any search are the same", () => {
    for (const s of searches) { type(s.search); expect(new Set(lines()).size, s.search).toBe(lines().length); }
  });
  test("a thing without an article has no link", () => {
    type("túnel da prova");
    expect(lines()).toEqual(["Túnel da Prova, túnel, em Amostra. Estado: nunca abriu. Ainda não tem artigo."]);
    expect(page().querySelector(".results a")).toBeNull();
  });
  test("H4: each message says what to do", () => {
    const expected = { "": "Escreva um nome", a: "pelo menos duas letras", zzzz: "Nenhum resultado. Experimente", ["x".repeat(101)]: "demasiado longa. Use" };
    for (const [text, words] of Object.entries(expected)) { type(text); expect(say()).toContain(words); expect(lines()).toEqual([]); }
    expect(page().querySelector("a[href='/nomes/']")).not.toBeNull();
  });
  test("H4: a suggestion is a button that starts the search", () => {
    type("Amsotra");
    expect(say()).toBe("Nenhum resultado. Será que procura: Amostra?");
    page().querySelector<HTMLButtonElement>(".suggestions button")!.click();
    expect(document.querySelector("input")!.value).toBe("Amostra");
    expect(document.activeElement).toBe(document.querySelector("input"));
    expect(lines()[0]).toContain("Amostra, município");
  });
  test("H5: the number of results is in a status region, after a pause in typing", () => {
    expect(document.getElementById("estado")!.getAttribute("role")).toBe("status");
    type("túnel amostra");
    expect(say()).toBe("2 resultados.");
    const input = document.querySelector("input")!;
    input.value = "ponte";
    input.dispatchEvent(new Event("input"));
    expect(say()).toBe("2 resultados.");
  });
  test("H5: no accessibility problem with results, a suggestion or a message", async () => {
    vi.useRealTimers();
    document.documentElement.lang = "pt-PT";
    document.title = "Pesquisar";
    for (const text of ["ponte velha", "Amsotra", "zzzz"]) {
      document.querySelector("input")!.value = text;
      document.querySelector("form")!.dispatchEvent(new Event("submit", { cancelable: true }));
      const result = await axe.run(document, { rules: { "color-contrast": { enabled: false } } });
      expect(result.violations.map((v) => `${v.id}: ${v.nodes[0]?.html}`), text).toEqual([]);
    }
  });
  test("text from the box is never used as page code", () => {
    type("<img src=x onerror=alert(1)>");
    expect(page().querySelector("img")).toBeNull();
  });
  test("a file that does not open gives a message", async () => {
    document.body.innerHTML = new DOMParser().parseFromString(pages.get("/pesquisa/")!, "text/html").body.innerHTML;
    await start(async () => { throw new Error("no file"); });
    expect(document.getElementById("sem-pesquisa")!.textContent).toContain("não abriu");
    expect(document.querySelector("form")!.hidden).toBe(true);
  });
});

test("H8: the code loads one file, and sends and stores nothing", () => {
  const code = pageCode + searchCode;
  expect(code.match(/fetch\([^)]*\)/g)).toEqual(['fetch("/pesquisa.json")']);
  expect(code).not.toMatch(/localStorage|sessionStorage|indexedDB|cookie|sendBeacon|XMLHttpRequest|WebSocket|pushState|replaceState|location|innerHTML|https?:/);
});

test("H9: without scripts, the page leads to the list of all names", () => {
  const plain = new DOMParser().parseFromString(pages.get("/pesquisa/")!, "text/html");
  expect(plain.querySelector("form")!.hasAttribute("hidden")).toBe(true);
  expect(plain.getElementById("sem-pesquisa")!.textContent).toContain("lista de todos os nomes");
  expect(plain.querySelector("main a[href='/nomes/']")).not.toBeNull();
});
