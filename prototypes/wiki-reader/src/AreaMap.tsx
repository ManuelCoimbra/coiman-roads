import type { DrawnMap, MapPlace } from "./model";
import { articleLink } from "./router";

function Place({ place, current }: { place: MapPlace; current: boolean }) {
  const [x, y] = place.label;
  const words = (
    <text x={x} y={y} textAnchor={place.anchor} lang={place.name.includes(" de ") ? "pt-PT" : undefined}>
      {place.name}
    </text>
  );
  if (!place.articleId || current) return <g className={current ? "current" : undefined}>{words}</g>;
  // The link is taller than its words, so that it is easy to touch on a phone.
  const width = place.name.length * 8 + 12;
  return (
    <a href={articleLink(place.articleId)}>
      <rect x={place.anchor === "end" ? x - width + 6 : x - 6} y={y - 21} width={width} height="31" rx="4" />
      {words}
    </a>
  );
}

const KEY = [
  ["road", "Road"],
  ["rail", "Railway"],
  ["river", "River"],
  ["ferry", "Former ferry"],
] as const;

/** Each kind of line has its own pattern, so that the map does not depend on colour. */
const Line = ({ kind, path }: { kind: DrawnMap["lines"][number]["kind"]; path: string }) => (
  <>
    <path d={path} className={kind} />
    {kind === "rail" && <path d={path} className="sleepers" />}
  </>
);

/** One drawing of the invented area. Each article marks its own subject on it. */
export function AreaMap({ map, articleId }: { map: DrawnMap; articleId: string }) {
  const isCurrent = (item: { articleId?: string }) => item.articleId === articleId;
  const subject = map.places.find(isCurrent);
  const name = subject?.name === "Former ferry" ? "the former ferry" : subject?.name;
  const hasRoute = map.lines.some(isCurrent);
  return (
    <figure className="map">
      <svg viewBox="0 0 360 310" role="group" aria-label={map.description}>
        <g aria-hidden="true">
          <rect width="360" height="310" className="land" />
          <path d="M0 0 H62 C82 60 50 110 70 160 L84 190 C98 220 78 250 92 284 L98 310 H0 Z" className="sea" />
          {map.lines.filter(isCurrent).map((line) => (
            <path key={line.path} d={line.path} className="highlight" />
          ))}
          {map.lines.map((line) => (
            <Line key={line.path} kind={line.kind} path={line.path} />
          ))}
          {map.places.map((place) => (
            <circle key={place.name} cx={place.mark[0]} cy={place.mark[1]} r={isCurrent(place) ? 9 : 5} className={isCurrent(place) ? "subject" : "mark"} />
          ))}
          <path d="M334 268 V294 M334 264 l-6 12 h12 Z" className="north" />
          <text x="334" y="258" textAnchor="middle">
            N
          </text>
        </g>
        {map.places.map((place) => (
          <Place key={place.name} place={place} current={isCurrent(place)} />
        ))}
      </svg>
      <ul className="map-key" aria-label="Map key">
        {KEY.map(([kind, words]) => (
          <li key={kind}>
            <svg viewBox="0 0 36 16" aria-hidden="true">
              <Line kind={kind} path="M4 8 H32" />
            </svg>
            {words}
          </li>
        ))}
      </ul>
      <figcaption>
        {subject && `The large dot marks ${name}${hasRoute ? ", and the yellow line shows its route" : ""}. `}
        Drawn map of an invented area, not to scale. Drawing: {map.creator}. Licence: {map.licence}.
      </figcaption>
    </figure>
  );
}
