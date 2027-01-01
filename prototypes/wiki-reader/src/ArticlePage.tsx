import { type ReactNode, useMemo } from "react";
import { AreaMap } from "./AreaMap";
import { ClosableSection } from "./ClosableSection";
import { Drawing } from "./Drawing";
import { ClaimText, EvidenceContext, NoSource, useSources, WithSources } from "./evidence";
import { focusHeading } from "./focus";
import { formatDate } from "./format";
import {
  type Article,
  bodySections,
  type Citation,
  type Claim,
  claimsIn,
  type Collection,
  type CorrectedClaim,
  currentRevision,
  type DisputedClaim,
  factsOf,
  factValue,
  formatNumber,
  lacksSource,
  previousWording,
  type Section,
  type Service,
  sectionsFor,
  sourceOrder,
  STOP_LABELS,
} from "./model";
import { articleLink, historyLink } from "./router";
import { Code } from "./TitleBlock";

/** Claims that read on as one paragraph. Each keeps its own sources. */
function Paragraph({ claims, className }: { claims: Claim[]; className?: string }) {
  const { cite, panel } = useSources();
  return (
    <>
      <p className={className}>
        {claims.map((claim, index) => (
          <span key={claim.id}>
            {index > 0 && " "}
            <span className={lacksSource(claim) ? "unsourced" : undefined}>
              <ClaimText claim={claim}>{cite(claim.id, claim.citations)}</ClaimText>
            </span>
            <NoSource claim={claim} />
          </span>
        ))}
      </p>
      {panel}
    </>
  );
}

function Corrected({ claim, article }: { claim: CorrectedClaim; article: Article }) {
  const { cite, panel } = useSources();
  const correction = article.revisions.find((revision) => revision.number === claim.correctedIn);
  return (
    <div>
      <p>
        <ClaimText claim={claim}>{cite(claim.id, claim.citations)}</ClaimText>{" "}
        <span className="label">Corrected</span>
        <NoSource claim={claim} />
      </p>
      {panel}
      <p className="quiet note">
        Corrected on {correction && formatDate(correction.date)}. Before: “{previousWording(article, claim)}”{" "}
        <a href={historyLink(article.id)}>Compare the versions</a>
      </p>
    </div>
  );
}

function Disputed({ claim }: { claim: DisputedClaim }) {
  const { cite, panel } = useSources();
  return (
    <div className="disputed" role="group" aria-label="Disputed claim">
      <p>
        <ClaimText claim={claim}>{cite(claim.id, claim.citations)}</ClaimText>{" "}
        <span className="label warning">Disputed</span>
      </p>
      <ul>
        {claim.positions.map((position, index) => (
          <li key={position.text}>
            <WithSources text={position.text}>{cite(`${claim.id}-${index}`, position.citations)}</WithSources>
            {position.citations.length === 0 && (
              <>
                {" "}
                <span className="label warning">No source</span>
              </>
            )}
          </li>
        ))}
      </ul>
      {panel}
      <p>
        <strong>Why {claim.positions.length === 2 ? "neither" : "none"} is accepted:</strong> {claim.unresolvedReason}
      </p>
    </div>
  );
}

/** Joins neighbouring plain claims into paragraphs, and gives the others their own block. */
function Blocks({ claims, article }: { claims: Claim[]; article: Article }) {
  const blocks: ReactNode[] = [];
  let run: Claim[] = [];
  const flush = () => {
    if (run.length > 0) blocks.push(<Paragraph key={run[0].id} claims={run} />);
    run = [];
  };
  for (const claim of claims) {
    if (claim.state === "stated") {
      run.push(claim);
      continue;
    }
    flush();
    blocks.push(
      claim.state === "disputed" ? (
        <Disputed key={claim.id} claim={claim} />
      ) : (
        <Corrected key={claim.id} claim={claim} article={article} />
      ),
    );
  }
  flush();
  return blocks;
}

/** One source often supports a whole table. It is then shown once, above the table. */
const sharedCitations = (claims: Claim[]): Citation[] =>
  claims.length > 1 && claims.every((claim) => JSON.stringify(claim.citations) === JSON.stringify(claims[0].citations))
    ? claims[0].citations
    : [];

function StopRow({ claim, showSources }: { claim: Claim; showSources: boolean }) {
  const { cite, panel } = useSources();
  const { km, type, number, joins } = claim.stop!;
  return (
    <>
      <tr className={`stop ${type.replaceAll(" ", "-")}`}>
        <td className="rail">{km.toFixed(1)}</td>
        <th scope="row">
          {STOP_LABELS[type]}
          {number && ` ${number}`}
        </th>
        <td>
          <ClaimText claim={claim}>{showSources && cite(claim.id, claim.citations)}</ClaimText>
          {joins.map((code) => (
            <span key={code}>
              {" "}
              <Code>{code}</Code>
            </span>
          ))}
          <NoSource claim={claim} />
        </td>
      </tr>
      {panel && (
        <tr>
          <td className="rail" />
          <td colSpan={2}>{panel}</td>
        </tr>
      )}
    </>
  );
}

