import { Fragment, type ReactElement, type ReactNode } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { runChecks, type Report } from "./checks";
import { site as defaultContent } from "./content/extra";
import { showDate } from "./dates";
import {
  articleOf, claimOf, contentAt, countNotice, keyFacts, lastVersion, nameOf, parseText, relatedThings, rowsOf,
  shownClaims, stateClaim, textAt, type Article, type Claim, type Content, type Section, type Version,
} from "./model";
import {
  articlePath, ClaimPanels, Mark, Page, PageContext, refsOf, SourceList, stateWord, Text, ThingName, typeOf, usePage, Value,
} from "./parts";
import type { Entry } from "./search";
import { searchEntries, typeAndPlace } from "./search-file";
import { EVIDENCE, number, TYPE, valueOf } from "./words";

/** The made-up content is fixed in time, so the build uses a fixed day too. */
export const TODAY = "2027-01-01";

const KIND = { first: "Primeira versão", correction: "Correção", update: "Atualização" };
const slug = (name: string) =>
  name.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-");
const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

function Provider({ content, today, claims, children }: { content: Content; today: string; claims: string[]; children: ReactNode }) {
  const sources = [...new Set(claims.flatMap((id) => { const k = claimOf(content, id); return k ? refsOf(k).map((r) => r.source) : []; }))];
  return <PageContext.Provider value={{ content, today, claims, sources }}>{children}</PageContext.Provider>;
}

function OrderedList({ thing, list }: { thing: string; list: "points" | "stations" }) {
  const { content } = usePage();
  return <ol className="points">{rowsOf(content, thing, list).map((k) => {
    if (k.kind !== "row") return null;
    const own = k.target && list === "stations" ? stateClaim(content, k.target) : undefined;
    const state = own?.kind === "fact" ? String(own.value) : k.state;
    return (
      <li key={k.id}>
        <span className="what">{k.what}</span>{" "}
        <span className="where">
          {k.target ? <ThingName thing={k.target} /> : k.words}
          {state && state !== "Operational" && <> (<strong>{stateWord(state)}</strong>{own && <> <Mark claim={own} /></>})</>}
        </span>{" "}
        <span className="distance">
          {k.distance === "?" ? "Distância desconhecida" : `${k.distance.toLocaleString("pt-PT", { minimumFractionDigits: 1 })} km`} <Mark claim={k} />
        </span>
      </li>
    );
  })}</ol>;
}

function Population({ thing }: { thing: string }) {
  const { content } = usePage();
  const rows = content.claims.filter((k) => k.kind === "fact" && k.field === "population" && k.thing === thing);
  return (
    <table>
      <thead><tr><th scope="col">Data</th><th scope="col">Residentes</th><th scope="col">Variação</th></tr></thead>
      <tbody>{rows.map((k, i) => {
        const [now, before] = [k, rows[i - 1]].map((r) => (r?.kind === "fact" && typeof r.value === "number" ? r.value : undefined));
        const change = now !== undefined && before !== undefined ? now - before : undefined;
        return (
          <tr key={k.id}>
            <th scope="row">{showDate(k.from)}</th>
            <td>{now === undefined ? "Desconhecido" : number(now)} <Mark claim={k} /></td>
            <td>{change === undefined ? "Não se aplica" : <>
              {change < 0 ? "menos" : "mais"} {number(Math.abs(change))} ({((change / before!) * 100).toLocaleString("pt-PT", { minimumFractionDigits: 1, maximumFractionDigits: 1 })}%). <strong>Calculado</strong> com os dois valores.
            </>}</td>
          </tr>
        );
      })}</tbody>
    </table>
  );
}

function SectionBody({ thing, section: s }: { thing: string; section: Section }) {
  const { content } = usePage();
  return <>
    {s.paragraphs?.map((p) => <p key={p}><Text text={p} /></p>)}
    {s.list && <OrderedList thing={thing} list={s.list} />}
    {s.population && <Population thing={thing} />}
    {s.inside && <ul>{content.claims.filter((k) => k.kind === "relation" && k.relation === "is part of" && k.target === thing)
      .map((k) => <li key={k.id}><ThingName thing={k.thing} /> <Mark claim={k} /></li>)}</ul>}
  </>;
}

