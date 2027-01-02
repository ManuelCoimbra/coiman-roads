import { addMonths, range } from "./dates";
import {
  countNotice, EVIDENCE, lastVersion, LINK, parseText, rowsOf, shownClaims, STATES, textAt, THING_TYPES,
  type Claim, type Content, type Notice, type Ref, type Relation, type ThingType,
} from "./model";

// The 28 checks of docs/planning/27-09-quality-checks.md.
export type Result = "stop" | "look" | "notice";
/** Reports name the check and the record, and never repeat the text. */
export interface Report { check: string; record: string; result: Result; problem: string }

const ID = /^[0-9a-hjkmnp-tv-z]{5}-[0-9a-hjkmnp-tv-z]{5}$/;
const AI_TOOL = /claude|chatgpt|\bgpt|gemini|copilot|\b(ai|ia)\b/i;
const INFRASTRUCTURE: ThingType[] = ["road", "bridge", "tunnel", "railway-line", "station"];
const PLACES: ThingType[] = [...INFRASTRUCTURE, "settlement"];
const ALLOWED: Record<Relation, [ThingType[], ThingType[]]> = {
  "is in": [PLACES, ["administrative-area"]],
  "is part of": [["administrative-area"], ["administrative-area"]],
  carries: [["bridge", "tunnel"], ["road", "railway-line"]],
  serves: [["station"], ["settlement"]],
  replaces: [[...THING_TYPES], [...THING_TYPES]],
};
const NEXT_STATES: Record<string, string[]> = {
  "Not opened": ["Operational", "Removed"],
  Operational: ["Temporarily closed", "Closed", "Removed"],
  "Temporarily closed": ["Operational", "Closed", "Removed"],
  Closed: ["Operational", "Removed"],
  Removed: [],
  Unknown: [...STATES],
};
const ONE_VALUE = ["length", "area", "population", "platforms", "level"];

const allRefs = (c: Claim): Ref[] => [...c.refs, ...(c.positions ?? []).flatMap((p) => p.refs)];
const overlaps = (a: Claim, b: Claim) => {
  const [af, at, bf, bt] = [range(a.from), range(a.to), range(b.from), range(b.to)];
  return !!af && !!at && !!bf && !!bt && af[0] <= bt[1] && bf[0] <= at[1];
};
const duplicates = (values: string[]) => [...new Set(values.filter((v, i) => values.indexOf(v) !== i))];

/** The last day on which the last check of a claim still counts. Undefined when there is no limit. */
export function checkAgainAfter(c: Claim): string | undefined {
  if (!c.checked || c.evidence === "Unverified" || c.evidence === "Unknown" || !range(c.checked.on)) return undefined;
  const field = c.kind === "fact" ? c.field : undefined;
  if (field === "history" || (c.to !== ".." && field !== "population")) return undefined;
  return addMonths(c.checked.on, field === "state" || field === "manager" ? 12 : 24);
}

