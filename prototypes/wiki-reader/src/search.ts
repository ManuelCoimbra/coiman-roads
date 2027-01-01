import type { Alias, Article } from "./model";

/** Ignores case, accents and punctuation, so "estacao" finds "Estação". */
export const normalise = (text: string): string =>
  text
    .normalize("NFD")
    .replace(/\p{Diacritic}/gu, "")
    .toLowerCase()
    .replace(/[^\p{Letter}\p{Number}]+/gu, " ")
    .trim();

export interface SearchResult {
  article: Article;
  /** Set when only an alias matched, so the reader can see why the article was found. */
  matchedAlias?: Alias;
}

function score(name: string, query: string): number {
  const text = normalise(name);
  if (text === query) return 3;
  if (text.startsWith(query)) return 2;
  // Road and station codes are often typed without the space, such as "EX101" for "EX 101".
  if (text.replaceAll(" ", "").startsWith(query.replaceAll(" ", ""))) return 2;
  const words = text.split(" ");
  return query.split(" ").every((part) => words.some((word) => word.startsWith(part))) ? 1 : 0;
}

export function search(articles: Article[], input: string): SearchResult[] {
  const query = normalise(input);
  if (!query) return input.trim() ? [] : articles.map((article) => ({ article }));
  return articles
    .map((article) => {
      const title = score(article.title, query);
      const alias = article.aliases
        .map((item) => ({ item, value: score(item.name, query) }))
        .sort((a, b) => b.value - a.value)[0];
      const useAlias = alias !== undefined && alias.value > title;
      return { article, matchedAlias: useAlias ? alias.item : undefined, value: useAlias ? alias.value : title };
    })
    .filter((result) => result.value > 0)
    .sort((a, b) => b.value - a.value || a.article.title.localeCompare(b.article.title, "pt-PT"))
    .map(({ article, matchedAlias }) => ({ article, matchedAlias }));
}