/** Counts are calculated and never written by hand. */
function NoticeLine({ article, old }: { article: Article; old?: Version }) {
  const { content } = usePage();
  const n = countNotice(content, article.thing, textAt(article, old?.number));
  const kinds = [
    n.Verified && plural(n.Verified, "verificada", "verificadas"), n.Provisional && plural(n.Provisional, "provisória", "provisórias"),
    n.Disputed && plural(n.Disputed, "disputada", "disputadas"),
  ].filter(Boolean);
  return (
    <p className="notice">
      {plural(n.Verified + n.Provisional + n.Disputed, "afirmação", "afirmações")} com fonte: {kinds.join(", ")}.
      {n.unknown > 0 && ` ${plural(n.unknown, "valor desconhecido", "valores desconhecidos")}.`}
      {n.noSource > 0 && <strong> {plural(n.noSource, "afirmação", "afirmações")} sem fonte.</strong>}
    </p>
  );
}

function ArticlePage({ article, old }: { article: Article; old?: Version }) {
  const { content } = usePage();
  const thing = article.thing;
  const text = textAt(article, old?.number);
  const last = lastVersion(article);
  const related = relatedThings(content, thing).filter((id) => articleOf(content, id));
  const contents = [...text.sections.map((s) => [s.id, s.title]), ["relacionados", "Artigos relacionados"], ["fontes", "Fontes"], ["revisao", "Revisão e versões"]];
  return (
    <Page title={old ? `${article.title}, versão ${old.number}` : article.title}>
      <article>
        <div className="top">
          <p className="type">{typeOf(content, thing)}</p>
          <h1>{article.title}</h1>
          {old && <p className="alert"><strong>Versão antiga.</strong> Esta é a versão {old.number}, de {showDate(old.date)}. <a href={articlePath(thing)}>Ver a versão atual</a></p>}
          {!old && article.status === "needs correction" && <p className="alert"><strong>Este artigo precisa de correção.</strong> {article.correctionReason}</p>}
          <NoticeLine article={article} old={old} />
          <p className="intro"><Text text={text.intro} /></p>
        </div>
        <section className="facts" aria-labelledby="dados">
          <h2 id="dados">Dados principais</h2>
          <dl>{keyFacts(content, thing).map((f) => (
            <div key={f.label}><dt>{f.label}</dt>{f.claims.length
              ? f.claims.map((k) => <dd key={k.id}>{k.kind === "row" && k.target === thing ? <><ThingName thing={k.thing} /> <Mark claim={k} /></> : <Value claim={k} />}</dd>)
              : <dd>Desconhecido</dd>}</div>
          ))}</dl>
        </section>
        <nav className="contents" aria-labelledby="neste-artigo">
          <h2 id="neste-artigo">Neste artigo</h2>
          <ul>{contents.map(([id, title]) => <li key={id}><a href={`#${id}`}>{title}</a></li>)}</ul>
        </nav>
        <div className="body">
          {text.sections.map((s) => <section key={s.id} aria-labelledby={s.id}><h2 id={s.id}>{s.title}</h2><SectionBody thing={thing} section={s} /></section>)}
          <section aria-labelledby="relacionados"><h2 id="relacionados">Artigos relacionados</h2>
            {related.length ? <ul>{related.map((id) => <li key={id}><a href={articlePath(id)}>{articleOf(content, id)!.title}</a>, {typeOf(content, id).toLowerCase()}</li>)}</ul> : <p>Nenhum.</p>}
          </section>
          <section aria-labelledby="fontes"><h2 id="fontes">Fontes</h2><SourceList /></section>
          <section aria-labelledby="revisao"><h2 id="revisao">Revisão e versões</h2>
            <p>Última revisão: {showDate((old ?? last).date)}, por {(old ?? last).reviewer}. Texto escrito com ajuda de inteligência artificial e revisto por uma pessoa inventada.</p>
            <p><a href={`${articlePath(thing)}historia/`}>Ver as versões deste artigo ({article.versions.length})</a></p>
          </section>
        </div>
        <ClaimPanels />
      </article>
    </Page>
  );
}