export function runChecks(content: Content, today: string, notice: typeof countNotice = countNotice): Report[] {
  const reports: Report[] = [];
  const report = (check: string, record: string, problem: string, result: Result = "stop") =>
    reports.push({ check, record, result, problem });
  const { things, sources, claims } = content;
  const thing = new Map(things.map((t) => [t.id, t]));
  const source = new Map(sources.map((s) => [s.id, s]));
  const of = (id: string) => claims.filter((c) => c.thing === id);
  // Earlier copies follow the same rules for form, sources and dates.
  const copies: Claim[] = [...claims, ...content.earlier];

  // Structure
  for (const t of things) {
    if (!THING_TYPES.includes(t.type)) { report("K1", t.id, "type is not in the list"); continue; }
    const own = of(t.id);
    const missing: string[] = [];
    if (!own.some((c) => c.kind === "name")) missing.push("name");
    if (t.type === "administrative-area") {
      if (!own.some((c) => c.kind === "fact" && c.field === "level")) missing.push("level");
    } else if (!own.some((c) => c.kind === "relation" && c.relation === "is in")) missing.push("municipality");
    if (INFRASTRUCTURE.includes(t.type) && !own.some((c) => c.kind === "fact" && c.field === "state")) missing.push("state");
    if (missing.length) report("K2", t.id, `missing: ${missing.join(", ")}`);
  }
  for (const c of copies) {
    if (c.kind === "fact") {
      if (typeof c.value === "number" && !c.unit) report("K3", c.id, "number without a unit");
      if (c.field === "population" && (!c.area || c.from === "?")) report("K3", c.id, "population without a date or an area");
    }
    if (c.kind === "row" && c.distance !== "?" && !c.unit) report("K3", c.id, "distance without a unit");
    const state = c.kind === "fact" && c.field === "state" ? c.value : c.kind === "row" ? c.state : undefined;
    if (!EVIDENCE.includes(c.evidence)) report("K4", c.id, "evidence word is not in the list");
    if (state !== undefined && !(STATES as readonly unknown[]).includes(state)) report("K4", c.id, "state is not in the list");
  }

  // Identifiers
  const identifiers = [...things.map((t) => t.id), ...Object.keys(content.retired)];
  for (const id of new Set(identifiers)) if (!ID.test(id)) report("K5", id, "wrong form");
  for (const id of duplicates(identifiers)) report("K5", id, "used more than once");
  for (const id of duplicates(claims.map((c) => c.id))) report("K5", id, "claim identifier used more than once");
  for (const [old, target] of Object.entries(content.retired)) if (!thing.has(target)) report("K6", old, "points to nothing");
  const official = claims.filter((c) => c.kind === "name").filter((c) => c.nameKind === "official")
    .map((c) => `${thing.get(c.thing)?.type}: ${c.value}`);
  for (const name of duplicates(official)) report("K7", name.split(":")[0]!, "two things share an official name", "look");

  // References and relationships
  for (const c of copies) {
    const target = c.kind === "relation" || c.kind === "row" ? c.target : undefined;
    if (!thing.has(c.thing) || (target !== undefined && !thing.has(target))) report("K8", c.id, "names a thing that does not exist");
    if (allRefs(c).some((r) => !source.has(r.source))) report("K8", c.id, "names a source that does not exist");
  }
  const relations = claims.filter((c) => c.kind === "relation");
  for (const [i, c] of relations.entries()) {
    const [a, b] = [thing.get(c.thing), thing.get(c.target)];
    const [from, to] = ALLOWED[c.relation];
    if (a && b && (!from.includes(a.type) || !to.includes(b.type) || (c.relation === "replaces" && a.type !== b.type))) {
      report("K9", c.id, "joins types that are not allowed");
    }
    if (relations.slice(0, i).some((o) => o.thing === c.thing && o.target === c.target && o.relation === c.relation && overlaps(o, c))) {
      report("K9", c.id, "stored twice");
    }
  }
  const above = relations.filter((c) => c.relation === "is part of");
  for (const area of things.filter((t) => t.type === "administrative-area")) {
    const own = above.filter((c) => c.thing === area.id);
    const district = of(area.id).some((c) => c.kind === "fact" && c.field === "level" && c.value === "District");
    if (own.some((c, i) => own.slice(0, i).some((o) => overlaps(o, c)))) report("K10", area.id, "two higher areas at one date");
    if (!district && !own.length) report("K10", area.id, "no higher area");
    const seen = new Set<string>();
    for (let next: string | undefined = area.id; next; next = above.find((c) => c.thing === next)?.target) {
      if (seen.has(next)) { report("K10", area.id, "inside itself"); break; }
      seen.add(next);
    }
  }
  for (const t of things) for (const list of ["points", "stations"] as const) {
    const rows = rowsOf(content, t.id, list);
    if (duplicates(rows.map((r) => String(r.position))).length) report("K11", t.id, "position used twice");
    const distances = rows.map((r) => r.distance).filter((d) => d !== "?");
    if (distances.some((d, i) => i > 0 && d < distances[i - 1]!)) report("K11", t.id, "distance goes down", "look");
  }

  // Origin and evidence
  for (const c of copies) {
    const refs = allRefs(c);
    const unsupported = c.evidence === "Unverified" || c.evidence === "Unknown";
    if ((!unsupported && !refs.length) || refs.some((r) => !r.place.trim())) report("K12", c.id, "no source, or no place in it");
    if (c.evidence === "Verified" && (!c.checked?.by.trim() || !c.checked.on || AI_TOOL.test(c.checked.by))) {
      report("K14", c.id, "verified without a person and a date");
    }
    if (c.evidence === "Disputed" && ((c.positions ?? []).filter((p) => p.refs.length).length < 2 || !c.reason)) {
      report("K15", c.id, "needs two positions with sources, and a reason");
    }
    if (c.kind === "fact" && c.field === "populationChange") report("K16", c.id, "calculated value is stored");
  }
  for (const s of sources) if (!s.rights) report("K13", s.id, "no rights decision");
  const facts = claims.filter((c) => c.kind === "fact").filter((c) => ONE_VALUE.includes(c.field) && c.evidence !== "Disputed");
  for (const [i, c] of facts.entries()) {
    if (facts.slice(0, i).some((o) => o.thing === c.thing && o.field === c.field && o.value !== c.value && overlaps(o, c))) {
      report("K28", c.id, "two values at the same time");
    }
  }

  // Dates and states
  const validDates = (record: string, ...dates: string[]) => {
    if (dates.some((d) => !range(d))) report("K17", record, "date is empty or does not exist");
  };
  for (const s of sources) {
    validDates(s.id, s.published, s.read);
    const published = range(s.published);
    if (s.published !== "?" && published && published[0] > s.read) report("K19", s.id, "read before it was published");
  }
  for (const c of copies) {
    validDates(c.id, c.from, c.to, ...(c.checked ? [c.checked.on] : []));
    const [from, to] = [range(c.from), range(c.to)];
    if (from && to && to[1] < from[0]) report("K18", c.id, "ends before it starts");
    if (c.checked) {
      const on = c.checked.on;
      if (on > today) report("K19", c.id, "checked in the future");
      else if (allRefs(c).some((r) => (source.get(r.source)?.read ?? "") > on)) report("K19", c.id, "checked before its source was read");
    }
  }
  for (const t of things) {
    const states = of(t.id).filter((c) => c.kind === "fact").filter((c) => c.field === "state");
    for (const [i, next] of states.entries()) {
      const before = states[i - 1];
      if (!before) continue;
      if (!NEXT_STATES[String(before.value)]?.includes(String(next.value))) report("K20", next.id, "change of state is not allowed");
      const [end, start] = [range(before.to), range(next.from)];
      if (!end || !start || end[1] < start[0] || start[1] < end[0]) report("K20", next.id, "gap or overlap between states", "look");
    }
  }
  for (const c of claims) {
    const limit = checkAgainAfter(c);
    if (limit && limit < today) report("K21", c.id, "a new check is due", "notice");
  }

  // Versions and articles
  const titles = content.articles.map((a) => a.title.toLocaleLowerCase("pt"));
  for (const title of duplicates(titles)) {
    report("K25", content.articles.find((a) => a.title.toLocaleLowerCase("pt") === title)!.thing, "title used twice");
  }
  for (const a of content.articles) {
    const complete = a.versions.every((v, i) =>
      v.number === i + 1 && v.reason.trim() && v.author && v.reviewer && range(v.date)
      && (i === 0 ? v.kind === "first" && v.text : v.changed.length > 0 && v.date >= a.versions[i - 1]!.date)
      && v.changed.every((id) => copies.some((c) => c.id === id)));
    if (!a.versions.length || !complete) { report("K22", a.thing, "versions are not complete or not in order"); if (!a.versions.length) continue; }
    const type = thing.get(a.thing)?.type;
    if (!type) { report("K8", a.thing, "article about a thing that does not exist"); continue; }
    const text = textAt(a);
    const list = type === "road" ? "points" : type === "railway-line" ? "stations" : undefined;
    if (!text.intro.trim() || !text.sections.length || (list && !text.sections.some((s) => s.list === list && rowsOf(content, a.thing, list).length))) {
      report("K23", a.thing, "a required part is missing");
    }
    const passages = [text.intro, ...text.sections.flatMap((s) => s.paragraphs ?? [])];
    const withoutClaim = passages.some((p) => p.replace(/\{[^}]*\}/g, "{}").split(/(?<=[.!?])\s+/).some((s) => s && !s.includes("{}")));
    const shown = shownClaims(content, a.thing, text).map((id) => claims.find((c) => c.id === id));
    if (withoutClaim || shown.some((c) => !c)) report("K24", a.thing, "a statement has no claim");
    if (shown.some((c) => c && c.evidence !== "Unknown" && !allRefs(c).length)) {
      // An article that already needs correction must still be built, so that readers see the notice (E10).
      report("K24", a.thing, "a claim has no source", a.status === "needs correction" ? "notice" : "stop");
    }
    const links = passages.flatMap((p) => [...p.matchAll(LINK)].map((m) => m[2]!));
    if (links.some((id) => !content.articles.some((o) => o.thing === id))) report("K25", a.thing, "link without an article");
    const counted: Notice = notice(content, a.thing, text);
    if ((["Verified", "Provisional", "Disputed"] as const).some((e) => counted[e] !== shown.filter((c) => c?.evidence === e).length)) {
      report("K26", a.thing, "the notice does not match the claims");
    }
    const saysDisputed = passages.flatMap(parseText).some((p) =>
      /disputad/i.test(p.text ?? "") && !("claim" in p && claims.find((c) => c.id === p.claim)?.evidence === "Disputed"));
    if (saysDisputed) report("K26", a.thing, "the text says disputed, but the claim is not");
    if (lastVersion(a).date > today) report("K22", a.thing, "version in the future");
  }
  for (const p of content.pictures) {
    const { evidenceFor, ...details } = p;
    if (Object.values(details).some((v) => !v.trim())) report("K27", p.id, "a detail is missing");
    if (p.label !== "photograph" && evidenceFor?.length) report("K27", p.id, "an illustration is used as evidence");
  }
  return reports;
}
