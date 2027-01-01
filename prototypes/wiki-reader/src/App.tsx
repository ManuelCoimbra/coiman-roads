import { type FormEvent, useEffect, useMemo, useRef } from "react";
import { ArticlePage } from "./ArticlePage";
import { focusHeading } from "./focus";
import { HistoryPage } from "./HistoryPage";
import type { Collection } from "./model";
import { searchLink, useRoute } from "./router";
import { SearchPage } from "./SearchPage";
import { TitleBlock } from "./TitleBlock";
import { validateCollection } from "./validate";

export function App({ collection }: { collection: Collection }) {
  const route = useRoute();
  const problems = useMemo(() => validateCollection(collection), [collection]);
  const main = useRef<HTMLElement>(null);
  const lastQuery = useRef("");
  if (route.page === "search") lastQuery.current = route.query;

  const article =
    route.page === "article" || route.page === "history"
      ? collection.articles.find((candidate) => candidate.id === route.id)
      : undefined;

  const title =
    problems.length > 0
      ? "Content problems"
      : route.page === "search"
        ? "Search"
        : !article
          ? "Page not found"
          : route.page === "history"
            ? `History of ${article.title}`
            : article.title;

  useEffect(() => {
    document.title = `${title} | CMR prototype, made-up content`;
  }, [title]);

  // After a page change, keyboard and screen-reader users continue from the new heading.
  const section = route.page === "article" ? route.section : undefined;
  const place = [route.page, "id" in route && route.id, section].filter(Boolean).join("/");
  const shownPlace = useRef(section ? "" : place);
  useEffect(() => {
    if (shownPlace.current === place) return;
    shownPlace.current = place;
    focusHeading(section);
  }, [place, section]);

  const submit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    window.location.hash = searchLink(String(new FormData(event.currentTarget).get("q")));
  };

  return (
    <>
      <a
        className="skip"
        href="#main"
        onClick={(event) => {
          event.preventDefault();
          main.current?.focus();
        }}
      >
        Skip to content
      </a>
      <header>
        <p className="notice">
          <strong>Experimental prototype.</strong> All content is made up. No place, source or person here is real.
        </p>
        <div className="bar">
          <nav aria-label="Main">
            <a className="home" href={searchLink()}>
              CMR Wiki
            </a>
            {route.page !== "search" && <a href={searchLink(lastQuery.current)}>Back to search</a>}
          </nav>
          {route.page !== "search" && problems.length === 0 && (
            <form role="search" onSubmit={submit}>
              <input name="q" type="search" aria-label="Search the Wiki" autoComplete="off" />
              <button type="submit">Search</button>
            </form>
          )}
        </div>
      </header>
      <main id="main" ref={main} tabIndex={-1}>
        {problems.length > 0 ? (
          <>
            <h1 tabIndex={-1}>Content problems</h1>
            <p>The articles are not shown, because their content has these problems:</p>
            <ul>
              {problems.map((problem) => (
                <li key={problem}>{problem}</li>
              ))}
            </ul>
          </>
        ) : route.page === "search" ? (
          <SearchPage articles={collection.articles} query={route.query} />
        ) : !article ? (
          <>
            <h1 tabIndex={-1}>Page not found</h1>
            <p>
              This address does not match an article. <a href={searchLink()}>See all articles</a>
            </p>
          </>
        ) : (
          <div className={`kind-${article.kind}`} key={article.id}>
            <TitleBlock article={article} view={route.page === "history" ? "history" : "article"} />
            {route.page === "history" ? (
              <HistoryPage article={article} collection={collection} />
            ) : (
              <ArticlePage article={article} collection={collection} />
            )}
          </div>
        )}
      </main>
    </>
  );
}
