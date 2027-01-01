import { useState } from "react";
import { type Change, compareRevisions, compareWords } from "./compare";
import { formatDate } from "./format";
import { type Article, type Claim, citationsOf, type Collection, plainText, sectionsFor } from "./model";

const CHANGE_LABELS: Record<Change["type"], string> = { added: "Added", removed: "Removed", changed: "Changed" };

const Positions = ({ claim }: { claim: Claim }) =>
  claim.state === "disputed" && (
    <ul>
      {claim.positions.map((position) => (
        <li key={position.text}>{position.text}</li>
      ))}
    </ul>
  );

const Difference = ({ before, after }: { before: string; after: string }) => (
  <p>
    {compareWords(before, after).map((part, index) => {
      const space = index > 0 && " ";
      if (part.type === "same") {
        return (
          <span key={index}>
            {space}
            {part.text}
          </span>
        );
      }
      const Tag = part.type === "removed" ? "del" : "ins";
      return (
        <span key={index}>
          {space}
          <Tag>
            <span className="hidden">{part.type === "removed" ? "Removed: " : "Added: "}</span>
            {part.text}
            <span className="hidden">.</span>
          </Tag>
        </span>
      );
    })}
  </p>
);

export function HistoryPage({ article, collection: { sources } }: { article: Article; collection: Collection }) {
  const latest = article.revisions.length;
  const [first, setFirst] = useState(Math.max(1, latest - 1));
  const [second, setSecond] = useState(latest);
  const older = Math.min(first, second);
  const newer = Math.max(first, second);
  const changes = compareRevisions(article.revisions[older - 1], article.revisions[newer - 1]);
  const sections = sectionsFor(article.kind);

  const describeSources = (claim: Claim) =>
    citationsOf(claim)
      .map(({ sourceId, location }) => `${sources.find((source) => source.id === sourceId)?.title}, ${location}`)
      .join("; ") || "none";

  const renderChange = ({ before, after }: Change) => {
    if (!before || !after) {
      const claim = (after ?? before)!;
      return (
        <>
          <p>{plainText(claim)}</p>
          <Positions claim={claim} />
          <p className="quiet">Source: {describeSources(claim)}</p>
        </>
      );
    }
    const sourcesBefore = describeSources(before);
    const sourcesAfter = describeSources(after);
    return (
      <>
        <Difference before={plainText(before)} after={plainText(after)} />
        <Positions claim={after} />
        {before.state !== after.state && (
          <p className="quiet">
            {after.state === "stated" ? `No longer marked as ${before.state}` : `Now marked as ${after.state}`}
          </p>
        )}
        {sourcesBefore === sourcesAfter ? (
          <p className="quiet">Source unchanged: {sourcesAfter}</p>
        ) : (
          <p className="quiet">
            Source before: {sourcesBefore}
            <br />
            Source after: {sourcesAfter}
          </p>
        )}
      </>
    );
  };

  const versionSelect = (id: string, label: string, value: number, change: (value: number) => void) => (
    <div>
      <label htmlFor={id}>{label}</label>
      <select id={id} value={value} onChange={(event) => change(Number(event.target.value))}>
        {article.revisions.map((revision) => (
          <option key={revision.number} value={revision.number}>
            Version {revision.number}, {formatDate(revision.date)}
          </option>
        ))}
      </select>
    </div>
  );

  return (
    <div className="history">
      <section aria-labelledby="compare">
        <h2 id="compare">Compare two versions</h2>
        {latest === 1 ? (
          <p>This article has only one version, so there is nothing to compare.</p>
        ) : (
          <>
            <div className="selects">
              {versionSelect("first", "One version", first, setFirst)}
              {versionSelect("second", "Another version", second, setSecond)}
            </div>
            <p role="status">
              {older === newer
                ? "Choose two different versions."
                : `From version ${older} to version ${newer}: ${changes.length} ${changes.length === 1 ? "change" : "changes"}.`}
            </p>
            {older !== newer && (
              <>
                <h3>Why it changed</h3>
                <ul>
                  {article.revisions.slice(older, newer).map((revision) => (
                    <li key={revision.number}>
                      Version {revision.number}: {revision.reason}
                    </li>
                  ))}
                </ul>
                <h3>What changed</h3>
                {changes.map((change) => (
                  <div key={change.claimId} className="change">
                    <p>
                      <span className="label">{CHANGE_LABELS[change.type]}</span> in{" "}
                      {sections.find((section) => section.id === change.section)?.title}
                    </p>
                    {renderChange(change)}
                  </div>
                ))}
              </>
            )}
          </>
        )}
      </section>
      <section aria-labelledby="versions">
        <h2 id="versions">All versions</h2>
        <ol className="timeline">
          {[...article.revisions].reverse().map((revision) => (
            <li key={revision.number}>
              <p className="when">
                Version {revision.number}, {formatDate(revision.date)}
              </p>
              <p>{revision.reason}</p>
              <p className="quiet">
                Written by {revision.author}, reviewed by {revision.reviewer}
              </p>
            </li>
          ))}
        </ol>
      </section>
    </div>
  );
}
