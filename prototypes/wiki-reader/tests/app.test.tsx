import { act, cleanup, fireEvent, render, screen, within } from "@testing-library/react";
import axe from "axe-core";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { App } from "../src/App";
import { bodySections, type Collection, currentRevision, factsOf, lacksSource, plainText } from "../src/model";
import { claimOf, content } from "./content";

const go = (hash: string) =>
  act(() => {
    window.history.replaceState(null, "", hash);
    window.dispatchEvent(new Event("hashchange"));
  });

const open = (hash: string, collection: Collection = content()) => {
  window.history.replaceState(null, "", hash);
  return render(<App collection={collection} />);
};

/** jsdom does not follow links to another hash in the same way as a browser. */
const follow = (link: HTMLElement) => go(link.getAttribute("href")!);

const ids = content().articles.map((article) => article.id);
const toggleOf = (name: string) => within(screen.getByRole("heading", { level: 2, name })).getByRole("button");

const pages = ["#/", "#/?q=zzz", "#/nowhere", ...ids.flatMap((id) => [`#/article/${id}`, `#/article/${id}/history`])];

beforeEach(() => {
  window.scrollTo = vi.fn() as unknown as typeof window.scrollTo;
  Element.prototype.scrollIntoView = vi.fn();
});
afterEach(cleanup);

describe("C1: from search to a source and back", () => {
  it("opens the source in place, closes it and returns to the same search", () => {
    open("#/");
    fireEvent.change(screen.getByRole("searchbox"), { target: { value: "ponte nova" } });
    expect(screen.getByRole("status").textContent).toBe("1 article found.");
    follow(screen.getByRole("link", { name: "Ponte de São Exemplo" }));

    expect(document.activeElement).toBe(screen.getByRole("heading", { level: 1, name: "Ponte de São Exemplo" }));
    const source = screen.getAllByRole("button", { name: "Source 1: Bridge Inspection Report 17" })[0];
    fireEvent.click(source);
    const panel = screen.getByRole("group", { name: "Source 1" });
    expect(source.getAttribute("aria-expanded")).toBe("true");
    expect(source.getAttribute("aria-controls")).toBe(panel.id);
    expect(panel.textContent).toContain("Section 1");
    expect(panel.textContent).toContain("30 September 2022");

    fireEvent.click(within(panel).getByRole("button", { name: "Close source" }));
    expect(screen.queryByRole("group", { name: "Source 1" })).toBeNull();
    expect(document.activeElement).toBe(source);

    follow(screen.getByRole("link", { name: "Back to search" }));
    expect((screen.getByRole("searchbox") as HTMLInputElement).value).toBe("ponte nova");
  });

  it("closes a source with the Escape key", () => {
    open(`#/article/${ids[3]}`);
    const source = screen.getAllByRole("button", { name: /^Source 1/ })[0];
    fireEvent.click(source);
    fireEvent.keyDown(screen.getByRole("button", { name: "Close source" }), { key: "Escape" });
    expect(screen.queryByRole("button", { name: "Close source" })).toBeNull();
    expect(document.activeElement).toBe(source);
  });

  it("has no link without a page behind it", () => {
    const links = new Set<string>();
    for (const page of pages) {
      const { container, unmount } = open(page);
      container.querySelectorAll("a[href]").forEach((link) => links.add(link.getAttribute("href")!));
      unmount();
    }
    links.delete("#main");
    expect(links.size).toBeGreaterThan(8);
    for (const link of links) {
      const { unmount } = open(link);
      expect(screen.getByRole("heading", { level: 1 }).textContent, link).not.toBe("Page not found");
      unmount();
    }
  });
});

