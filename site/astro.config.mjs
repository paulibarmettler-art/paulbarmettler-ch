import { defineConfig } from 'astro/config';

// Static output. dist/<route>/index.html — served by FastAPI StaticFiles(html=True).
export default defineConfig({
  site: 'https://paulbarmettler.ch',
  output: 'static',
  build: { format: 'directory' },
  trailingSlash: 'ignore',
});
