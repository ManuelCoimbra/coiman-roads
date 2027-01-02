// Every case comes from docs/planning/27-09-good-and-bad-examples.md and keeps its identifier.
import { describe, expect, test } from "vitest";
import { runChecks } from "../src/checks";
import { base, common, fact, ID, name, relation } from "../src/content/base";
import { site } from "../src/content/extra";
import { countNotice, type Claim, type Content, type Picture } from "../src/model";

const TODAY = "2027-01-01";
type Loose = Record<string, any>; // Planted mistakes break the types on purpose.
interface Draft { things: Loose[]; retired: Loose; sources: Loose[]; claims: Loose[]; earlier: Loose[]; articles: Loose[]; pictures: Loose[] }

const picture: Picture = {
  id: "I1", creator: "autor de exemplo", rightsHolder: "autor de exemplo", licence: "CC BY 4.0", source: "desenho próprio",
  permittedUses: "todos", caption: "A ponte", description: "Desenho de uma ponte com três arcos.", label: "illustration",
};
const good: Content = { ...base, pictures: [picture] };

const claim = (d: Draft, id: string) => d.claims.find((c) => c.id === id)!;
const article = (d: Draft, thing: string) => d.articles.find((a) => a.thing === thing)!;
const source = (d: Draft, id: string) => d.sources.find((s) => s.id === id)!;
const checksOf = (change: (d: Draft) => void, notice?: typeof countNotice) => {
  const draft = structuredClone(good) as unknown as Draft;
  change(draft);
  return [...new Set(runChecks(draft as unknown as Content, TODAY, notice).map((r) => r.check))].sort();
};
const renameEverywhere = (d: Draft, from: string, to: string) =>
  Object.assign(d, JSON.parse(JSON.stringify(d).replaceAll(from, to)));

const bridgeParts = (id: string, title: string): Claim[] => [
  name("Z1", title, "official", id, "?", "..", "Verified", "S2, página 1"),
  relation("Z2", "is in", ID.amostra, id, "?", "..", "Provisional", "S7, linha 4"),
  fact("Z3", "state", "Operational", undefined, id, "1990", "..", "Verified", "S2, página 1"),
];

test("the good examples pass every check", () => {
  expect(runChecks(good, TODAY)).toEqual([]);
});

test("the site content has only the two expected notices", () => {
  expect(runChecks(site, TODAY).map((r) => [r.check, r.record, r.result])).toEqual([["K21", "E6", "notice"], ["K24", ID.halt, "notice"]]);
});

describe("borderline examples pass", () => {
  const cases: [string, (d: Draft) => void][] = [
    ["G1 state checked exactly 12 months ago", (d) => { source(d, "S1").read = "2026-01-01"; claim(d, "A1").checked.on = "2026-01-01"; }],
    ["G2 count with the same first and last day", (d) => { Object.assign(claim(d, "A17"), { from: "2021-04-01", to: "2021-04-01" }); }],
    ["G3 name that starts and ends in one year", (d) => { Object.assign(claim(d, "N10"), { from: "1931", to: "1931" }); }],
    ["G4 source published on the day it was read", (d) => { source(d, "S4").published = source(d, "S4").read; }],
    ["G5 29 February in a leap year", (d) => { claim(d, "A22").from = "1952-02-29"; }],
    ["G6 platforms counted 23 months ago", (d) => {
      Object.assign(source(d, "S4"), { published: "2025-01", read: "2025-02-01" });
      claim(d, "A19").checked.on = "2025-02-01";
    }],
    ["G7 ended state checked in 2020", (d) => { source(d, "S3").read = "2020-01-01"; claim(d, "A3").checked.on = "2020-02-01"; }],
  ];
  test.each(cases)("%s", (_, change) => expect(checksOf(change)).toEqual([]));
});

