import { existsSync } from "node:fs";
import react from "@vitejs/plugin-react";
import type { Plugin } from "vite";
import { defineConfig } from "vitest/config";

/** Sends "/pesquisa" to "/pesquisa/", so an address typed without the last "/" works in the preview. */
const addLastSlash: Plugin = {
  name: "add-last-slash",
  configurePreviewServer(server) {
    server.middlewares.use((request, response, next) => {
      const [path = "", query] = (request.url ?? "").split("?");
      if (!/^(\/[a-z0-9-]+)+$/.test(path) || !existsSync(new URL(`./dist${path}/index.html`, import.meta.url))) return next();
      response.writeHead(302, { Location: `${path}/${query === undefined ? "" : `?${query}`}` }).end();
    });
  },
};

export default defineConfig({
  // Each page is a complete file, so a missing page is a real "not found".
  appType: "mpa",
  plugins: [react(), addLastSlash],
  test: { environment: "jsdom", css: true, include: ["tests/**/*.test.{ts,tsx}"] },
});
