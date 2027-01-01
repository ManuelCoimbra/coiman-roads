import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

// Applied to the built page only, because the development server needs inline scripts.
// It stops the prototype from contacting any other computer.
const isolationPolicy = [
  "default-src 'none'",
  "script-src 'self'",
  "style-src 'self'",
  "img-src 'self' data:",
  "base-uri 'none'",
  "form-action 'none'",
].join("; ");

export default defineConfig({
  plugins: [
    react(),
    {
      name: "isolation-policy",
      apply: "build",
      transformIndexHtml: () => [
        {
          tag: "meta",
          attrs: { "http-equiv": "Content-Security-Policy", content: isolationPolicy },
          injectTo: "head-prepend",
        },
      ],
    },
  ],
  build: { modulePreload: { polyfill: false } },
  test: { environment: "jsdom", include: ["tests/**/*.test.{ts,tsx}"] },
});
