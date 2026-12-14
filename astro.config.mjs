// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';

const excludedPaths = new Set([
  'https://iptvnordic.club/404/',
  'https://iptvnordic.club/404.html',
  'https://iptvnordic.club/privacy/',
  'https://iptvnordic.club/terms/',
  'https://iptvnordic.club/dmca/',
  'https://iptvnordic.club/disclaimer/',
]);

// https://astro.build/config
export default defineConfig({
  site: 'https://iptvnordic.club',
  output: 'static',
  trailingSlash: 'always',
  integrations: [
    sitemap({
      filter: (page) => !excludedPaths.has(page),
    }),
  ],
  vite: {
    plugins: [tailwindcss()],
  },
});
