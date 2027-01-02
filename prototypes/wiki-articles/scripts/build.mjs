// Writes the built pages to dist/. Run it with "npm run build".
import { cpSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { build } from "vite";
import { buildSite } from "../.build/site.js";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const dist = join(root, "dist");
const start = performance.now();
const { pages, reports, searchFile } = buildSite();
// dist/ holds only files that this script makes.
rmSync(dist, { recursive: true, force: true });
for (const [path, html] of pages) {
  mkdirSync(join(dist, path), { recursive: true });
  writeFileSync(join(dist, path, "index.html"), html);
}
cpSync(join(root, "src", "styles.css"), join(dist, "styles.css"));
writeFileSync(join(dist, "pesquisa.json"), JSON.stringify(searchFile));
await build({
  root, configFile: false, logLevel: "warn",
  build: { outDir: "dist", emptyOutDir: false, lib: { entry: "src/search-page.ts", formats: ["es"], fileName: () => "pesquisa.js" } },
});
for (const r of reports) console.log(`${r.result}: ${r.check} ${r.record}: ${r.problem}`);
console.log(`${pages.size} pages built in ${Math.round(performance.now() - start)} ms.`);
