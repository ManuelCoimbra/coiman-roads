import { describe, expect, it } from "vitest";
import { compareRevisions, compareWords } from "../src/compare";
import {
  citationsOf,
  type Collection,
  currentRevision,
  expandCollection,
  factsOf,
  lacksSource,
  OWN_SECTIONS,
  plainText,
  SHARED_SECTIONS,
  sectionsFor,
  sourceOrder,
} from "../src/model";
import { validateCollection } from "../src/validate";
import { claimOf, content, stored } from "./content";

const problemsAfter = (change: (collection: Collection) => void): string[] => {
  const collection = content();
  change(collection);
  return validateCollection(collection);
};

describe("content checks", () => {
  it("accepts the supplied content", () => {
    expect(validateCollection(content())).toEqual([]);
  });

  it.each<[string, RegExp, (collection: Collection) => void]>([
    ["a missing source", /r1 cites missing source src-x/, (all) => { claimOf(all, 0, 1, "r1").citations[0].sourceId = "src-x"; }],
    ["a citation without a location", /r1 gives no location/, (all) => { claimOf(all, 0, 1, "r1").citations[0].location = ""; }],
    ["a related article that is missing", /links to missing article nowhere/, ({ articles }) => { articles[0].related[0].articleId = "nowhere"; }],
    ["a link in the text to a missing article", /r2 links to missing article nowhere/, (all) => { claimOf(all, 0, 2, "r2").text = "See [[nowhere|this]]."; }],
    ["a repeated entity identifier", /Entity .* is used more than once/, ({ articles }) => { articles[1].entityId = articles[0].entityId; }],
    ["a repeated claim identifier", /claim r1 is used more than once/, (all) => { claimOf(all, 0, 1, "r2").id = "r1"; }],
    ["an unknown kind", /unknown kind canal/, ({ articles }) => { (articles[0] as { kind: string }).kind = "canal"; }],
    ["a section of another kind", /r3 uses unknown section platforms/, (all) => { claimOf(all, 0, 2, "r3").section = "platforms"; }],
    ["an article without an introduction", /has no introduction/, ({ articles }) => { articles[4].revisions[0].claims = articles[4].revisions[0].claims.filter((claim) => claim.section !== "lead"); }],
    ["a value written twice", /r1 repeats its value/, (all) => { claimOf(all, 0, 2, "r1").text = "It is 13 km long."; }],
    ["a value that is missing", /r3 uses a value that it does not have/, (all) => { claimOf(all, 0, 2, "r3").text = "It is {value} long."; }],
    ["a key fact without a value", /k1 is a key fact without/, (all) => { delete claimOf(all, 0, 2, "k1").fact; }],
    ["a timeline entry without a year", /r7 has no year/, (all) => { claimOf(all, 0, 2, "r7").when = "long ago"; }],
    ["an exit without a distance", /x1 does not match a list of exits/, (all) => { delete claimOf(all, 0, 2, "x1").stop; }],
    ["a train without stations", /t1 does not match a list of trains/, (all) => { delete claimOf(all, 2, 3, "t1").service; }],
    ["a census row without a number", /p1 does not match a population table/, (all) => { delete claimOf(all, 3, 1, "p1").census; }],
    ["two numbers for one census", /p6 gives two different numbers/, (all) => { claimOf(all, 3, 2, "p6").fact!.value = "18,500"; }],
    ["a map link to a missing article", /Map links to missing article nowhere/, ({ map }) => { map.places[0].articleId = "nowhere"; }],
    ["a picture without a licence", /Picture of .* has no licence/, ({ articles }) => { articles[0].picture.licence = ""; }],
    ["an impossible date", /invalid published date/, ({ sources }) => { sources[0].published = "2024-02-31"; }],
    ["a source without a licence", /has no licence/, ({ sources }) => { sources[0].licence = ""; }],
    ["a version without a reason", /has no reason/, ({ articles }) => { articles[0].revisions[1].reason = ""; }],
    ["a dispute with one position", /without two positions and a reason/, (all) => {
      const claim = claimOf(all, 1, 2, "b3");
      if (claim.state === "disputed") claim.positions.pop();
    }],
    ["a dispute missing from the article status", /disagree about being disputed/, ({ articles }) => { articles[1].editorialState = "published"; }],
    ["a correction without a change", /no different earlier wording/, (all) => { claimOf(all, 2, 1, "s2").fact = claimOf(all, 2, 2, "s2").fact; }],
    ["an article without versions", /has no version/, ({ articles }) => { articles[3].revisions = []; }],
  ])("reports %s", (_name, expected, change) => {
    expect(problemsAfter(change).join("\n")).toMatch(expected);
  });
});

