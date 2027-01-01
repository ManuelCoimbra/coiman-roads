import { useSyncExternalStore } from "react";

export type Route =
  | { page: "search"; query: string }
  | { page: "article"; id: string; section?: string }
  | { page: "history"; id: string }
  | { page: "missing" };

export function parseRoute(hash: string): Route {
  const [path, parameters = ""] = hash.replace(/^#/, "").split("?");
  const values = new URLSearchParams(parameters);
  if (path === "" || path === "/") return { page: "search", query: values.get("q") ?? "" };
  const match = /^\/article\/([a-z0-9-]+)(\/history)?$/.exec(path);
  if (!match) return { page: "missing" };
  if (match[2]) return { page: "history", id: match[1] };
  const section = values.get("section");
  return section ? { page: "article", id: match[1], section } : { page: "article", id: match[1] };
}

export const searchLink = (query = ""): string => (query ? `#/?${new URLSearchParams({ q: query })}` : "#/");
export const articleLink = (id: string, section?: string): string =>
  `#/article/${id}${section ? `?${new URLSearchParams({ section })}` : ""}`;
export const historyLink = (id: string): string => `#/article/${id}/history`;

/** Keeps the query in the address without adding a history entry for every key press. */
export function replaceQuery(query: string): void {
  window.history.replaceState(null, "", searchLink(query));
  window.dispatchEvent(new Event("hashchange"));
}

const subscribe = (notify: () => void) => {
  window.addEventListener("hashchange", notify);
  return () => window.removeEventListener("hashchange", notify);
};

const readHash = () => window.location.hash;

export const useRoute = (): Route => parseRoute(useSyncExternalStore(subscribe, readHash));
