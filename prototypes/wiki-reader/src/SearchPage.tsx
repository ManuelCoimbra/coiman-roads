import { useRef } from "react";
import { Drawing } from "./Drawing";
import { type Article, claimsIn, codeOf, currentRevision, factsOf, factValue, KIND_LABELS, lacksSource, plainText, sectionsFor } from "./model";
import { articleLink, replaceQuery } from "./router";
import { search } from "./search";
import { Code } from "./TitleBlock";

function Result({ article, matched }: { article: Article; matched?: string }) {
  const revision = currentRevision(article);
  const code = codeOf(article);
  const [lead] = sectionsFor(article.kind);
  const unsourced = revision.claims.filter(lacksSource).length;
  return (
    <li className={`kind-${article.kind}`}>
      <Drawing name={article.picture.drawing} description="" />
      <div>
        <h2>
          <a href={articleLink(article.id)} lang="pt-PT">
            {article.title}
          </a>{" "}
          {code && <Code>{code}</Code>}
        </h2>
        <p className="quiet">
          {KIND_LABELS[article.kind]}
          {matched && (
            <>
              . Found as <span lang="pt-PT">{matched}</span>
            </>
          )}
        </p>
        <p>{plainText(claimsIn(revision, lead)[0])}</p>
        {(article.editorialState === "disputed" || unsourced > 0) && (
          <p className="marks">
            {article.editorialState === "disputed" && <span className="label warning">Has a disputed claim</span>}
            {unsourced > 0 && (
              <span className="label warning">
                {unsourced} {unsourced === 1 ? "statement" : "statements"} without a source
              </span>
            )}
          </p>
        )}
      </div>
      <dl>
        {factsOf(revision)
          .slice(0, 3)
          .map((claim) => (
            <div key={claim.id}>
              <dt>{claim.fact!.label}</dt>
              <dd>{factValue(claim)}</dd>
            </div>
          ))}
      </dl>
    </li>
  );
}

export function SearchPage({ articles, query }: { articles: Article[]; query: string }) {
  const input = useRef<HTMLInputElement>(null);
  const results = search(articles, query);
  const searching = query.trim() !== "";
  const count = `${results.length} ${results.length === 1 ? "article" : "articles"}`;

  return (
    <div className="search">
      <h1 tabIndex={-1}>Find a town, road or station</h1>
      <form role="search" onSubmit={(event) => event.preventDefault()}>
        <label htmlFor="query">Name, former name or code</label>
        <input
          id="query"
          ref={input}
          type="search"
          autoComplete="off"
          spellCheck={false}
          value={query}
          onChange={(event) => replaceQuery(event.target.value)}
        />
      </form>
      <p role="status">
        {!searching
          ? `Showing all ${count}.`
          : results.length > 0
            ? `${count} found.`
            : `Nothing found for “${query.trim()}”.`}
      </p>
      {results.length > 0 ? (
        <ul className="results">
          {results.map(({ article, matchedAlias }) => (
            <Result key={article.id} article={article} matched={matchedAlias?.name} />
          ))}
        </ul>
      ) : (
        <>
          <p>
            Search looks at article names, other names and codes, not at article text. Check the spelling or try a
            shorter name.
          </p>
          <button
            type="button"
            onClick={() => {
              replaceQuery("");
              input.current?.focus();
            }}
          >
            Show all articles
          </button>
        </>
      )}
    </div>
  );
}