describe("bad examples are caught, and nothing else is reported", () => {
  const cases: [string, string[], (d: Draft) => void][] = [
    ["B1 unknown type", ["K1"], (d) => { d.things.push({ id: "0000a-0000b", type: "ferry" }); }],
    ["B2 thing without a name", ["K2"], (d) => { d.claims = d.claims.filter((c) => c.id !== "N12"); }],
    ["B3 number without a unit", ["K3"], (d) => { delete claim(d, "A14").unit; }],
    ["B4 population without an area", ["K3"], (d) => { delete claim(d, "A17").area; }],
    ["B5 evidence word Probably", ["K4"], (d) => { claim(d, "A10").evidence = "Probably"; }],
    ["B6 identifier used twice", ["K5"], (d) => { d.things.push({ ...d.things[5] }); }],
    ["B7 identifier with the letter o", ["K5"], (d) => { renameEverywhere(d, ID.halt, "qnp13-g19bo"); }],
    ["B8 old identifier points to nothing", ["K6"], (d) => { d.retired["qjb4f-26fx1"] = "00000-00000"; }],
    ["B9 second bridge with the same official name", ["K7"], (d) => {
      d.things.push({ id: "0000a-0000b", type: "bridge" });
      d.claims.push(...bridgeParts("0000a-0000b", "Ponte de São Exemplo"));
    }],
    ["B10 source S99", ["K8"], (d) => { claim(d, "A10").refs[0].source = "S99"; }],
    ["B11 bridge carries a town", ["K9"], (d) => { claim(d, "L11").target = ID.town; }],
    ["B12 relationship stored twice", ["K9"], (d) => { d.claims.push({ ...claim(d, "L12"), id: "L12b" }); }],
    ["B13 parish in two higher areas", ["K10"], (d) => { d.claims.push({ ...claim(d, "L2"), id: "L2b", target: ID.district }); }],
    ["B14 two areas inside each other", ["K10"], (d) => { claim(d, "L1").target = ID.parish; }],
    ["B15 position used twice", ["K11"], (d) => { claim(d, "P3").position = 2; }],
    ["B16 distance goes down", ["K11"], (d) => { claim(d, "P3").distance = 1.2; }],
    ["B17 provisional without a source", ["K12"], (d) => { claim(d, "A10").refs = []; }],
    ["B18 source without a place", ["K12"], (d) => { claim(d, "A10").refs[0].place = ""; }],
    ["B19 source without a rights decision", ["K13"], (d) => { delete source(d, "S5").rights; }],
    ["B20 verified without a reviewer", ["K14"], (d) => { claim(d, "A1").checked.by = ""; }],
    ["B21 reviewer is Claude Code", ["K14"], (d) => { claim(d, "A1").checked.by = "Claude Code"; }],
    ["B22 disputed with one position", ["K15"], (d) => { claim(d, "A20").positions.pop(); }],
    ["B23 calculated value is stored", ["K16"], (d) => {
      d.claims.push(fact("Z1", "populationChange", 256, "residentes", ID.town, "2011-04-01", "2021-04-01", "Verified", "S6, quadro 3"));
    }],
    ["B24 30 February", ["K17"], (d) => { claim(d, "A22").from = "1952-02-30"; }],
    ["B25 empty date", ["K17", "K20"], (d) => { claim(d, "A3").from = ""; }],
    ["B26 name ends before it starts", ["K18"], (d) => { Object.assign(claim(d, "N10"), { from: "1890", to: "1880" }); }],
    ["B27 source read before it was published", ["K19"], (d) => { source(d, "S4").published = "2026-02-01"; }],
    ["B28 check in the future", ["K19"], (d) => { claim(d, "A1").checked.on = "2028-01-07"; }],
    ["B29 removed bridge in use again", ["K20"], (d) => {
      claim(d, "A4").to = "1960";
      d.claims.push({ ...claim(d, "A4"), id: "A4b", value: "Operational", from: "1960", to: ".." });
    }],
    ["B30 gap of a year between states", ["K20"], (d) => { claim(d, "A3").from = "1951-11"; }],
    ["B31 state checked on 31 December 2025", ["K21"], (d) => { source(d, "S1").read = "2025-12-30"; claim(d, "A1").checked.on = "2025-12-31"; }],
    ["B32 version without a reason", ["K22"], (d) => { article(d, ID.bridge).versions[1].reason = ""; }],
    ["B33 version 3 directly after version 1", ["K22"], (d) => { article(d, ID.bridge).versions.splice(1, 1); }],
    ["B34 road without points in order", ["K23"], (d) => { article(d, ID.road).versions[0].text.sections.shift(); }],
    ["B35 article shows a story without a source", ["K24"], (d) => { article(d, ID.town).versions[0].text.intro += " {A21}"; }],
    ["B36 link to a missing article", ["K25"], (d) => {
      const text = article(d, ID.station).versions[0].text;
      text.intro = text.intro.replace(ID.town, "00000-00000");
    }],
    ["B37 two articles with one title", ["K25"], (d) => { article(d, ID.town).title = "Amostra"; article(d, ID.amostra).title = "Amostra"; }],
    ["B39 picture without a description", ["K27"], (d) => { d.pictures[0]!.description = ""; }],
    ["B40 illustration used as evidence", ["K27"], (d) => { d.pictures[0]!.evidenceFor = ["A14"]; }],
    ["B41 two lengths at one time", ["K28"], (d) => { d.claims.push({ ...claim(d, "A14"), id: "A14b", value: 230 }); }],
  ];
  test.each(cases)("%s", (_, expected, change) => expect(checksOf(change)).toEqual(expected));

  test("B38 notice says disputed, but no claim is", () => {
    const wrong: typeof countNotice = (c, thing, text) => {
      const n = countNotice(c, thing, text);
      return thing === ID.road ? { ...n, Disputed: 1 } : n;
    };
    expect(checksOf(() => {}, wrong)).toEqual(["K26"]);
  });
  test("B38, second form: the text says disputed, but the claim is not", () => {
    expect(checksOf((d) => { article(d, ID.road).versions[0].text.sections[1].paragraphs.push("{A13|A extensão está disputada}."); })).toEqual(["K26"]);
  });
  test("a sentence without a claim is caught", () => {
    expect(checksOf((d) => { article(d, ID.town).versions[0].text.intro += " É uma vila muito bonita."; })).toEqual(["K24"]);
  });
  test("reports never repeat the text of a record", () => {
    const draft = structuredClone(good) as unknown as Draft;
    claim(draft, "A10").evidence = "texto privado";
    expect(JSON.stringify(runChecks(draft as unknown as Content, TODAY))).not.toContain("privado");
  });
  test("the helper for claims gives no reviewer to a claim without a source", () => {
    expect(common("Z", ID.town, "?", "?", "Unverified", "")).not.toHaveProperty("checked");
  });
});
