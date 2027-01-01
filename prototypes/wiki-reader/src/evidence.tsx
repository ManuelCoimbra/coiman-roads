import { createContext, type KeyboardEvent, type ReactNode, useContext, useId, useRef, useState } from "react";
import { formatDate } from "./format";
import { type Article, type Citation, type Claim, lacksSource, type Source, textParts } from "./model";
import { articleLink } from "./router";

interface Evidence {
  articles: Article[];
  sources: Source[];
  /** Source identifiers in the order in which the article numbers them. */
  order: string[];
}

export const EvidenceContext = createContext<Evidence>({ articles: [], sources: [], order: [] });

/** Source numbers and one open source. The source opens beside its claim, so the reader keeps the context. */
export function useSources(): { cite: (key: string, citations: Citation[]) => ReactNode; panel: ReactNode } {
  const { sources, order } = useContext(EvidenceContext);
  const [open, setOpen] = useState<{ key: string; citation: Citation } | null>(null);
  const trigger = useRef<HTMLButtonElement>(null);
  const panelId = useId();
  const source = open && sources.find((candidate) => candidate.id === open.citation.sourceId);

  const close = () => {
    setOpen(null);
    trigger.current?.focus();
  };
  const onKeyDown = (event: KeyboardEvent) => {
    if (event.key === "Escape" && open) close();
  };

  const cite = (claimId: string, citations: Citation[]) =>
    citations.map((citation, index) => {
      const key = `${claimId}-${index}`;
      const number = order.indexOf(citation.sourceId) + 1;
      const isOpen = open?.key === key;
      return (
        <span key={key}>
          {"\u00a0"}
          <button
            type="button"
            className="citation"
            aria-label={`Source ${number}: ${sources.find((candidate) => candidate.id === citation.sourceId)?.title}`}
            aria-expanded={isOpen}
            aria-controls={isOpen ? panelId : undefined}
            onKeyDown={onKeyDown}
            onClick={(event) => {
              trigger.current = event.currentTarget;
              setOpen(isOpen ? null : { key, citation });
            }}
          >
            {number}
          </button>
        </span>
      );
    });

  const panel = open && source && (
    <div id={panelId} className="source" role="group" aria-label={`Source ${order.indexOf(source.id) + 1}`} onKeyDown={onKeyDown}>
      <p>
        <strong>{source.title}</strong>
        <br />
        {open.citation.location}
      </p>
      <p className="quiet">
        {source.publisher}, {source.type}. Published {formatDate(source.published)}, checked {formatDate(source.accessed)}.
      </p>
      <p className="quiet">
        Covers: {source.covers}. Licence: {source.licence}. Reference: {source.reference}
      </p>
      <button type="button" onClick={close}>
        Close source
      </button>
    </div>
  );

  return { cite, panel };
}

/** Keeps the source numbers on the same line as the last word. */
export function WithSources({ text, children }: { text: string; children: ReactNode }) {
  const lastWord = text.lastIndexOf(" ") + 1;
  return (
    <>
      {text.slice(0, lastWord)}
      <span className="together">
        {text.slice(lastWord)}
        {children}
      </span>
    </>
  );
}

export function ClaimText({ claim, children }: { claim: Claim; children?: ReactNode }) {
  const { articles } = useContext(EvidenceContext);
  const parts = textParts(claim);
  const ending = typeof parts.at(-1) === "string" ? (parts.pop() as string) : "";
  return (
    <>
      {parts.map((part, index) =>
        typeof part === "string" ? (
          part
        ) : (
          <a
            key={index}
            href={articleLink(part.articleId)}
            lang={articles.some((article) => article.title === part.words) ? "pt-PT" : undefined}
          >
            {part.words}
          </a>
        ),
      )}
      <WithSources text={ending}>{children}</WithSources>
    </>
  );
}

export const NoSource = ({ claim }: { claim: Claim }) =>
  lacksSource(claim) && (
    <>
      {" "}
      <span className="label warning">No source</span>
    </>
  );