describe("C2: every claim shows a source or says that it has none", () => {
  it.each(content().articles)("$title", (article) => {
    const { container } = open(`#/article/${article.id}`);
    const claims = currentRevision(article).claims;
    const text = (element: Element) => element.textContent!.replaceAll("\u00a0", " ");

    for (const claim of claims.filter((item) => item.section !== "facts" && !item.stop && !item.service && !item.census)) {
      const words = claim.state === "disputed" ? claim.positions.map((position) => position.text) : [plainText({ ...claim, when: undefined })];
      for (const wording of words) {
        // The smallest element that holds both the wording and its marks.
        const holder = [...container.querySelectorAll(".lead p > span, .body p > span, .body p, .body li")]
          .filter((element) => text(element).includes(wording))
          .at(-1)!;
        const marked = holder.querySelector(".citation") !== null;
        const warned = text(holder).includes("No source");
        expect(marked, wording).toBe(!warned);
      }
    }

    const facts = within(screen.getByRole("complementary", { name: "Key facts" }));
    for (const claim of factsOf(currentRevision(article))) {
      const row = facts.getByText(claim.fact!.label).parentElement!;
      const sourced = claim.state === "disputed" ? row.querySelector("a")?.textContent === "Disputed" : row.querySelector(".citation") !== null;
      expect(sourced, claim.fact!.label).toBe(true);
    }

    const unsourced = claims.filter(lacksSource).length;
    expect(screen.queryAllByText("No source")).toHaveLength(unsourced);
    expect(text(container.querySelector(".support")!)).toContain(`${claims.length - unsourced} of ${claims.length} statements have a source.`);
  });

  it("shows a shared source once for the exits, and separate sources when one exit differs", () => {
    const table = () => within(screen.getByRole("table"));
    const { unmount } = open("#/article/estrada-do-exemplo");
    expect(screen.getByText(/Source for every point/).querySelectorAll(".citation")).toHaveLength(1);
    expect(table().queryAllByRole("button")).toHaveLength(0);
    unmount();

    const collection = content();
    claimOf(collection, 0, 2, "x1").citations = [];
    open("#/article/estrada-do-exemplo", collection);
    expect(screen.queryByText(/Source for every point/)).toBeNull();
    expect(table().getAllByRole("button")).toHaveLength(7);
    expect(within(table().getByRole("row", { name: /Exit 1/ })).getByText("No source")).toBeTruthy();
  });
});

describe("article structure", () => {
  it("lists the exits in order, with the roads that they join", () => {
    open("#/article/estrada-do-exemplo");
    const rows = within(screen.getByRole("table")).getAllByRole("row").slice(1);
    expect(rows.map((row) => within(row).getByRole("rowheader").textContent)).toEqual([
      "Start", "Exit 1", "Services", "Toll", "Bridge", "Never opened", "Exit 2", "End",
    ]);
    expect(rows[1].textContent).toContain("EX 12");
  });

  it("shows the neighbouring stations, and the end of a line", () => {
    open("#/article/estacao-de-vila-amostra");
    const trains = within(screen.getByRole("region", { name: "Trains" }));
    expect(trains.getByText("Ponte Alta")).toBeTruthy();
    expect(trains.getByText("Monte Falso")).toBeTruthy();
    const lines = trains.getAllByRole("listitem");
    expect(within(lines[0]).getByText("Next station")).toBeTruthy();
    expect(within(lines[0]).queryByText("Trains end here")).toBeNull();
    // The last stop has no next station, so the page must not announce one.
    expect(within(lines[1]).queryByText("Next station")).toBeNull();
    expect(within(lines[1]).getByText("Trains end here")).toBeTruthy();
  });

  it("opens a section from the contents and moves focus to it", () => {
    for (const article of content().articles) {
      const { unmount } = open(`#/article/${article.id}`);
      for (const { title } of bodySections(article.kind)) {
        follow(within(screen.getByRole("navigation", { name: "On this page" })).getByRole("link", { name: title }));
        expect(document.activeElement).toBe(toggleOf(title));
      }
      unmount();
    }
  });

  it("opens the address of a section directly", () => {
    open("#/article/estrada-do-exemplo?section=exits");
    expect(document.activeElement).toBe(toggleOf("Exits"));
  });

  it("closes and opens every section from its heading", () => {
    for (const article of content().articles) {
      const { unmount } = open(`#/article/${article.id}`);
      const toggles = [...document.querySelectorAll<HTMLElement>(".toggle")];
      expect(toggles.length).toBeGreaterThan(3);
      for (const toggle of toggles) {
        const inside = document.getElementById(toggle.getAttribute("aria-controls")!)!;
        expect([toggle.getAttribute("aria-expanded"), inside.hidden]).toEqual(["true", false]);
        fireEvent.click(toggle);
        expect([toggle.getAttribute("aria-expanded"), inside.hidden]).toEqual(["false", true]);
        fireEvent.click(toggle);
        expect([toggle.getAttribute("aria-expanded"), inside.hidden]).toEqual(["true", false]);
      }
      unmount();
    }
  });

  it("opens a closed section when a link leads to it", () => {
    open("#/article/estrada-do-exemplo");
    fireEvent.click(toggleOf("Exits"));
    expect(screen.queryByRole("table")).toBeNull();
    follow(within(screen.getByRole("navigation", { name: "On this page" })).getByRole("link", { name: "Exits" }));
    expect(toggleOf("Exits").getAttribute("aria-expanded")).toBe("true");
    expect(screen.getByRole("table")).toBeTruthy();
    expect(document.activeElement).toBe(toggleOf("Exits"));
  });

  it("opens a closed section again when its address is already current", () => {
    open("#/article/barca-do-inventado?section=remains");
    const toggle = toggleOf("What remains today");
    for (const link of screen.getAllByRole("link", { name: "What remains today" })) {
      fireEvent.click(toggle);
      expect(toggle.getAttribute("aria-expanded")).toBe("false");
      fireEvent.click(link);
      expect(toggle.getAttribute("aria-expanded")).toBe("true");
    }
  });

  it("starts the next article with its sections open", () => {
    open("#/article/estrada-do-exemplo");
    fireEvent.click(toggleOf("History"));
    follow(within(screen.getByRole("region", { name: "Related articles" })).getByRole("link", { name: "Vila Amostra" }));
    expect(screen.getByRole("heading", { level: 1 }).textContent).toBe("Vila Amostra");
    expect(toggleOf("History").getAttribute("aria-expanded")).toBe("true");
  });

  it("searches from an article", () => {
    open("#/article/estrada-do-exemplo");
    fireEvent.change(screen.getByRole("searchbox", { name: "Search the Wiki" }), { target: { value: "VAM" } });
    fireEvent.submit(screen.getByRole("search"));
    go(window.location.hash);
    expect(screen.getByRole("status").textContent).toBe("1 article found.");
  });
});