function HistoryPage({ article }: { article: Article }) {
  const path = articlePath(article.thing);
  const last = lastVersion(article).number;
  return (
    <Page title={`Versões de ${article.title}`}>
      <p><a href={path}>Voltar ao artigo</a></p>
      <h1>Versões de {article.title}</h1>
      <ol className="versions" reversed>{[...article.versions].reverse().map((v) => (
        <li key={v.number} value={v.number}>
          <h2>Versão {v.number}: {KIND[v.kind]}</h2>
          <p>{showDate(v.date)}. Autor: {v.author}. Revisor: {v.reviewer}.</p>
          <p>Razão: {v.reason}</p>
          <ul>
            <li><a href={v.number === last ? path : `${path}versao-${v.number}/`}>Ler a versão {v.number}</a></li>
            {article.versions.filter((o) => o.number < v.number).map((o) => (
              <li key={o.number}><a href={`${path}comparar-${o.number}-${v.number}/`}>Comparar com a versão {o.number}</a></li>
            ))}
          </ul>
        </li>
      ))}</ol>
    </Page>
  );
}

const plainText = (c: Content, text: string) =>
  parseText(text).map((p) => ("claim" in p ? p.text ?? valueOf(c, claimOf(c, p.claim)!) : p.text)).join("").replace(/\[([^\]]+)\]\([^)]+\)/g, "$1");
const describe = (c: Content, k: Claim | undefined) => k
  ? `${valueOf(c, k)}. ${EVIDENCE[k.evidence][0]}. De ${showDate(k.from)} a ${showDate(k.to)}. ${refsOf(k).map((r) => `${c.sources.find((s) => s.id === r.source)?.title}, ${r.place}`).join("; ") || "Sem fonte"}.`
  : "Não existia.";

function ComparePage({ content, article, from, to }: { content: Content; article: Article; from: Version; to: Version }) {
  const [a, b] = [contentAt(content, from.date), contentAt(content, to.date)];
  const [textA, textB] = [textAt(article, from.number), textAt(article, to.number)];
  const ids = [...new Set([...shownClaims(a, article.thing, textA), ...shownClaims(b, article.thing, textB)])];
  const changes = ids.map((id) => ({ id, before: describe(a, claimOf(a, id)), after: describe(b, claimOf(b, id)) })).filter((c) => c.before !== c.after);
  const passages = (c: Content, t: typeof textA) => [t.intro, ...t.sections.flatMap((s) => s.paragraphs ?? [])].map((p) => plainText(c, p));
  const [passA, passB] = [passages(a, textA), passages(b, textB)];
  const Pair = ({ before, after }: { before: string; after: string }) => (
    <dl className="pair"><div className="before"><dt>Antes</dt><dd>{before}</dd></div><div className="after"><dt>Depois</dt><dd>{after}</dd></div></dl>
  );
  const removed = passA.filter((p) => !passB.includes(p)).join(" ");
  const added = passB.filter((p) => !passA.includes(p)).join(" ");
  return (
    <Page title={`Comparar versões ${from.number} e ${to.number} de ${article.title}`}>
      <p><a href={`${articlePath(article.thing)}historia/`}>Voltar às versões</a></p>
      <h1>{article.title}: versões {from.number} e {to.number}</h1>
      <h2>Razões das mudanças</h2>
      <ul>{article.versions.filter((v) => v.number > from.number && v.number <= to.number).map((v) => (
        <li key={v.number}><strong>Versão {v.number}, {KIND[v.kind].toLowerCase()}, {showDate(v.date)}:</strong> {v.reason}</li>
      ))}</ul>
      <h2>Afirmações que mudaram</h2>
      {changes.length ? changes.map((c) => {
        const k = claimOf(b, c.id) ?? claimOf(a, c.id)!;
        return <Fragment key={c.id}><h3>{k.kind === "fact" && k.field === "state" ? `Estado: ${stateWord(String(k.value)).toLowerCase()}` : labelFor(b, k)}</h3><Pair before={c.before} after={c.after} /></Fragment>;
      }) : <p>Nenhuma.</p>}
      <h2>Texto que mudou</h2>
      {removed || added ? <Pair before={removed || "Não existia."} after={added || "Foi retirado."} /> : <p>Nenhum.</p>}
    </Page>
  );
}
const labelFor = (c: Content, k: Claim) => (k.kind === "fact" ? { length: "Extensão", platforms: "Plataformas" }[k.field as string] ?? k.field : valueOf(c, k));

