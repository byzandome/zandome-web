/**
 * @filename: lint-staged.config.js
 * @type {import('lint-staged').Configuration}
 */
export default {
  // Run Oxlint on all staged files
  '**/*.{mjs,cjs,js,ts,astro,jsx,tsx}': (filenames) => {
    return `bun run lint:check:staged -- ${filenames.join(' ')}`;
  },
  // Run ESLint on staged Astro templates
  '**/*.astro': (filenames) => {
    return `bun run lint:astro:staged -- ${filenames.join(' ')}`;
  },
  // Run Oxfmt on all staged files
  '**/*.{mjs,cjs,js,ts,astro,jsx,tsx,json,yml,yaml}': (filenames) => {
    return `bun run format:check:staged -- ${filenames.join(' ')}`;
  },
};
