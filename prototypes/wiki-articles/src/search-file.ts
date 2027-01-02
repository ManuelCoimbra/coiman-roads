import { articleOf, nameOf, stateClaim, type Content } from "./model";
import { typeOf } from "./parts";
import type { Entry, Label } from "./search";
import { STATE, valueOf } from "./words";

const SAY_STATE = ["Temporarily closed", "Closed", "Removed", "Not opened"];

/** The type and the place of a thing, in the words of the list of all things. */
export function typeAndPlace(c: Content, thing: string): { type: string; place?: string } {
  const place = c.claims.find((k) => k.kind === "relation" && k.thing === thing && (k.relation === "is in" || k.relation === "is part of") && k.evidence !== "Unverified");
  const level = c.claims.find((k) => k.kind === "fact" && k.thing === thing && k.field === "level");
  return {
    type: (level ? valueOf(c, level).replace(/ \(.*/, "") : typeOf(c, thing)).toLowerCase(),
    ...(place?.kind === "relation" ? { place: nameOf(c, place.target) } : {}),
  };
}

/** What the search file holds: names and codes with a source (M7), type, place and state. */
export function searchEntries(c: Content): Entry[] {
  return c.things.map(({ id }) => {
    const shown = nameOf(c, id);
    const labels: Label[] = [[shown]];
    for (const k of c.claims) {
      if (k.thing !== id || k.evidence === "Unverified") continue;
      if (k.kind === "code") labels.push([k.value, "c"]);
      if (k.kind === "name" && k.value !== shown) labels.push([k.value, k.to === ".." ? "o" : "b"]);
    }
    const { type, place } = typeAndPlace(c, id);
    const state = stateClaim(c, id);
    return {
      id, n: labels, t: type,
      ...(place ? { p: place } : {}),
      ...(state?.kind === "fact" && SAY_STATE.includes(String(state.value)) ? { s: STATE[state.value]!.toLowerCase() } : {}),
      ...(articleOf(c, id) ? { a: 1 as const } : {}),
    };
  });
}