function Stops({ claims }: { claims: Claim[] }) {
  const { cite, panel } = useSources();
  const shared = sharedCitations(claims);
  return (
    <>
      {shared.length > 0 && <p className="quiet">Source for every point: {cite("stops", shared)}</p>}
      {panel}
      <table className="stops">
        <thead>
          <tr>
            <th scope="col">Km</th>
            <th scope="col">Point</th>
            <th scope="col">Leads to</th>
          </tr>
        </thead>
        <tbody>
          {claims.map((claim) => (
            <StopRow key={claim.id} claim={claim} showSources={shared.length === 0} />
          ))}
        </tbody>
      </table>
    </>
  );
}

/** The share is calculated from the two numbers, so it needs no source of its own. */
function change(from: number | undefined, to: number): string {
  if (!from) return "";
  const percent = (to / from - 1) * 100;
  return `${percent < 0 ? "−" : "+"}${Math.abs(percent).toFixed(1)}%`;
}

function PopulationRow({ claim, previous, showSources }: { claim: Claim; previous?: Claim; showSources: boolean }) {
  const { cite, panel } = useSources();
  const { year, residents } = claim.census!;
  return (
    <>
      <tr>
        <th scope="row">{year}</th>
        <td>
          <WithSources text={formatNumber(residents)}>{showSources && cite(claim.id, claim.citations)}</WithSources>
          <NoSource claim={claim} />
        </td>
        <td>{change(previous?.census?.residents, residents)}</td>
      </tr>
      {panel && (
        <tr>
          <td colSpan={3}>{panel}</td>
        </tr>
      )}
    </>
  );
}

function Population({ claims }: { claims: Claim[] }) {
  const { cite, panel } = useSources();
  const shared = sharedCitations(claims);
  return (
    <>
      {shared.length > 0 && <p className="quiet">Source for every year: {cite("population", shared)}</p>}
      {panel}
      <table className="population">
        <thead>
          <tr>
            <th scope="col">Year</th>
            <th scope="col">Residents</th>
            <th scope="col">Since the row above</th>
          </tr>
        </thead>
        <tbody>
          {claims.map((claim, index) => (
            <PopulationRow key={claim.id} claim={claim} previous={claims[index - 1]} showSources={shared.length === 0} />
          ))}
        </tbody>
      </table>
    </>
  );
}

function ServiceRow({ claim, here }: { claim: Claim; here: string }) {
  const { cite, panel } = useSources();
  const { code, tone, previous, next } = claim.service!;
  const side = (label: string, place: string, neighbour: Service["previous"]) =>
    neighbour && (
      <div className={place}>
        <dt>{label}</dt>
        <dd>
          <strong lang="pt-PT">{neighbour.name}</strong>
          <br />
          <span className="quiet">
            towards <span lang="pt-PT">{neighbour.towards}</span>
          </span>
        </dd>
      </div>
    );
  return (
    <li className={`service ${tone}`}>
      <p>
        <Code>{code}</Code> <ClaimText claim={claim}>{cite(claim.id, claim.citations)}</ClaimText>
        <NoSource claim={claim} />
      </p>
      <dl className={`line${previous ? "" : " no-previous"}${next ? "" : " no-next"}`}>
        {side("Previous station", "previous", previous)}
        <div className="here">
          <dt>This station</dt>
          <dd>
            <strong lang="pt-PT">{here}</strong>
            {(!previous || !next) && (
              <>
                <br />
                <span className="quiet">{next ? "Trains start here" : "Trains end here"}</span>
              </>
            )}
          </dd>
        </div>
        {side("Next station", "next", next)}
      </dl>
      {panel}
    </li>
  );
}

const Timeline = ({ claims, article }: { claims: Claim[]; article: Article }) => (
  <ol className="timeline">
    {claims.map((claim) => (
      <li key={claim.id}>
        <p className="when">{claim.when}</p>
        <Blocks claims={[claim]} article={article} />
      </li>
    ))}
  </ol>
);

function FactRow({ claim, article }: { claim: Claim; article: Article }) {
  const { cite, panel } = useSources();
  const disputed = claim.state === "disputed";
  return (
    <div>
      <dt>{claim.fact!.label}</dt>
      <dd>
        <WithSources text={factValue(claim)}>{!disputed && cite(claim.id, claim.citations)}</WithSources>
        {disputed ? (
          <>
            {" "}
            <SectionLink className="label warning" article={article} id={claim.section}>
              Disputed
            </SectionLink>
          </>
        ) : (
          <NoSource claim={claim} />
        )}
        {panel}
      </dd>
    </div>
  );
}

