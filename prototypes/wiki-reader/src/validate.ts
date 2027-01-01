import {
  type Article,
  type Claim,
  citationsOf,
  type Collection,
  currentRevision,
  formatNumber,
  OWN_SECTIONS,
  plainText,
  previousWording,
  type Section,
  sectionsFor,
  textParts,
} from "./model";

const isDate = (value: string): boolean => {
  const parsed = new Date(`${value}T00:00:00Z`);
  return /^\d{4}-\d{2}-\d{2}$/.test(value) && !Number.isNaN(parsed.getTime()) && parsed.toISOString().startsWith(value);
};

const repeated = (values: string[]): string[] => [
  ...new Set(values.filter((value, index) => values.indexOf(value) !== index)),
];

function claimProblems(claim: Claim, article: Article, section: Section | undefined, sourceIds: Set<string>, articleIds: Set<string>): string[] {
  const problems: string[] = [];
  if (!section) return [`uses unknown section ${claim.section}`];
  for (const { sourceId, location } of citationsOf(claim)) {
    if (!sourceIds.has(sourceId)) problems.push(`cites missing source ${sourceId}`);
    if (!location) problems.push(`gives no location in ${sourceId}`);
  }
  for (const part of textParts(claim)) {
    if (typeof part !== "string" && !articleIds.has(part.articleId)) problems.push(`links to missing article ${part.articleId}`);
  }
  if (section.layout === "facts" && !claim.fact) problems.push("is a key fact without a label and a value");
  if (claim.text.includes("{value}") && !claim.fact && !claim.census) problems.push("uses a value that it does not have");
  // A dispute has no single value, so its text describes the disagreement instead.
  if (claim.fact && claim.state !== "disputed" && !claim.text.includes("{value}")) {
    problems.push("repeats its value in the text instead of using it");
  }
  if (section.layout === "timeline" && !/\d{4}/.test(claim.when ?? "")) problems.push("has no year for the timeline");
  if ((section.layout === "stops") !== (claim.stop !== undefined)) problems.push("does not match a list of exits");
  if ((section.layout === "services") !== (claim.service !== undefined)) problems.push("does not match a list of trains");
  if ((section.layout === "population") !== (claim.census !== undefined)) problems.push("does not match a population table");
  if (claim.census && claim.fact && claim.fact.value !== formatNumber(claim.census.residents)) {
    problems.push("gives two different numbers of residents");
  }
  if (claim.state === "disputed" && (claim.positions.length < 2 || !claim.unresolvedReason)) {
    problems.push("is disputed without two positions and a reason");
  }
  if (claim.state === "corrected") {
    const earlier = previousWording(article, claim);
    if (earlier === undefined || earlier === plainText(claim)) problems.push("is corrected but has no different earlier wording");
  }
  return problems;
}

/** Returns every problem found, so that broken content is reported and never shown as valid. */
export function validateCollection({ sources, map, articles }: Collection): string[] {
  const problems: string[] = [];
  const sourceIds = new Set(sources.map((source) => source.id));
  const articleIds = new Set(articles.map((article) => article.id));
  for (const [label, values] of [
    ["Source", sources.map((source) => source.id)],
    ["Article", articles.map((article) => article.id)],
    ["Entity", articles.map((article) => article.entityId)],
  ] as const) {
    for (const value of repeated(values)) problems.push(`${label} ${value} is used more than once`);
  }

  for (const source of sources) {
    for (const [field, value] of Object.entries(source)) {
      if (!value) problems.push(`Source ${source.id} has no ${field}`);
    }
    for (const field of ["published", "accessed"] as const) {
      if (!isDate(source[field])) problems.push(`Source ${source.id} has an invalid ${field} date`);
    }
  }

  for (const { articleId } of [...map.places, ...map.lines]) {
    if (articleId && !articleIds.has(articleId)) problems.push(`Map links to missing article ${articleId}`);
  }
  const drawings = [{ name: "Map", item: map }, ...articles.map(({ id, picture }) => ({ name: `Picture of ${id}`, item: picture }))];
  for (const { name, item } of drawings) {
    for (const field of ["description", "creator", "licence"] as const) {
      if (!item[field]) problems.push(`${name} has no ${field}`);
    }
  }

  for (const article of articles) {
    const name = `Article ${article.id}`;
    if (!Object.hasOwn(OWN_SECTIONS, article.kind)) {
      problems.push(`${name} has unknown kind ${article.kind}`);
      continue;
    }
    if (!isDate(article.lastReviewed)) problems.push(`${name} has an invalid review date`);
    for (const { articleId } of article.related) {
      if (!articleIds.has(articleId)) problems.push(`${name} links to missing article ${articleId}`);
    }
    if (article.revisions.length === 0) {
      problems.push(`${name} has no version`);
      continue;
    }
    const current = currentRevision(article).claims;
    if (!current.some((claim) => claim.section === "lead")) problems.push(`${name} has no introduction`);
    if (current.some((claim) => claim.state === "disputed") !== (article.editorialState === "disputed")) {
      problems.push(`${name} and its claims disagree about being disputed`);
    }
    const sections = new Map(sectionsFor(article.kind).map((section) => [section.id, section]));
    article.revisions.forEach((revision, index) => {
      const where = `${name}, version ${revision.number}`;
      if (revision.number !== index + 1) problems.push(`${where} is out of order`);
      if (!isDate(revision.date)) problems.push(`${where} has an invalid date`);
      if (!revision.reason) problems.push(`${where} has no reason`);
      for (const id of repeated(revision.claims.map((claim) => claim.id))) problems.push(`${where}, claim ${id} is used more than once`);
      for (const claim of revision.claims) {
        for (const problem of claimProblems(claim, article, sections.get(claim.section), sourceIds, articleIds)) {
          problems.push(`${where}, claim ${claim.id} ${problem}`);
        }
      }
    });
  }
  return problems;
}
