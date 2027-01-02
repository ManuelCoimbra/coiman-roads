import { showDate } from "./dates";
import { nameOf, type Claim, type Content, type Evidence, type ThingType } from "./model";

export const TYPE: Record<ThingType, string> = {
  road: "Estrada", bridge: "Ponte", tunnel: "Túnel", "railway-line": "Linha férrea",
  station: "Estação", settlement: "Povoação", "administrative-area": "Área administrativa",
};
export const STATE: Record<string, string> = {
  Operational: "Em serviço", "Temporarily closed": "Encerrado temporariamente", Closed: "Encerrado",
  Removed: "Removido", "Not opened": "Nunca abriu", Unknown: "Desconhecido",
};
const LEVEL: Record<string, string> = { Municipality: "Município", District: "Distrito", Parish: "Freguesia" };
export const EVIDENCE: Record<Evidence, [word: string, meaning: string]> = {
  Verified: ["Verificada", "Uma fonte com autoridade apoia esta afirmação, e uma pessoa confirmou-a."],
  Provisional: ["Provisória", "Uma fonte apoia esta afirmação, mas ainda falta confirmação."],
  Disputed: ["Disputada", "Fontes credíveis não concordam. Cada posição aparece com a sua fonte."],
  Unverified: ["Sem fonte", "Nenhuma fonte apoia esta afirmação neste momento."],
  Unknown: ["Desconhecido", "Não há informação suficiente para dar uma resposta."],
};
export const RIGHTS = { Confirmed: "Reutilização confirmada", "Cite only": "Só citação" };

export const number = (n: number) => n.toLocaleString("pt-PT");

/** The value of a claim in words. */
export function valueOf(c: Content, k: Claim): string {
  switch (k.kind) {
    case "name": case "code": return k.value;
    case "relation": return nameOf(c, k.target);
    case "row": return `${k.target ? nameOf(c, k.target) : k.words}, ${k.distance === "?" ? "distância desconhecida" : `${k.distance.toLocaleString("pt-PT", { minimumFractionDigits: 1 })} km`}`;
    case "fact":
      if (k.evidence === "Unknown") return "Desconhecido";
      if (k.field === "state") return STATE[k.value] ?? String(k.value);
      if (k.field === "level") return `${LEVEL[k.value]}${k.edition ? ` (limites da edição de ${k.edition})` : ""}`;
      return typeof k.value === "number" ? `${number(k.value)} ${k.unit}` : k.value;
  }
}

/** What a claim is about, such as "Extensão". */
export function labelOf(c: Content, k: Claim): string {
  switch (k.kind) {
    case "name": return "Nome";
    case "code": return "Código";
    case "row": return `${k.what}, na lista de ${nameOf(c, k.thing)}`;
    case "relation":
      return `${nameOf(c, k.thing)} ${{ "is in": "fica em", "is part of": "faz parte de", carries: "suporta", serves: "serve", replaces: "substituiu" }[k.relation]}`;
    case "fact":
      return {
        state: "Estado", length: "Extensão", area: "Área", population: `População, ${showDate(k.from)}`, populationChange: "Variação",
        platforms: "Plataformas", history: "História", crosses: "Atravessa", level: "Nível", manager: "Gestão",
      }[k.field];
  }
}