describe("versions stored as changes", () => {
  it("rebuilds every version without changing an earlier one", () => {
    const station = content().articles[2];
    expect(station.revisions.map((revision) => revision.claims.length)).toEqual([12, 12, 13]);
    expect(station.revisions.map((revision) => plainText(revision.claims.find((claim) => claim.id === "s2")!))).toEqual([
      "The station has three platforms.",
      "The station has two platforms in use and one closed platform.",
      "The station has two platforms in use and one closed platform.",
    ]);
  });

  it("removes claims", () => {
    const collection = stored();
    collection.articles[2].revisions[2].removed = ["s7"];
    const ids = expandCollection(collection).articles[2].revisions.map((revision) => revision.claims.some((claim) => claim.id === "s7"));
    expect(ids).toEqual([true, true, false]);
  });
});

describe("C6: one model for five kinds of article", () => {
  it("covers each kind once, with the same shared fields", () => {
    const { articles } = content();
    expect(articles.map((article) => article.kind).sort()).toEqual(["bridge", "historical", "road", "station", "town"]);
    expect(new Set(articles.map((article) => Object.keys(article).sort().join())).size).toBe(1);
  });

  it("uses every shared section and every section of its own", () => {
    for (const article of content().articles) {
      const used = new Set(currentRevision(article).claims.map((claim) => claim.section));
      for (const section of [...SHARED_SECTIONS, ...OWN_SECTIONS[article.kind]]) {
        expect(sectionsFor(article.kind)).toContain(section);
        if (section.id !== "facts") expect(used, article.id).toContain(section.id);
      }
      expect(factsOf(currentRevision(article)).length, article.id).toBeGreaterThanOrEqual(3);
    }
  });

  it("gives the road the same length in its facts and its list of exits", () => {
    const { claims } = currentRevision(content().articles[0]);
    const length = claims.find((claim) => claim.fact?.label === "Length")!.fact!.value;
    expect(parseFloat(length)).toBe(Math.max(...claims.map((claim) => claim.stop?.km ?? 0)));
  });
});

describe("sources", () => {
  it("numbers every cited source once", () => {
    for (const article of content().articles) {
      const cited = new Set(currentRevision(article).claims.flatMap(citationsOf).map((item) => item.sourceId));
      const order = sourceOrder(article);
      expect(new Set(order)).toEqual(cited);
      expect(order).toHaveLength(cited.size);
    }
  });

  it("treats a dispute as unsourced when one position has no source", () => {
    const claim = claimOf(content(), 1, 2, "b3");
    expect(lacksSource(claim)).toBe(false);
    if (claim.state === "disputed") claim.positions[0].citations = [];
    expect(lacksSource(claim)).toBe(true);
  });
});

describe("C3: comparing versions", () => {
  it("finds added, removed and changed claims", () => {
    const [, , station] = content().articles;
    const [one, two, three] = station.revisions;
    expect(compareRevisions(one, two).map(({ type, claimId }) => [type, claimId])).toEqual([["changed", "s2"]]);
    expect(compareRevisions(two, three).map(({ type, claimId }) => [type, claimId])).toEqual([["added", "s4"]]);
    expect(compareRevisions(three, two).map(({ type, claimId }) => [type, claimId])).toEqual([["removed", "s4"]]);
    expect(compareRevisions(two, two)).toEqual([]);
  });

  it("notices a changed source when the wording stays the same", () => {
    const [before] = content().articles[0].revisions;
    const after = structuredClone(before);
    after.claims[0].citations = [{ sourceId: "src-a1", location: "Entry 102" }];
    expect(compareRevisions(before, after)).toHaveLength(1);
  });

  it.each([
    ["The station has three platforms.", "The station has two platforms in use."],
    ["", "New text"],
    ["Old text", ""],
    ["Same", "Same"],
  ])("rebuilds both wordings from the word comparison: %j and %j", (before, after) => {
    const parts = compareWords(before, after);
    const text = (skip: string) => parts.filter((part) => part.type !== skip).map((part) => part.text).join(" ").trim();
    expect(text("added")).toBe(before);
    expect(text("removed")).toBe(after);
  });
});
