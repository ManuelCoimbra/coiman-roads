import axe from "axe-core";
import { describe, expect, test } from "vitest";
import { ID } from "../src/content/base";
import { site } from "../src/content/extra";
import { lastVersion, type Content } from "../src/model";
import { buildSite, StoppedError } from "../src/site";
import styles from "../src/styles.css?raw";

const LONG = "m2hqa-v6x0p";
const { pages } = buildSite();
const paths = [...pages.keys()];
const load = (path: string, from = pages) => new DOMParser().parseFromString(from.get(path)!, "text/html");
const article = (thing: string, rest = "") => `/artigo/${thing}/${rest}`;
const text = (node: Element | Document | null | undefined) =>
  ((node && "body" in node ? node.body : node)?.textContent ?? "").replace(/\s+/g, " ");
const articles = site.articles.map((a) => [a.title, a.thing] as const);
const draft = () => structuredClone(site) as Content;

describe("D1: no scripts, except on the search page", () => {
  test.each(paths.filter((p) => p !== "/pesquisa/"))("%s has its text in the file and no script", (path) => {
    const html = pages.get(path)!;
    expect(html).not.toMatch(/<script|javascript:|\son[a-z]+=/i);
    expect(load(path).querySelector("h1")?.textContent).toBeTruthy();
  });
  test("an article shows its text, sources and links", () => {
    const page = load(article(ID.bridge));
    expect(text(page.querySelector(".intro"))).toContain("é uma ponte no município de Amostra");
    expect(text(page.querySelector(".sources"))).toContain("Relatório de Inspeção de Pontes 17");
    expect(page.querySelectorAll("main a[href^='/artigo/']").length).toBeGreaterThan(3);
  });
});

test("D2: one changed claim changes on every page that shows it", () => {
  const shows = (from: Map<string, string>, words: string) =>
    [article(ID.bridge), article(LONG)].map((p) => text(load(p, from)).includes(words));
  expect(shows(pages, "212 m")).toEqual([true, true]);
  const changed = draft();
  Object.assign(changed.claims.find((c) => c.id === "A14")!, { value: 215 });
  const after = buildSite(changed).pages;
  expect(shows(after, "215 m")).toEqual([true, true]);
  expect(shows(after, "212 m")).toEqual([false, false]);
});

describe("D3: required parts", () => {
  const required: [string, string, string[]][] = [
    ["road", ID.road, ["Estado", "Município"]], ["bridge", ID.bridge, ["Estado", "Município", "Suporta"]],
    ["tunnel", ID.tunnel, ["Estado", "Município", "Suporta"]], ["railway line", ID.line, ["Estado", "Município"]],
    ["station", ID.station, ["Estado", "Município", "Linha"]], ["settlement", ID.town, ["Município"]],
    ["administrative area", ID.amostra, ["Nível", "Faz parte de"]],
  ];
  test.each(required)("%s", (_, thing, labels) => {
    const page = load(article(thing));
    const shown = [...page.querySelectorAll(".facts dt")].map((d) => d.textContent);
    expect(shown).toEqual(expect.arrayContaining(labels));
    for (const d of page.querySelectorAll(".facts dd")) expect(d.textContent?.trim()).toBeTruthy();
    for (const id of ["fontes", "revisao", "relacionados"]) expect(page.getElementById(id)).not.toBeNull();
  });
  test("lists are in order, and a missing fact says Unknown", () => {
    expect(load(article(ID.road)).querySelectorAll(".points li")).toHaveLength(4);
    expect(load(article(ID.line)).querySelectorAll(".points li")).toHaveLength(2);
    expect(text(load(article(ID.oldBridge)).querySelector(".facts"))).toContain("SuportaDesconhecido");
    expect(text(load(article(ID.amostra)).querySelector(".facts"))).toContain("edição de 2025");
  });
  test("notices match the approved examples", () => {
    const notice = (thing: string) => text(load(article(thing)).querySelector(".notice"));
    expect(notice(ID.road)).toBe("11 afirmações com fonte: 9 verificadas, 2 provisórias. 1 valor desconhecido.");
    expect(notice(ID.bridge)).toBe("10 afirmações com fonte: 6 verificadas, 3 provisórias, 1 disputada.");
    expect(notice(ID.oldBridge)).toBe("5 afirmações com fonte: 2 verificadas, 3 provisórias. 1 valor desconhecido.");
    expect(notice(ID.tunnel)).toBe("5 afirmações com fonte: 3 verificadas, 2 provisórias.");
    expect(notice(ID.line)).toBe("7 afirmações com fonte: 6 verificadas, 1 provisória.");
    expect(notice(ID.station)).toBe("8 afirmações com fonte: 4 verificadas, 4 provisórias.");
    expect(notice(ID.town)).toBe("5 afirmações com fonte: 4 verificadas, 1 provisória.");
    expect(notice(ID.amostra)).toBe("6 afirmações com fonte: 6 verificadas. 1 valor desconhecido.");
  });
});

