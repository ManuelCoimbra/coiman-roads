import { createContext, Fragment, useContext, type ReactNode } from "react";
import { checkAgainAfter } from "./checks";
import { showDate } from "./dates";
import {
  claimOf, LINK, parseText, thingOf,
  type Claim, type Content, type Ref, type Version,
} from "./model";
import { EVIDENCE, labelOf, RIGHTS, STATE, TYPE, valueOf } from "./words";

export const articlePath = (thing: string) => `/artigo/${thing}/`;

/** What the parts of one page share. Source numbers follow the order on the page. */
export interface PageData { content: Content; today: string; claims: string[]; sources: string[] }
export const PageContext = createContext<PageData | null>(null);
export const usePage = () => useContext(PageContext)!;

export const refsOf = (k: Claim): Ref[] => [...k.refs, ...(k.positions ?? []).flatMap((p) => p.refs)];

/** The correction that last changed the meaning of a claim, with the wording before it (E12). */
export function correctionOf(c: Content, k: Claim): { before: Claim; version: Version } | undefined {
  const before = c.earlier.filter((e) => e.id === k.id).sort((a, b) => b.until.localeCompare(a.until))[0];
  if (!before || valueOf(c, before) === valueOf(c, k)) return undefined;
  const version = c.articles.flatMap((a) => a.versions)
    .find((v) => v.kind === "correction" && v.date === before.until && v.changed.includes(k.id));
  return version && { before, version };
}
const isOverdue = (k: Claim, today: string) => (checkAgainAfter(k) ?? today) < today;

/** Only the search page has a script. It may read files of this site and nothing else. */
export function Page({ title, current, script, children }: { title: string; current?: string; script?: string; children: ReactNode }) {
  const menu = [["/", "Todas as coisas"], ["/nomes/", "Todos os nomes"], ["/palavras/", "Significado das palavras"]] as const;
  return (
    <html lang="pt-PT">
      <head>
        <meta charSet="utf-8" />
        <meta httpEquiv="Content-Security-Policy" content={`default-src 'none'; style-src 'self'; ${script ? "script-src 'self'; connect-src 'self'; " : ""}img-src data:; base-uri 'none'; form-action 'none'`} />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>{`${title} | Protótipo da Wiki CMR`}</title>
        <link rel="icon" href="data:," />
        <link rel="stylesheet" href="/styles.css" />
        {script && <script type="module" src={script} />}
      </head>
      <body>
        <a className="skip" href="#conteudo">Saltar para o conteúdo</a>
        <header>
          <p className="experimental"><strong>Protótipo experimental.</strong> Tudo nesta página é inventado.</p>
          <nav aria-label="Principal">
            <ul>{menu.map(([path, label]) => (
              <li key={path}><a href={path} aria-current={current === path ? "page" : undefined}>{label}</a></li>
            ))}</ul>
          </nav>
        </header>
        <main id="conteudo" tabIndex={-1}>{children}</main>
      </body>
    </html>
  );
}

/** The number of each source, and the words that a reader must see without opening it. */
export function Mark({ claim: k }: { claim: Claim }) {
  const { content, today, sources } = usePage();
  const numbers = [...new Set(refsOf(k).map((r) => sources.indexOf(r.source) + 1))];
  const words = [
    ...(k.evidence === "Verified" ? [] : [EVIDENCE[k.evidence][0]]),
    ...(correctionOf(content, k) ? ["Corrigida"] : []),
    ...(isOverdue(k, today) ? ["Verificação em atraso"] : []),
  ];
  if (k.evidence === "Unknown") return null;
  return (
    <span className="mark">
      <button type="button" popoverTarget={`f-${k.id}`}>
        <span className="hidden">{numbers.length > 1 ? "Fontes " : numbers.length ? "Fonte " : "Porquê? "}</span>
        {numbers.join(", ") || "?"}
      </button>
      {words.map((w) => <span key={w} className={`word ${w === "Provisória" ? "" : "strong"}`}> {w}</span>)}
    </span>
  );
}

export function Value({ claim }: { claim: Claim }) {
  const { content } = usePage();
  const target = claim.kind === "relation" || claim.kind === "row" ? claim.target : undefined;
  return <>{target ? <ThingName thing={target} /> : valueOf(content, claim)} <Mark claim={claim} /></>;
}

