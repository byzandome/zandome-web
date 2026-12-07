import react from '@astrojs/react';
import sitemap from '@astrojs/sitemap';
import playformCompress from '@playform/compress';
import tailwindcss from '@tailwindcss/vite';
import icon from 'astro-icon';
import { defineConfig } from 'astro/config';
// https://astro.build/config
export default defineConfig({
  site: 'https://zandome.dev',
  integrations: [react({ compiler: true }), sitemap(), playformCompress(), icon()],
  vite: {
    plugins: [tailwindcss()],
  },
  output: 'static',
  i18n: {
    defaultLocale: 'en',
    locales: ['en', 'es'],
    prefixDefaultLocale: false,
  },
  redirects: {
    '/cv': {
      status: 301,
      destination: '/career',
    },
    '/curriculum': {
      status: 302,
      destination: '/career',
    },
    '/cover-letter-es': {
      status: 301,
      destination: '/es/cover-letter',
    },
  },
});
