/** Shared model for every article. All content in this prototype is made up. */

export type Kind = "road" | "bridge" | "station" | "town" | "historical";

export interface Source {
  id: string;
  title: string;
  publisher: string;
  type: "official record" | "survey" | "news report" | "archive record";
  reference: string;
  published: string;
  accessed: string;
  licence: string;
  covers: string;
}

/** The evidence location belongs to the citation, because one source supports many claims. */
export interface Citation {
  sourceId: string;
  location: string;
}

/** A point on a road, in the order in which a driver meets it. */
export interface Stop {
  km: number;
  type: "start" | "exit" | "never opened" | "toll" | "service area" | "bridge" | "end";
  number?: string;
  joins: string[];
}

interface Neighbour {
  name: string;
  towards: string;
}

/** A train service, with the stations on either side. Null means that the service ends here. */
export interface Service {
  code: string;
  tone: "green" | "red";
  previous: Neighbour | null;
  next: Neighbour | null;
}

/** One row of a population table. */
export interface Census {
  year: number;
  residents: number;
}

interface ClaimBase {
  id: string;
  section: string;
  /** May hold [[article-id|words]] links and {value}, which stands for the value of the fact. */
  text: string;
  citations: Citation[];
  /** Also shows the claim in the key facts. The value is stored once, so both places always agree. */
  fact?: { label: string; value: string };
  /** The date shown on the timeline, such as "1936" or "1931 or 1934". */
  when?: string;
  stop?: Stop;
  service?: Service;
  census?: Census;
}

export interface StatedClaim extends ClaimBase {
  state: "stated";
}

/** The earlier wording is read from the previous version, so it is stored only once. */
export interface CorrectedClaim extends ClaimBase {
  state: "corrected";
  correctedIn: number;
}

export interface Position {
  text: string;
  citations: Citation[];
}

export interface DisputedClaim extends ClaimBase {
  state: "disputed";
  positions: Position[];
  unresolvedReason: string;
}

export type Claim = StatedClaim | CorrectedClaim | DisputedClaim;

interface RevisionDetails {
  number: number;
  date: string;
  author: string;
  reviewer: string;
  reason: string;
}

export interface Revision extends RevisionDetails {
  claims: Claim[];
}

/** Only the changes are stored. expandCollection rebuilds the full claims of each version. */
export interface StoredRevision extends RevisionDetails {
  changed: Claim[];
  removed?: string[];
}

export interface Alias {
  name: string;
  type: "official code" | "former name" | "local name";
}

/** A drawing illustrates an article. It is never evidence for a claim. */
export interface Picture {
  drawing: "road" | "bridge" | "station" | "town" | "ferry";
  description: string;
  caption: string;
  creator: string;
  licence: string;
}

/** A place on the drawn map. Positions are drawing units and not coordinates. */
export interface MapPlace {
  articleId?: string;
  name: string;
  mark: [number, number];
  label: [number, number];
  anchor: "start" | "end";
}

export interface DrawnMap {
  description: string;
  creator: string;
  licence: string;
  lines: { kind: "river" | "rail" | "road" | "ferry"; path: string; articleId?: string }[];
  places: MapPlace[];
}

interface ArticleDetails {
  id: string;
  entityId: string;
  kind: Kind;
  title: string;
  aliases: Alias[];
  editorialState: "published" | "needs correction" | "disputed";
  lastReviewed: string;
  picture: Picture;
  related: { articleId: string; relation: string }[];
}

export interface Article extends ArticleDetails {
  revisions: Revision[];
}

export interface Collection {
  sources: Source[];
  map: DrawnMap;
  articles: Article[];
}

export interface StoredCollection {
  sources: Source[];
  map: DrawnMap;
  articles: (ArticleDetails & { revisions: StoredRevision[] })[];
}

export function expandCollection({ sources, map, articles }: StoredCollection): Collection {
  return {
    sources,
    map,
    articles: articles.map((article) => {
      let claims: Claim[] = [];
      const revisions = article.revisions.map(({ changed, removed = [], ...details }) => {
        const updates = new Map(changed.map((claim) => [claim.id, claim]));
        const kept = claims.filter((claim) => !removed.includes(claim.id)).map((claim) => updates.get(claim.id) ?? claim);
        const known = new Set(claims.map((claim) => claim.id));
        claims = [...kept, ...changed.filter((claim) => !known.has(claim.id))];
        return { ...details, claims };
      });
      return { ...article, revisions };
    }),
  };
}

export const KIND_LABELS: Record<Kind, string> = {
  road: "Road",
  bridge: "Bridge",
  station: "Railway station",
  town: "Town",
  historical: "Historical subject",
};

export const STOP_LABELS: Record<Stop["type"], string> = {
  start: "Start",
  exit: "Exit",
  "never opened": "Never opened",
  toll: "Toll",
  "service area": "Services",
  bridge: "Bridge",
  end: "End",
};

export interface Section {
  id: string;
  title: string;
  layout: "lead" | "facts" | "text" | "stops" | "services" | "population" | "timeline";
}

const LEAD: Section = { id: "lead", title: "Introduction", layout: "lead" };
const FACTS: Section = { id: "facts", title: "Key facts", layout: "facts" };
const HISTORY: Section = { id: "history", title: "History", layout: "timeline" };
export const SHARED_SECTIONS: Section[] = [LEAD, FACTS, HISTORY];

