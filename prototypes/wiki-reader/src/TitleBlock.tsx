import { type Article, codeOf, KIND_LABELS } from "./model";
import { articleLink, historyLink } from "./router";

/** A plain label for a road or station code. It is not a drawing of an official sign. */
export const Code = ({ children }: { children: string }) => <span className="code">{children}</span>;

export function TitleBlock({ article, view }: { article: Article; view: "article" | "history" }) {
  const code = codeOf(article);
  const versions = article.revisions.length;
  const names = article.aliases.filter((alias) => alias.type !== "official code");
  return (
    <div className="title">
      <div className="name">
        {code && <Code>{code}</Code>}
        <h1 tabIndex={-1}>
          {view === "history" && "History of "}
          <span lang="pt-PT">{article.title}</span>
        </h1>
      </div>
      <p className="quiet">
        {KIND_LABELS[article.kind]}
        {names.map((alias) => (
          <span key={alias.name}>
            , {alias.type === "former name" ? "formerly" : "locally"} <span lang="pt-PT">{alias.name}</span>
          </span>
        ))}
      </p>
      <nav className="tabs" aria-label="Views of this article">
        <a href={articleLink(article.id)} aria-current={view === "article" ? "page" : undefined}>
          Article
        </a>
        <a href={historyLink(article.id)} aria-current={view === "history" ? "page" : undefined}>
          History ({versions} {versions === 1 ? "version" : "versions"})
        </a>
      </nav>
    </div>
  );
}
