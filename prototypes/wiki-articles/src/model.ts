// Dates are text: "1952-05-04", "1952-11", "1936", "~1870" (about), "1948/1950" (between),
// "?" (unknown) and ".." (still true).
export type DateText = string;

export const THING_TYPES = [
  "road", "bridge", "tunnel", "railway-line", "station", "settlement", "administrative-area",
] as const;
export type ThingType = (typeof THING_TYPES)[number];

export const EVIDENCE = ["Verified", "Provisional", "Unverified", "Disputed", "Unknown"] as const;
export type Evidence = (typeof EVIDENCE)[number];

export const STATES = [
  "Operational", "Temporarily closed", "Closed", "Removed", "Not opened", "Unknown",
] as const;

export type Relation = "is in" | "is part of" | "carries" | "serves" | "replaces";
export type Field =
  | "state" | "length" | "area" | "population" | "populationChange" | "platforms"
  | "history" | "crosses" | "level" | "manager";

export interface Thing { id: string; type: ThingType }

export interface Source {
  id: string;
  title: string;
  kind: string;
  publisher: string;
  published: DateText;
  read: DateText;
  rights?: "Confirmed" | "Cite only";
}

export interface Ref { source: string; place: string }

interface ClaimBase {
  id: string;
  thing: string;
  from: DateText;
  to: DateText;
  evidence: Evidence;
  refs: Ref[];
  checked?: { by: string; on: DateText };
  positions?: { value: string; refs: Ref[] }[];
  reason?: string;
  /** The day when this wording was first used, if it was not in the first version. */
  since?: DateText;
}
export type Claim = ClaimBase & (
  | { kind: "name"; value: string; language: string; nameKind: "official" | "informal" | "exonym" | "historical form" }
  | { kind: "code"; value: string; issuer: string }
  | { kind: "relation"; relation: Relation; target: string }
  | {
      kind: "row"; list: "points" | "stations"; position: number; what: string;
      target?: string; words?: string; distance: number | "?"; unit: string; state?: string;
    }
  | { kind: "fact"; field: Field; value: string | number; unit?: string; area?: string; edition?: string }
);

/** An earlier copy of a claim. It was replaced on the day "until". */
export type EarlierClaim = Claim & { until: DateText };

/**
 * Text uses two marks. {A14} shows the value of claim A14, and {A14|words} shows the words
 * that the claim supports. [label](identifier) is a link to another article.
 */
export interface Section {
  id: string;
  title: string;
  paragraphs?: string[];
  list?: "points" | "stations";
  population?: true;
  inside?: true;
}
export interface ArticleText { intro: string; sections: Section[] }

export interface Version {
  number: number;
  date: DateText;
  kind: "first" | "correction" | "update";
  reason: string;
  author: string;
  reviewer: string;
  changed: string[];
  /** The full text, when this version changed it. */
  text?: ArticleText;
}
export interface Article {
  thing: string;
  title: string;
  status: "published" | "needs correction";
  correctionReason?: string;
  versions: Version[];
}

export interface Picture {
  id: string; creator: string; rightsHolder: string; licence: string; source: string;
  permittedUses: string; caption: string; description: string;
  label: "photograph" | "illustration" | "reconstruction";
  evidenceFor?: string[];
}

export interface Content {
  things: Thing[];
  /** Identifiers that are not used again, and the thing that each one points to. */
  retired: Record<string, string>;
  sources: Source[];
  claims: Claim[];
  earlier: EarlierClaim[];
  articles: Article[];
  pictures: Picture[];
}

export const thingOf = (c: Content, id: string) => c.things.find((t) => t.id === id);
export const articleOf = (c: Content, thing: string) => c.articles.find((a) => a.thing === thing);
export const claimOf = (c: Content, id: string) => c.claims.find((k) => k.id === id);
export const lastVersion = (a: Article) => a.versions[a.versions.length - 1]!;

export function textAt(article: Article, number = lastVersion(article).number): ArticleText {
  const texts = article.versions.filter((v) => v.number <= number && v.text);
  return texts[texts.length - 1]?.text ?? { intro: "", sections: [] };
}

/** The content as it was at the end of one day. */
export function contentAt(content: Content, day: DateText): Content {
  const claims = content.claims.flatMap((current): Claim[] => {
    const old = content.earlier
      .filter((e) => e.id === current.id && e.until > day)
      .sort((a, b) => a.until.localeCompare(b.until))[0];
    if (old) return [old];
    return current.since && current.since > day ? [] : [current];
  });
  return { ...content, claims, earlier: content.earlier.filter((e) => e.until <= day) };
}

/** The name shown: the official name in use, or else the last name known. */
export function nameOf(content: Content, thing: string): string {
  const names = content.claims.filter((c) => c.kind === "name" && c.thing === thing && c.language === "pt");
  const best = names.find((n) => n.kind === "name" && n.nameKind === "official" && n.to === "..") ?? names[names.length - 1];
  return best?.kind === "name" ? best.value : thing;
}

export type Part = { text: string } | { claim: string; text?: string };
/** Splits text into plain parts and parts that a claim supports. */
export function parseText(text: string): Part[] {
  return text.split(/(\{[^}]*\})/).filter(Boolean).map((part) => {
    const match = /^\{([^|}]+)(?:\|([^}]*))?\}$/.exec(part);
    return match ? { claim: match[1]!, text: match[2] } : { text: part };
  });
}
export const LINK = /\[([^\]]+)\]\(([^)]+)\)/g;

