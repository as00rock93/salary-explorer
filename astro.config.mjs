// @ts-check
import { defineConfig } from "astro/config";

// Static site (SSG). No SSR adapter needed for the validation phase —
// every salary page is generated at build time from src/data/salaries.json.
// When you buy the domain, set `site` so sitemaps/canonicals are correct.
export default defineConfig({
  site: "https://example.com", // TODO: replace with your real domain
  trailingSlash: "ignore",
  build: {
    format: "directory",
  },
});
