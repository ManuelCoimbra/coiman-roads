// Measures the search with 20, 2,000 and 10,000 generated things (H6 and H7). Run "npm run build" first.
// It writes the generated files to dist/medir/, so that a browser can measure them too.
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { gzipSync } from "node:zlib";
import { prepare, search } from "../src/search.ts";

const out = join(dirname(fileURLToPath(import.meta.url)), "..", "dist", "medir");
const TYPES = ["estrada", "ponte", "túnel", "linha férrea", "estação", "povoação", "freguesia"];
const FIRST = ["Moinho", "Fonte", "Ribeira", "Serra", "Monte", "Vale", "Alto", "Campo", "Quinta", "Casal", "Foz", "Barragem", "Farol", "Lugar", "Pinhal", "Praia"];
const LAST = ["Exemplo", "Amostra", "Modelo", "Ensaio", "Prova", "Invenção", "Engano", "Fantasia", "Imaginação", "Hipótese", "Ficção", "Esboço"];
const EXTRA = ["", " de Cima", " de Baixo", " Velha", " Nova", " do Norte", " do Sul"];

// A fixed sequence of numbers, so that every run has the same names and searches.
function sequence(seed) {
  return (n) => { seed = (seed * 1103515245 + 12345) % 2147483648; return Math.floor((seed / 2147483648) * n); };
}
const capital = (t) => t[0].toLocaleUpperCase("pt") + t.slice(1);

function things(count) {
  const next = sequence(7);
  const pick = (list) => list[next(list.length)];
  return Array.from({ length: count }, (_, i) => {
    const t = pick(TYPES);
    const names = () => `${capital(t)} de ${pick(FIRST)} ${pick(LAST)}${pick(EXTRA)}`;
    const n = [[names()]];
    if (next(3) === 0) n.push([names(), "b"]);
    if (next(4) === 0) n.push([`EX ${i}`, "c"]);
    return { id: `x${i}`, n, t, p: `${pick(FIRST)} ${pick(LAST)}`, ...(next(5) === 0 ? { s: "encerrado" } : {}), ...(next(3) === 0 ? { a: 1 } : {}) };
  });
}

/** Whole names, parts, codes, type and place, typing mistakes and searches without a result. */
function searchesFor(entries, count = 600) {
  const next = sequence(11);
  return Array.from({ length: count }, (_, i) => {
    const e = entries[next(entries.length)];
    const name = e.n[next(e.n.length)][0];
    const words = name.split(" ");
    switch (i % 6) {
      case 0: return name;
      case 1: return words.at(-1).slice(0, 3);
      case 2: return `EX${next(entries.length)}`;
      case 3: return `${e.t} ${e.p}`;
      case 4: return name.replace(/(\p{L})(\p{L})(?=\p{L}{2}(\s|$))/u, "$2$1");
      default: return `${words[0]} inexistente qualquer`;
    }
  });
}
const at = (sorted, share) => sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * share))].toFixed(2);

mkdirSync(out, { recursive: true });
for (const count of [20, 2000, 10000]) {
  const entries = things(count);
  const text = JSON.stringify(entries);
  const list = searchesFor(entries);
  writeFileSync(join(out, `${count}.json`), JSON.stringify({ entries, searches: list }));
  const begin = performance.now();
  const index = prepare(JSON.parse(text));
  const ready = performance.now() - begin;
  for (const s of list.slice(0, 50)) search(index, s);
  const kinds = {};
  const times = list.map((s) => {
    const t = performance.now();
    const answer = search(index, s);
    const spent = performance.now() - t;
    kinds[answer.kind] = (kinds[answer.kind] ?? 0) + 1;
    return spent;
  }).sort((a, b) => a - b);
  console.log(`${count} things: file ${(text.length / 1000).toFixed(0)} thousand characters, ${Buffer.byteLength(text)} bytes, ${gzipSync(text).length} compressed. `
    + `Ready in ${ready.toFixed(0)} ms. Search: half under ${at(times, 0.5)} ms, 95% under ${at(times, 0.95)} ms, longest ${at(times, 1)} ms. ${JSON.stringify(kinds)}`);
}