/** A link when the thing has an article, and plain text when it has none (E18). */
export function ThingName({ thing }: { thing: string }) {
  const { content } = usePage();
  const name = content.claims.find((c) => c.kind === "name" && c.thing === thing && c.nameKind === "official" && c.to === "..")
    ?? content.claims.find((c) => c.kind === "name" && c.thing === thing);
  const label = name?.kind === "name" ? name.value : thing;
  return content.articles.some((a) => a.thing === thing) ? <a href={articlePath(thing)}>{label}</a> : <>{label}</>;
}

function Links({ text }: { text: string }) {
  const parts = text.split(LINK);
  return <>{parts.map((p, i) => (i % 3 === 0 ? p : i % 3 === 1 ? <a key={i} href={articlePath(parts[i + 1]!)}>{p}</a> : null))}</>;
}

export function Text({ text }: { text: string }) {
  const { content } = usePage();
  return <>{parseText(text).map((part, i) => {
    if (!("claim" in part)) return <Fragment key={i}>{part.text}</Fragment>;
    const k = claimOf(content, part.claim);
    if (!k) return null;
    return part.text === undefined ? <Value key={i} claim={k} /> : <Fragment key={i}><Links text={part.text} /> <Mark claim={k} /></Fragment>;
  })}</>;
}

function RefList({ refs }: { refs: Ref[] }) {
  const { content, sources } = usePage();
  return <ul>{refs.map((r) => (
    <li key={r.source + r.place}>
      <a href={`#fonte-${r.source}`}>Fonte {sources.indexOf(r.source) + 1}: {content.sources.find((s) => s.id === r.source)?.title}</a>, {r.place}
    </li>
  ))}</ul>;
}

/**
 * One panel for each claim. The browser opens and closes it without a script. "autoFocus" moves the
 * focus into the panel when it opens, so that a screen reader reads it.
 */
export function ClaimPanels() {
  const { content, today, claims } = usePage();
  return <div className="panels">{claims.map((id) => {
    const k = claimOf(content, id);
    if (!k || k.evidence === "Unknown") return null;
    const correction = correctionOf(content, k);
    const [word, meaning] = EVIDENCE[k.evidence];
    return (
      <div key={id} id={`f-${id}`} popover="auto" role="dialog" tabIndex={-1} autoFocus aria-labelledby={`t-${id}`} aria-describedby={`d-${id}`}>
        <p className="statement" id={`t-${id}`}><strong>{labelOf(content, k)}:</strong> {valueOf(content, k)}</p>
        <div id={`d-${id}`}>
          <p><strong>{word}.</strong> {meaning}</p>
          {k.positions
            ? <>{k.positions.map((p) => <div key={p.value}><p>Posição: {p.value}</p><RefList refs={p.refs} /></div>)}<p>Porque não está resolvida: {k.reason}</p></>
            : <RefList refs={k.refs} />}
          {correction && (
            <p><strong>Corrigida a {showDate(correction.version.date)}.</strong> Antes dizia: {valueOf(content, correction.before)}. {correction.version.reason}</p>
          )}
          {k.checked && <p>Última verificação: {showDate(k.checked.on)}, por {k.checked.by}.</p>}
          {isOverdue(k, today) && <p><strong>Verificação em atraso.</strong> Esta informação pode ter mudado.</p>}
        </div>
        <button type="button" popoverTarget={`f-${id}`} popoverTargetAction="hide">Fechar</button>
      </div>
    );
  })}</div>;
}

export function SourceList() {
  const { content, claims, sources } = usePage();
  return <ol className="sources">{sources.map((id) => {
    const s = content.sources.find((x) => x.id === id)!;
    const uses = claims.flatMap((c) => {
      const k = claimOf(content, c);
      return k ? refsOf(k).filter((r) => r.source === id).map((r) => `${labelOf(content, k)} (${r.place})`) : [];
    });
    return (
      <li key={id} id={`fonte-${id}`} tabIndex={-1}>
        <strong>{s.title}</strong>. {s.publisher}. {s.published === "?" ? "Data de publicação desconhecida" : `Publicada: ${showDate(s.published)}`}.
        {" "}{RIGHTS[s.rights!]}. Lida a {showDate(s.read)}.
        <details><summary>{uses.length === 1 ? "1 afirmação usa" : `${uses.length} afirmações usam`} esta fonte</summary><ul>{uses.map((u) => <li key={u}>{u}</li>)}</ul></details>
      </li>
    );
  })}</ol>;
}

export const typeOf = (c: Content, thing: string) => TYPE[thingOf(c, thing)!.type];
export const stateWord = (state: string) => STATE[state] ?? state;