test("D4: the long article has at least 60 statements and a list of its sections", () => {
  const page = load(article(LONG));
  expect(Number(/^\d+/.exec(text(page.querySelector(".notice")))![0])).toBeGreaterThanOrEqual(60);
  const links = [...page.querySelectorAll(".contents a")].map((a) => a.getAttribute("href")!.slice(1));
  const headings = [...page.querySelectorAll(".body h2")].map((h) => h.id);
  expect(links).toEqual(headings);
});

describe("D5: no dead ends", () => {
  test.each(paths)("every link on %s leads somewhere", (path) => {
    const page = load(path);
    for (const a of page.querySelectorAll("a")) {
      const href = a.getAttribute("href")!;
      if (href.startsWith("#")) expect(page.getElementById(href.slice(1)), href).not.toBeNull();
      else expect(paths, href).toContain(href);
    }
    for (const b of page.querySelectorAll("button[popovertarget]")) expect(page.getElementById(b.getAttribute("popovertarget")!)).not.toBeNull();
    const ids = [...page.querySelectorAll("[id]")].map((e) => e.id);
    expect(new Set(ids).size).toBe(ids.length);
  });
  test("every page can be reached from the first page", () => {
    const seen = new Set(["/"]);
    for (const path of seen) for (const a of load(path).querySelectorAll("a[href^='/']")) seen.add(a.getAttribute("href")!);
    // The address of a retired identifier is only for old links.
    expect(paths.filter((p) => !seen.has(p))).toEqual([article("qjb4f-26fx1")]);
  });
  test("a thing without an article is plain text, and the list says so", () => {
    const list = load(article(ID.amostra)).querySelector("#areas")!.parentElement!;
    expect(text(list)).toContain("Freguesia da Prova");
    expect(list.querySelector("a")).toBeNull();
    expect(text(load("/"))).toContain("Freguesia da Prova, freguesia, em Amostra. Ainda não tem artigo.");
  });
});

test("D6: a shared name gives a choice with the type and place of each thing", () => {
  const choices = [...load("/nome/amostra/").querySelectorAll(".choices li")].map((li) => text(li));
  expect(choices).toEqual(["Amostra (município), município, em Distrito do Exemplo", "Vila Amostra, povoação, em Amostra"]);
  const names = load("/nomes/");
  expect(names.querySelector("a[href='/nome/amostra/']")).not.toBeNull();
  for (const old of ["Amostra-Rio", "EX 12", "VAM"]) expect(text(names)).toContain(`${old}: ver`);
  expect(text(names)).not.toContain("Sample Town");
});

describe("D7: every statement opens its source", () => {
  test.each(articles)("%s", (_, thing) => {
    const page = load(article(thing));
    for (const b of page.querySelectorAll(".mark button")) {
      const panel = page.getElementById(b.getAttribute("popovertarget")!)!;
      expect(text(panel)).toMatch(/Verificada|Provisória|Disputada|Sem fonte/);
      if (!text(panel).includes("Sem fonte")) expect(panel.querySelector("a[href^='#fonte-']")).not.toBeNull();
    }
  });
  test("the panel gives the place in the source", () => {
    expect(text(load(article(ID.bridge)).getElementById("f-A14"))).toContain("Relatório de Inspeção de Pontes 17, página 2");
  });
  test("each evidence word is explained", () => {
    const words = text(load("/palavras/"));
    for (const word of ["Verificada", "Provisória", "Disputada", "Sem fonte", "Desconhecido"]) expect(words).toContain(word);
  });
});