/** Each kind adds its own sections to the shared ones. */
export const OWN_SECTIONS: Record<Kind, Section[]> = {
  road: [
    { id: "route", title: "Route", layout: "text" },
    { id: "exits", title: "Exits", layout: "stops" },
    { id: "restrictions", title: "Restrictions", layout: "text" },
  ],
  bridge: [{ id: "structure", title: "Structure", layout: "text" }],
  station: [
    { id: "services", title: "Trains", layout: "services" },
    { id: "platforms", title: "Platforms and access", layout: "text" },
    { id: "connections", title: "Connections", layout: "text" },
  ],
  town: [
    { id: "surroundings", title: "Surroundings", layout: "text" },
    { id: "population", title: "Population", layout: "population" },
    { id: "transport", title: "Getting there", layout: "text" },
    { id: "sights", title: "Sights", layout: "text" },
  ],
  historical: [
    { id: "operation", title: "How it worked", layout: "text" },
    { id: "remains", title: "What remains today", layout: "text" },
  ],
};

export const sectionsFor = (kind: Kind): Section[] => [LEAD, FACTS, ...OWN_SECTIONS[kind], HISTORY];

/** Sections shown below the introduction and the key facts. */
export const bodySections = (kind: Kind): Section[] => [...OWN_SECTIONS[kind], HISTORY];

const firstYear = (when = ""): number => Number(/\d{4}/.exec(when)?.[0] ?? 0);

/** Timeline entries follow their dates, and points on a road follow the distance. */
export function claimsIn(revision: Revision, section: Section): Claim[] {
  const claims = revision.claims.filter((claim) => claim.section === section.id);
  if (section.layout === "timeline") return claims.sort((a, b) => firstYear(a.when) - firstYear(b.when));
  if (section.layout === "population") return claims.sort((a, b) => a.census!.year - b.census!.year);
  if (section.layout === "stops") return claims.sort((a, b) => a.stop!.km - b.stop!.km);
  return claims;
}

export const factsOf = (revision: Revision): Claim[] => revision.claims.filter((claim) => claim.fact);

/** The value as it stands alone, outside a sentence. */
export const factValue = ({ fact }: Claim): string => (fact ? fact.value[0].toUpperCase() + fact.value.slice(1) : "");

export const currentRevision = (article: Article): Revision => article.revisions[article.revisions.length - 1];

export const codeOf = (article: Article): string | undefined =>
  article.aliases.find((alias) => alias.type === "official code")?.name;

export const formatNumber = (value: number): string => value.toLocaleString("en-GB");

const LINK = /\[\[([a-z0-9-]+)\|([^\]]+)\]\]/g;

export type TextPart = string | { articleId: string; words: string };

export function textParts(claim: Claim): TextPart[] {
  const value = claim.fact?.value ?? (claim.census ? formatNumber(claim.census.residents) : "");
  const text = claim.text.replaceAll("{value}", value);
  const parts: TextPart[] = [];
  let end = 0;
  for (const match of text.matchAll(LINK)) {
    if (match.index > end) parts.push(text.slice(end, match.index));
    parts.push({ articleId: match[1], words: match[2] });
    end = match.index + match[0].length;
  }
  if (end < text.length) parts.push(text.slice(end));
  return parts;
}

/** The whole claim as one sentence, for the history and for comparing versions. */
export function plainText(claim: Claim): string {
  const words = textParts(claim)
    .map((part) => (typeof part === "string" ? part : part.words))
    .join("");
  if (claim.section === FACTS.id) return `${claim.fact?.label}: ${words}`;
  if (claim.stop) {
    const { km, type, number, joins } = claim.stop;
    return `Km ${km.toFixed(1)}, ${STOP_LABELS[type].toLowerCase()}${number ? ` ${number}` : ""}: ${words}${joins.length > 0 ? `, joins ${joins.join(" and ")}` : ""}`;
  }
  if (claim.service) {
    const { code, previous, next } = claim.service;
    const before = previous ? `previous station ${previous.name}` : "trains start here";
    const after = next ? `next station ${next.name}` : "trains end here";
    return `${code} ${words}: ${before}, ${after}`;
  }
  if (claim.census) return `${claim.census.year}: ${words} residents`;
  return claim.when && !words.includes(claim.when) ? `${claim.when}: ${words}` : words;
}

export const citationsOf = (claim: Claim): Citation[] =>
  claim.state === "disputed"
    ? [...claim.citations, ...claim.positions.flatMap((position) => position.citations)]
    : claim.citations;

/** A disputed claim needs a source for every position. Any other claim needs at least one. */
export const lacksSource = (claim: Claim): boolean =>
  claim.state === "disputed"
    ? claim.positions.some((position) => position.citations.length === 0)
    : claim.citations.length === 0;

/** Source numbers follow the order in which the page first uses each source. */
export function sourceOrder(article: Article): string[] {
  const revision = currentRevision(article);
  const shown = [
    ...claimsIn(revision, LEAD),
    ...factsOf(revision),
    ...bodySections(article.kind).flatMap((section) => claimsIn(revision, section)),
  ];
  return [...new Set(shown.flatMap(citationsOf).map((citation) => citation.sourceId))];
}

/** The wording that a correction replaced. */
export function previousWording(article: Article, claim: CorrectedClaim): string | undefined {
  const earlier = article.revisions
    .find((revision) => revision.number === claim.correctedIn - 1)
    ?.claims.find((candidate) => candidate.id === claim.id);
  return earlier && plainText(earlier);
}