/** Type, place and article of one thing. */
function ThingLine({ thing }: { thing: string }) {
  const { content } = usePage();
  const { type, place } = typeAndPlace(content, thing);
  const article = articleOf(content, thing);
  return <>
    {article ? <a href={articlePath(thing)}>{article.title}</a> : nameOf(content, thing)}
    {", "}{type}
    {place && `, em ${place}`}
    {!article && ". Ainda não tem artigo."}
  </>;
}

function HomePage() {
  const { content } = usePage();
  return (
    <Page title="Todas as coisas" current="/">
      <h1>Todas as coisas</h1>
      <p>Cada coisa aparece com o seu tipo e lugar. Algumas ainda não têm artigo.</p>
      <p><a href="/pesquisa/">Pesquisar por nome ou código</a></p>
      {(Object.keys(TYPE) as (keyof typeof TYPE)[]).map((type) => (
        <section key={type} aria-labelledby={type}>
          <h2 id={type}>{TYPE[type]}</h2>
          <ul>{content.things.filter((t) => t.type === type).map((t) => <li key={t.id}><ThingLine thing={t.id} /></li>)}</ul>
        </section>
      ))}
    </Page>
  );
}

/** Every published name and code, and the things that use it (E17). */
function namesOf(content: Content): [string, string[]][] {
  const names = new Map<string, Set<string>>();
  for (const k of content.claims) {
    if ((k.kind === "name" || k.kind === "code") && k.evidence !== "Unverified") names.set(k.value, (names.get(k.value) ?? new Set()).add(k.thing));
  }
  return [...names].map(([name, things]): [string, string[]] => [name, [...things]]).sort(([a], [b]) => a.localeCompare(b, "pt"));
}

function NamesPage() {
  const { content } = usePage();
  return (
    <Page title="Todos os nomes" current="/nomes/">
      <h1>Todos os nomes</h1>
      <p>Esta lista tem nomes atuais, nomes antigos e códigos.</p>
      <p><a href="/pesquisa/">Pesquisar por nome ou código</a></p>
      <ul>{namesOf(content).map(([name, things]) => (
        <li key={name}>{things.length > 1
          ? <><a href={`/nome/${slug(name)}/`}>{name}</a>, {things.length} coisas com este nome</>
          : nameOf(content, things[0]!) === name ? <ThingLine thing={things[0]!} /> : <>{name}: ver <ThingLine thing={things[0]!} /></>}</li>
      ))}</ul>
    </Page>
  );
}

const ChoicePage = ({ name, things }: { name: string; things: string[] }) => (
  <Page title={`${name}: escolher`}>
    <h1>{name}</h1>
    <p>{things.length} coisas têm este nome. Qual procura?</p>
    <ul className="choices">{things.map((t) => <li key={t}><ThingLine thing={t} /></li>)}</ul>
    <p><a href="/nomes/">Voltar a todos os nomes</a></p>
  </Page>
);