describe("C10: pictures and the map", () => {
  it.each(content().articles)("$title says what it draws and who drew it", (article) => {
    open(`#/article/${article.id}`);
    const picture = screen.getByRole("img");
    expect(picture.getAttribute("aria-label")).toBe(`Drawing: ${article.picture.description}`);
    for (const drawing of [picture, screen.getByRole("group", { name: /^Drawn map/ })]) {
      const caption = drawing.closest("figure")!.querySelector("figcaption")!.textContent!;
      expect(caption).toMatch(/Draw(ing|n map)/);
      expect(caption).toContain("Claude Code, for this prototype");
      expect(caption).toContain("Licence: Apache-2.0");
    }
  });
});

describe("C11: the map", () => {
  it.each(content().articles)("marks $title and links to the other articles", (article) => {
    open(`#/article/${article.id}`);
    const map = screen.getByRole("group", { name: /^Drawn map/ });
    const key = screen.getByRole("list", { name: "Map key" });
    expect(within(key).getAllByRole("listitem").map((item) => item.textContent)).toEqual(["Road", "Railway", "River", "Former ferry"]);
    expect(map.querySelectorAll(".subject")).toHaveLength(1);
    expect(map.querySelectorAll(".current")).toHaveLength(1);
    const links = [...map.querySelectorAll("a")].map((link) => link.getAttribute("href"));
    expect(links.sort()).toEqual(ids.filter((id) => id !== article.id).map((id) => `#/article/${id}`).sort());
  });
});

describe("population", () => {
  it("lists the years in order and calculates each change", () => {
    open("#/article/vila-amostra");
    const rows = within(screen.getByRole("table")).getAllByRole("row").slice(1).map((row) => [...row.children].map((cell) => cell.textContent));
    expect(rows[0]).toEqual(["1900", "3,260", ""]);
    expect(rows[1]).toEqual(["1940", "7,915", "+142.8%"]);
    expect(rows.at(-1)).toEqual(["2021", "18,420", "−1.8%"]);
  });
});