export const stateClaim = (c: Content, thing: string) => {
  const states = c.claims.filter((k) => k.kind === "fact" && k.field === "state" && k.thing === thing);
  return states.find((k) => k.to === "..") ?? states[states.length - 1];
};
export const rowsOf = (c: Content, thing: string, list: "points" | "stations") =>
  c.claims.filter((k) => k.kind === "row").filter((k) => k.thing === thing && k.list === list)
    .sort((a, b) => a.position - b.position);

/** A claim that never had a source is not published. One that lost its source stays visible (E10). */
const isPublished = (c: Content, k: Claim) => k.evidence !== "Unverified" || c.earlier.some((e) => e.id === k.id && e.refs.length > 0);

export interface KeyFact { label: string; claims: Claim[] }

/** Key facts of each template. "Unknown" is shown when a fact marked as required has no claim. */
export function keyFacts(c: Content, thing: string): KeyFact[] {
  const type = thingOf(c, thing)?.type;
  const own = c.claims.filter((k) => k.thing === thing && (k.to === ".." || k.kind === "relation") && isPublished(c, k));
  const fact = (field: Field) => own.filter((k) => k.kind === "fact" && k.field === field);
  const relation = (r: Relation) => own.filter((k) => k.kind === "relation" && k.relation === r);
  const state = stateClaim(c, thing);
  const facts: (KeyFact & { required?: boolean })[] = [];
  const add = (label: string, claims: Claim[], required = false) => facts.push({ label, claims, required });
  if (type === "administrative-area") {
    add("Nível", fact("level"), true);
    if (!fact("level").some((k) => k.kind === "fact" && k.value === "District")) add("Faz parte de", relation("is part of"), true);
  } else {
    if (type !== "settlement") add("Estado", state ? [state] : [], true);
    add("Município", relation("is in"), true);
  }
  if (type === "bridge" || type === "tunnel") add("Suporta", relation("carries"), true);
  if (type === "station") add("Linha", c.claims.filter((k) => k.kind === "row" && k.list === "stations" && k.target === thing), true);
  add("Código", own.filter((k) => k.kind === "code"));
  add("Extensão", fact("length"));
  add("Atravessa", fact("crosses"));
  add("Plataformas", fact("platforms"));
  add("Gestão", fact("manager"));
  add("Área", fact("area"));
  if (type === "administrative-area") {
    add("População", c.claims.filter((k) => k.kind === "fact" && k.field === "population" && k.thing === thing), true);
  }
  return facts.filter((f) => f.required || f.claims.length).map(({ label, claims }) => ({ label, claims }));
}

/** Every claim that a page shows, in reading order and once each. */
export function shownClaims(c: Content, thing: string, text: ArticleText): string[] {
  const ids: string[] = [];
  const fromText = (t: string) => parseText(t).forEach((p) => "claim" in p && ids.push(p.claim));
  fromText(text.intro);
  keyFacts(c, thing).forEach((f) => f.claims.forEach((k) => ids.push(k.id)));
  for (const s of text.sections) {
    s.paragraphs?.forEach(fromText);
    if (s.list) {
      for (const row of rowsOf(c, thing, s.list)) {
        ids.push(row.id);
        const state = row.target && s.list === "stations" ? stateClaim(c, row.target) : undefined;
        if (state?.kind === "fact" && state.value !== "Operational") ids.push(state.id);
      }
    }
    if (s.population) c.claims.filter((k) => k.kind === "fact" && k.field === "population" && k.thing === thing).forEach((k) => ids.push(k.id));
    if (s.inside) c.claims.filter((k) => k.kind === "relation" && k.relation === "is part of" && k.target === thing).forEach((k) => ids.push(k.id));
  }
  return [...new Set(ids)];
}

export type Notice = Record<"Verified" | "Provisional" | "Disputed" | "noSource" | "unknown", number>;
export function countNotice(c: Content, thing: string, text: ArticleText): Notice {
  const notice: Notice = { Verified: 0, Provisional: 0, Disputed: 0, noSource: 0, unknown: 0 };
  for (const id of shownClaims(c, thing, text)) {
    const k = claimOf(c, id);
    const e = k?.evidence;
    if (k?.kind === "row" && k.distance === "?") notice.unknown++;
    if (e === "Verified" || e === "Provisional" || e === "Disputed") notice[e]++;
    else if (e === "Unknown") notice.unknown++;
    else if (e) notice.noSource++;
  }
  notice.unknown += keyFacts(c, thing).filter((f) => f.claims.length === 0).length;
  return notice;
}

/** Things joined to this one by a relationship or a list, in both directions. */
export function relatedThings(c: Content, thing: string): string[] {
  const ids = c.claims.flatMap((k) => {
    const target = k.kind === "relation" || k.kind === "row" ? k.target : undefined;
    if (!target || (k.evidence === "Unverified")) return [];
    return k.thing === thing ? [target] : target === thing && !(k.kind === "relation" && k.relation === "is in") ? [k.thing] : [];
  });
  return [...new Set(ids)].filter((id) => id !== thing);
}