/** Without the script, the page leads to the list of all names. The script shows the search box. */
const SearchPage = () => (
  <Page title="Pesquisar" script="/pesquisa.js">
    <h1>Pesquisar</h1>
    <p id="sem-pesquisa">A caixa de pesquisa precisa de JavaScript. Sem ele, use a lista de todos os nomes, em baixo.</p>
    <form id="pesquisa" role="search" hidden>
      <label htmlFor="procurar">Nome, nome antigo ou código</label>
      <p id="ajuda">Também pode juntar o tipo e o município, por exemplo "ponte amostra". A pesquisa não é guardada nem enviada.</p>
      <div className="box">
        <input id="procurar" type="search" autoComplete="off" spellCheck={false} aria-describedby="ajuda" />
        <button type="submit">Pesquisar</button>
      </div>
    </form>
    <p id="estado" role="status" />
    <div id="resultados" />
    <p><a href="/nomes/">Ver todos os nomes</a></p>
  </Page>
);

const WordsPage = () => (
  <Page title="Significado das palavras" current="/palavras/">
    <h1>Significado das palavras</h1>
    <dl className="words">
      {Object.values(EVIDENCE).map(([word, meaning]) => <div key={word}><dt>{word}</dt><dd>{meaning}</dd></div>)}
      <div><dt>Corrigida</dt><dd>A Wiki estava errada. O texto anterior, a data e a razão aparecem junto da fonte.</dd></div>
      <div><dt>Verificação em atraso</dt><dd>A informação foi confirmada há demasiado tempo e pode ter mudado.</dd></div>
      <div><dt>Calculado</dt><dd>O valor resulta de outros valores que têm fonte.</dd></div>
    </dl>
  </Page>
);

const MovedPage = ({ content, target }: { content: Content; target: string }) => (
  <Page title="Endereço antigo">
    <h1>Este endereço mudou</h1>
    <p>A coisa que procura está agora em <a href={articlePath(target)}>{nameOf(content, target)}</a>.</p>
  </Page>
);

export class StoppedError extends Error {
  constructor(readonly reports: Report[]) {
    super(`Nothing was built. ${reports.map((r) => `${r.check} ${r.record}: ${r.problem}`).join("; ")}`);
  }
}

/** Runs every check, then builds every page. A "stop" result prevents the build. */
export function buildSite(content: Content = defaultContent, today = TODAY): { pages: Map<string, string>; reports: Report[]; searchFile: Entry[] } {
  const reports = runChecks(content, today);
  const stops = reports.filter((r) => r.result === "stop");
  if (stops.length) throw new StoppedError(stops);
  const pages = new Map<string, string>();
  const add = (path: string, page: ReactElement, at = content, claims: string[] = [], day = today) =>
    pages.set(path, `<!doctype html>${renderToStaticMarkup(<Provider content={at} today={day} claims={claims}>{page}</Provider>)}`);

  add("/", <HomePage />);
  add("/nomes/", <NamesPage />);
  add("/palavras/", <WordsPage />);
  add("/pesquisa/", <SearchPage />);
  for (const [name, things] of namesOf(content)) if (things.length > 1) add(`/nome/${slug(name)}/`, <ChoicePage name={name} things={things} />);
  for (const [old, target] of Object.entries(content.retired)) add(articlePath(old), <MovedPage content={content} target={target} />);
  for (const article of content.articles) {
    const path = articlePath(article.thing);
    add(path, <ArticlePage article={article} />, content, shownClaims(content, article.thing, textAt(article)));
    add(`${path}historia/`, <HistoryPage article={article} />);
    for (const v of article.versions) {
      if (v !== lastVersion(article)) {
        const then = contentAt(content, v.date);
        add(`${path}versao-${v.number}/`, <ArticlePage article={article} old={v} />, then, shownClaims(then, article.thing, textAt(article, v.number)), v.date);
      }
      for (const o of article.versions.filter((x) => x.number < v.number)) {
        add(`${path}comparar-${o.number}-${v.number}/`, <ComparePage content={content} article={article} from={o} to={v} />);
      }
    }
  }
  return { pages, reports, searchFile: searchEntries(content) };
}