/** Says how well the article is supported before anybody relies on it. */
/** Opens the section itself, because a link to the current address changes nothing in the browser. */
const SectionLink = ({ article, id, className, children }: { article: Article; id: string; className?: string; children: ReactNode }) => (
  <a className={className} href={articleLink(article.id, id)} onClick={() => focusHeading(id)}>
    {children}
  </a>
);

function Support({ article, claims, sections }: { article: Article; claims: Claim[]; sections: Section[] }) {
  const unsourced = claims.filter(lacksSource);
  const disputed = claims.filter((claim) => claim.state === "disputed");
  const places = (found: Claim[]) =>
    sections
      .filter((section) => found.some((claim) => claim.section === section.id))
      .map((section, index) => (
        <span key={section.id}>
          {index > 0 && ", "}
          <SectionLink article={article} id={section.id}>
            {section.title}
          </SectionLink>
        </span>
      ));
  return (
    <p className="support">
      {claims.length - unsourced.length} of {claims.length} statements have a source.
      {unsourced.length > 0 && (
        <>
          {" "}
          Do not rely on the {unsourced.length === 1 ? "one" : unsourced.length} without: {places(unsourced)}.
        </>
      )}
      {disputed.length > 0 && (
        <>
          {" "}
          {disputed.length === 1 ? "One is" : `${disputed.length} are`} disputed: {places(disputed)}.
        </>
      )}
    </p>
  );
}

export function ArticlePage({ article, collection }: { article: Article; collection: Collection }) {
  const revision = currentRevision(article);
  const sections = bodySections(article.kind).filter((section) => claimsIn(revision, section).length > 0);
  const [lead] = sectionsFor(article.kind);
  const evidence = useMemo(() => ({ ...collection, order: sourceOrder(article) }), [article, collection]);

  const content = (section: Section) => {
    const claims = claimsIn(revision, section);
    switch (section.layout) {
      case "stops":
        return <Stops claims={claims} />;
      case "population":
        return <Population claims={claims} />;
      case "services":
        return (
          <ul className="services">
            {claims.map((claim) => (
              <ServiceRow key={claim.id} claim={claim} here={article.title} />
            ))}
          </ul>
        );
      case "timeline":
        return <Timeline claims={claims} article={article} />;
      default:
        return <Blocks claims={claims} article={article} />;
    }
  };

  const entry = (id: string, title: string) => (
    <li key={id}>
      <SectionLink article={article} id={id}>
        {title}
      </SectionLink>
    </li>
  );

  return (
    <EvidenceContext value={evidence}>
      <article>
        <div className="lead">
          <Paragraph claims={claimsIn(revision, lead)} />
          <Support article={article} claims={revision.claims} sections={sections} />
        </div>
        <aside className="facts" aria-labelledby="section-facts">
          <h2 id="section-facts" tabIndex={-1}>
            Key facts
          </h2>
          <figure>
            <Drawing name={article.picture.drawing} description={article.picture.description} />
            <figcaption>
              {article.picture.caption}. Drawing, not evidence: {article.picture.creator}. Licence: {article.picture.licence}.
            </figcaption>
          </figure>
          <dl>
            {factsOf(revision).map((claim) => (
              <FactRow key={claim.id} claim={claim} article={article} />
            ))}
          </dl>
          <AreaMap map={collection.map} articleId={article.id} />
          <p className="quiet">
            Last reviewed {formatDate(article.lastReviewed)}
            <br />
            Identifier {article.entityId}
          </p>
        </aside>
        <nav className="contents" aria-label="On this page">
          <ul>
            {sections.map(({ id, title }) => entry(id, title))}
            {entry("related", "Related articles")}
            {entry("sources", "Sources")}
          </ul>
        </nav>
        {/* The key makes every article start with its sections open. */}
        <div className="body" key={article.id}>
          {sections.map((section) => (
            <ClosableSection key={section.id} id={section.id} title={section.title}>
              {content(section)}
            </ClosableSection>
          ))}
          <ClosableSection id="related" title="Related articles">
            <ul>
              {article.related.map(({ articleId, relation }) => (
                <li key={`${relation}-${articleId}`}>
                  {relation}{" "}
                  <a href={articleLink(articleId)} lang="pt-PT">
                    {collection.articles.find((candidate) => candidate.id === articleId)?.title}
                  </a>
                </li>
              ))}
            </ul>
          </ClosableSection>
          <ClosableSection id="sources" title="Sources">
            <ol className="sources">
              {evidence.order.map((id) => {
                const source = collection.sources.find((candidate) => candidate.id === id);
                return (
                  source && (
                    <li key={id}>
                      {source.title}. {source.publisher}, {formatDate(source.published)}.
                    </li>
                  )
                );
              })}
            </ol>
          </ClosableSection>
        </div>
      </article>
    </EvidenceContext>
  );
}