describe("D8: versions", () => {
  test("two versions can be compared, with the reason", () => {
    const page = text(load(article(ID.bridge, "comparar-1-2/")));
    expect(page).toContain("Os algarismos foram trocados ao ler o relatório.");
    expect(page).toMatch(/Antes221 m.*Depois212 m/);
    const all = text(load(article(ID.bridge, "comparar-1-3/")));
    expect(all).toContain("A ponte reabriu a 20 de janeiro de 2026.");
    expect(all).toMatch(/está encerrada temporariamente.*está em serviço/);
  });
  test("the first version is shown as it was", () => {
    const page = text(load(article(ID.bridge, "versao-1/")));
    expect(page).toContain("221 m");
    expect(page).not.toContain("212 m");
    expect(page).not.toContain("20 de janeiro de 2026");
    expect(page).toContain("Versão antiga.");
  });
});

describe("D9: states are written in words", () => {
  const panel = (thing: string, claim: string) => text(load(article(thing)).getElementById(`f-${claim}`));
  test("correction", () => {
    expect(text(load(article(ID.bridge)).querySelector(".facts"))).toContain("Corrigida");
    expect(panel(ID.bridge, "A14")).toContain("Antes dizia: 221 m.");
  });
  test("dispute", () => {
    expect(text(load(article(ID.bridge)).querySelector(".body"))).toContain("Disputada");
    expect(panel(ID.bridge, "A20")).toMatch(/Posição: 1949.*Posição: 1950.*Porque não está resolvida/);
  });
  test("overdue check", () => {
    expect(text(load(article(LONG)).querySelector(".facts"))).toContain("Verificação em atraso");
    expect(panel(LONG, "E6")).toContain("Esta informação pode ter mudado.");
  });
  test("needs correction, and a lost source", () => {
    const page = load(article(ID.halt));
    expect(text(page.querySelector(".alert"))).toContain("Este artigo precisa de correção.");
    expect(text(page.querySelector(".facts"))).toContain("Sem fonte");
  });
});

describe("D10: a stop result prevents the build", () => {
  test("a planted mistake stops everything", () => {
    const bad = draft();
    bad.claims.find((c) => c.id === "A1")!.checked!.by = "Claude Code";
    expect(() => buildSite(bad)).toThrow(StoppedError);
  });
  test("a claim without a source stops a published article", () => {
    const bad = draft();
    bad.articles.find((a) => a.thing === ID.halt)!.status = "published";
    expect(() => buildSite(bad)).toThrow(/K24/);
  });
});

describe("D11: automatic accessibility check", () => {
  test.each(paths)("%s", async (path) => {
    const page = load(path);
    document.documentElement.lang = page.documentElement.lang;
    document.title = page.title;
    document.body.innerHTML = page.body.innerHTML;
    // jsdom has no layout, so contrast is checked in the browser.
    const result = await axe.run(document, { rules: { "color-contrast": { enabled: false } } });
    expect(result.violations.map((v) => `${v.id}: ${v.nodes[0]?.html}`)).toEqual([]);
  });
});

test.each(paths)("D13: %s is labelled and names no other computer", (path) => {
  const html = pages.get(path)!;
  expect(text(load(path).querySelector(".experimental"))).toBe("Protótipo experimental. Tudo nesta página é inventado.");
  expect(html.replace('src="/pesquisa.js"', "")).not.toMatch(/https?:|src=|url\(/i);
  expect(load(path).querySelector("meta[http-equiv]")?.getAttribute("content")).toContain("default-src 'none'; style-src 'self'");
});

test("every article has a version, a reviewer and a note about AI help", () => {
  for (const a of site.articles) {
    expect(lastVersion(a).reviewer).toBeTruthy();
    expect(text(load(article(a.thing)))).toContain("ajuda de inteligência artificial");
  }
});

test("D12: the hidden word before a source number keeps its space", () => {
  expect(text(load(article(ID.bridge)).querySelector("button[popovertarget]"))).toMatch(/^Fontes? \d/);
  expect(styles).toMatch(/\.hidden \{[^}]*white-space: pre;/);
});
