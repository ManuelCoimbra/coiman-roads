// Search by name, old name, code, type and place. The rules M1 to M8 and the order of results are in
// docs/planning/27-14-search-brief.md. This file has no page code, so that it can be tested and measured.

/** One name or code: the text, and "c" for a code, "b" for an old name or "o" for another name. */
export type Label = [text: string, kind?: "c" | "b" | "o"];
/** One thing in the search file. Short keys keep the file small. */
export interface Entry {
  id: string;
  /** The first label is the name shown. */
  n: Label[];
  t: string;
  p?: string;
  /** The state in words, only when the thing is closed, removed or never opened. */
  s?: string;
  /** 1 when there is an article. */
  a?: 1;
}
export interface Hit { entry: Entry; matched?: string }
export type Answer =
  | { kind: "empty" | "unclear" | "long" }
  | { kind: "results"; hits: Hit[]; total: number }
  | { kind: "none"; suggestions: string[] };

export const MAX_LENGTH = 100;
export const MAX_RESULTS = 20;
const MAX_SUGGESTIONS = 3;
const SMALL = new Set(["de", "da", "do", "das", "dos", "e"]);
const EXPLAIN = { c: "Código", b: "Antes", o: "Outro nome" };

const fold = (text: string) => text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
const split = (text: string) => text.split(/[^\p{L}\p{M}\p{N}]+/u).filter(Boolean);
const plainWords = (text: string) => split(fold(text)).filter((w) => !SMALL.has(w));
/** "e" before a number is part of a code, so "E 80" is the one word "e80" (DEC-038, Q8). */
const wordsOf = (text: string) => plainWords(text.replace(/(?<![\p{L}\p{M}\p{N}])(e)[\s-]+(?=\d)/giu, "$1"));
const compact = (text: string) => split(fold(text)).join("");

interface Ready { label: Label; old: boolean; words: string[]; line: string; code?: string }
interface Item { entry: Entry; labels: Ready[]; about: string[] }
export interface Index { items: Item[]; /** Folded word to the word as it is written. */ words: Map<string, string> }

/** Prepares the search file once. Items are put in their final alphabetical order here. */
export function prepare(entries: Entry[]): Index {
  const order = new Intl.Collator("pt");
  const words = new Map<string, string>();
  const items = entries.map((entry): Item => {
    for (const text of [...entry.n.filter(([, kind]) => kind !== "c").map(([t]) => t), entry.t, entry.p ?? ""]) {
      for (const w of split(text)) if (!SMALL.has(fold(w)) && !words.has(fold(w))) words.set(fold(w), w);
    }
    return {
      entry,
      about: wordsOf(`${entry.t} ${entry.p ?? ""}`),
      labels: entry.n.map((label) => {
        const own = wordsOf(label[0]);
        const code = label[1] === "c" ? compact(label[0]) : undefined;
        return { label, old: label[1] === "b", words: [...new Set([...own, ...plainWords(label[0]), ...(code ? [code] : [])])], line: own.join(" "), code };
      }),
    };
  });
  items.sort((a, b) =>
    (b.entry.a ?? 0) - (a.entry.a ?? 0) || order.compare(a.entry.n[0]![0], b.entry.n[0]![0]) || order.compare(a.entry.p ?? "", b.entry.p ?? ""));
  return { items, words };
}

const allIn = (search: string[], words: string[]) => search.every((s) => words.some((w) => w.startsWith(s)));

/** Lower is better: two places for each step, the first for a current name and the second for an old one. */
function rank(item: Item, search: string[], line: string, code: string): { rank: number; label?: Ready } | undefined {
  let best: { rank: number; label?: Ready } | undefined;
  const offer = (step: number, old: boolean, label?: Ready) => {
    const value = step * 2 + (old ? 1 : 0);
    if (!best || value < best.rank) best = { rank: value, label };
  };
  for (const l of item.labels) {
    if (l.line === line || l.code === code) offer(0, l.old, l);
    else if (l.line.startsWith(line) || l.code?.startsWith(code)) offer(1, l.old, l);
    else if (allIn(search, l.words)) offer(2, l.old, l);
  }
  if (best) return best;
  const current = item.labels.filter((l) => !l.old).flatMap((l) => l.words).concat(item.about);
  if (allIn(search, current)) offer(3, false, item.labels.find((l) => l.label[1] && !l.old && search.some((s) => !allIn([s], [...item.labels[0]!.words, ...item.about]) && allIn([s], l.words))));
  else {
    const old = item.labels.find((l) => l.old && allIn(search, [...current, ...l.words]));
    if (old) offer(3, true, old);
  }
  return best;
}

function find(index: Index, search: string[], text: string): { hits: Hit[]; total: number } {
  const found: { item: Item; rank: number; label?: Ready }[] = [];
  const [line, code] = [search.join(" "), compact(text)];
  for (const item of index.items) {
    const r = rank(item, search, line, code);
    if (r) found.push({ item, ...r });
  }
  // The sort keeps the order of equal items, which is: with an article first, then alphabetical.
  found.sort((a, b) => a.rank - b.rank);
  return {
    total: found.length,
    hits: found.slice(0, MAX_RESULTS).map(({ item, label }) => {
      const kind = label?.label[1];
      return { entry: item.entry, ...(kind ? { matched: `${EXPLAIN[kind]}: ${label!.label[0]}` } : {}) };
    }),
  };
}

/** One letter is wrong, missing or extra, or two neighbours have changed places. */
export function oneMistake(a: string, b: string): boolean {
  if (a === b || Math.abs(a.length - b.length) > 1) return false;
  let i = 0;
  while (i < a.length && a[i] === b[i]) i++;
  const [x, y] = [a.slice(i), b.slice(i)];
  return x.slice(1) === y.slice(1) || x.slice(1) === y || x === y.slice(1)
    || (x.length > 1 && x[0] === y[1] && x[1] === y[0] && x.slice(2) === y.slice(2));
}

/** Other searches with one typing mistake repaired (M8). Each one has at least one result. */
function suggest(index: Index, text: string): string[] {
  const typed = split(text);
  const options: { text: string; total: number }[] = [];
  typed.forEach((word, i) => {
    const w = fold(word);
    if (w.length < 5 || /\d/.test(w)) return;
    for (const [folded, written] of index.words) {
      if (!oneMistake(w, folded)) continue;
      const line = typed.map((t, j) => (j === i ? written.toLocaleLowerCase("pt") : t.toLocaleLowerCase("pt"))).join(" ");
      const { total } = find(index, wordsOf(line), line);
      if (total) options.push({ text: line[0]!.toLocaleUpperCase("pt") + line.slice(1), total });
    }
  });
  options.sort((a, b) => b.total - a.total || a.text.localeCompare(b.text, "pt"));
  return [...new Set(options.map((o) => o.text))].slice(0, MAX_SUGGESTIONS);
}

export function search(index: Index, text: string): Answer {
  const typed = text.trim();
  if (!typed) return { kind: "empty" };
  if (typed.length > MAX_LENGTH) return { kind: "long" };
  const words = wordsOf(typed);
  if (!words.length || compact(typed).length < 2) return { kind: "unclear" };
  const { hits, total } = find(index, words, typed);
  return total ? { kind: "results", hits, total } : { kind: "none", suggestions: suggest(index, typed) };
}