describe("C3: history", () => {
  it("shows what changed and why", () => {
    open("#/article/estacao-de-vila-amostra/history");
    fireEvent.change(screen.getByLabelText("One version"), { target: { value: "1" } });
    fireEvent.change(screen.getByLabelText("Another version"), { target: { value: "2" } });
    expect(screen.getByRole("status").textContent).toBe("From version 1 to version 2: 1 change.");
    expect(screen.getByText(/^Version 2: Corrected the number of platforms/)).toBeTruthy();
    expect(document.querySelector("del")?.textContent).toContain("three");
    expect(document.querySelector("ins")?.textContent).toContain("two");
  });

  it("gives the same comparison in either order, and explains equal versions", () => {
    open("#/article/estacao-de-vila-amostra/history");
    fireEvent.change(screen.getByLabelText("One version"), { target: { value: "3" } });
    fireEvent.change(screen.getByLabelText("Another version"), { target: { value: "1" } });
    expect(screen.getByRole("status").textContent).toBe("From version 1 to version 3: 2 changes.");
    fireEvent.change(screen.getByLabelText("Another version"), { target: { value: "3" } });
    expect(screen.getByRole("status").textContent).toBe("Choose two different versions.");
  });

  it("says when a claim became disputed or was added without a source", () => {
    open("#/article/ponte-de-sao-exemplo/history");
    expect(screen.getByText("Now marked as disputed")).toBeTruthy();
    go("#/article/estrada-do-exemplo/history");
    expect(screen.getByText("Source: none")).toBeTruthy();
    expect(document.activeElement?.textContent).toBe("History of Estrada do Exemplo");
  });

  it("says when there is only one version", () => {
    open("#/article/barca-do-inventado/history");
    expect(screen.getByText(/only one version/)).toBeTruthy();
  });

  it("links a correction to its earlier wording", () => {
    open("#/article/estacao-de-vila-amostra");
    expect(screen.getByText(/Before: “The station has three platforms\.”/)).toBeTruthy();
  });
});

describe("C4: a disputed claim", () => {
  it("shows both positions, their sources and why neither is accepted", () => {
    open("#/article/ponte-de-sao-exemplo");
    const dispute = within(screen.getByRole("group", { name: "Disputed claim" }));
    const positions = dispute.getAllByRole("listitem").map((item) => item.textContent!.replaceAll("\u00a0", " "));
    expect(positions).toEqual(["It opened in 1931. 3", "It opened in May 1934. 4"]);
    expect(screen.getByRole("complementary").textContent).toContain("1931 or 1934 Disputed");
    expect(dispute.getAllByRole("button", { name: /^Source/ })).toHaveLength(2);
    expect(dispute.getByText(/may record the end of construction/)).toBeTruthy();
  });
});

describe("C5: nothing found", () => {
  it("explains the result and offers a way back", () => {
    open("#/?q=zzz");
    expect(screen.getByRole("status").textContent).toBe("Nothing found for “zzz”.");
    expect(screen.getByText(/Search looks at article names/)).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "Show all articles" }));
    expect(screen.getByRole("status").textContent).toBe("Showing all 5 articles.");
    expect(document.activeElement).toBe(screen.getByRole("searchbox"));
  });
});

describe.each(pages)("page %s", (page) => {
  it("C7: has no automated accessibility violation", async () => {
    const { container } = open(page);
    container.querySelectorAll<HTMLElement>(".citation").forEach((button) => fireEvent.click(button));
    document.documentElement.lang = "en";
    // jsdom has no layout, so contrast is measured in a real browser instead.
    const { violations } = await axe.run(document, { rules: { "color-contrast": { enabled: false } } });
    expect(violations.map((violation) => `${violation.id}: ${violation.nodes[0].html}`)).toEqual([]);
  });

  it("C9: says that it is experimental and made up", () => {
    open(page);
    const banner = within(screen.getByRole("banner"));
    expect(banner.getByText("Experimental prototype.")).toBeTruthy();
    expect(banner.getByText(/All content is made up/)).toBeTruthy();
    expect(document.title).toContain("made-up content");
  });
});

describe("broken content", () => {
  it("is reported and not shown", () => {
    const collection = content();
    collection.articles[0].related[0].articleId = "nowhere";
    open("#/", collection);
    expect(screen.getByRole("heading", { level: 1 }).textContent).toBe("Content problems");
    expect(screen.getByText(/links to missing article nowhere/)).toBeTruthy();
    expect(screen.queryByRole("searchbox")).toBeNull();
  });
});
