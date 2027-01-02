// The only script of the site. It runs on the search page, and sends and stores nothing.
import { MAX_LENGTH, MAX_RESULTS, prepare, search, type Answer, type Entry, type Hit } from "./search";

/** Results appear after this pause in typing, so that a screen reader is not interrupted at each letter. */
export const PAUSE = 250;

const make = (tag: string, text = "", props: Record<string, string> = {}) => {
  const node = document.createElement(tag);
  node.textContent = text;
  for (const [key, value] of Object.entries(props)) node.setAttribute(key, value);
  return node;
};

function message(a: Answer): string {
  switch (a.kind) {
    case "empty": return "Escreva um nome, um nome antigo ou um código.";
    case "unclear": return "Escreva pelo menos duas letras ou algarismos de um nome. Palavras como \"de\" não contam.";
    case "long": return `A pesquisa é demasiado longa. Use no máximo ${MAX_LENGTH} letras, por exemplo só o nome.`;
    case "none": return "Nenhum resultado. Experimente só uma parte do nome, ou veja todos os nomes.";
    case "results": return a.total === 1 ? "1 resultado." : a.total > MAX_RESULTS
      ? `${a.total} resultados. Aparecem os primeiros ${MAX_RESULTS}. Escreva mais palavras para encontrar menos.` : `${a.total} resultados.`;
  }
}

function line({ entry: e, matched }: Hit): HTMLElement {
  const item = make("li");
  const name = e.n[0]![0];
  item.append(e.a ? make("a", name, { href: `/artigo/${e.id}/` }) : make("strong", name), `, ${e.t}${e.p ? `, em ${e.p}` : ""}.`);
  const more = [matched && `${matched}.`, e.s && `Estado: ${e.s}.`, !e.a && "Ainda não tem artigo."].filter(Boolean).join(" ");
  if (more) item.append(" ", make("span", more, { class: "more" }));
  return item;
}

export async function start(load: () => Promise<Entry[]>) {
  const get = (id: string) => document.getElementById(id)!;
  const [form, input, status, results] = [get("pesquisa") as HTMLFormElement, get("procurar") as HTMLInputElement, get("estado"), get("resultados")];
  let index: ReturnType<typeof prepare>;
  try {
    index = prepare(await load());
  } catch {
    get("sem-pesquisa").textContent = "A pesquisa não abriu. Carregue a página outra vez, ou use a lista de todos os nomes, em baixo.";
    return;
  }
  get("sem-pesquisa").remove();
  form.hidden = false;

  const show = () => {
    const answer = search(index, input.value);
    status.textContent = message(answer);
    const list = make("ul", "", { class: "results", "aria-label": "Resultados" });
    if (answer.kind === "results") list.append(...answer.hits.map(line));
    const suggestions = answer.kind === "none" ? answer.suggestions : [];
    if (suggestions.length) status.textContent = `Nenhum resultado. Será que procura: ${suggestions.join(", ")}?`;
    const help = make("p", "", { class: "suggestions" });
    for (const s of suggestions) {
      const button = make("button", `Pesquisar ${s}`, { type: "button" });
      button.addEventListener("click", () => { input.value = s; input.focus(); show(); });
      help.append(button, " ");
    }
    results.replaceChildren(...(answer.kind === "results" ? [list] : suggestions.length ? [help] : []));
  };
  let timer: ReturnType<typeof setTimeout> | undefined;
  input.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(show, PAUSE); });
  form.addEventListener("submit", (event) => { event.preventDefault(); clearTimeout(timer); show(); });
  // The browser can keep the text of the box when a reader comes back to this page.
  if (input.value) show();
}

if (document.getElementById("pesquisa")) {
  void start(async () => {
    const answer = await fetch("/pesquisa.json");
    if (!answer.ok) throw new Error(String(answer.status));
    return answer.json() as Promise<Entry[]>;
  });
}
