import astro from 'eslint-plugin-astro';
import { defineConfig, globalIgnores } from 'eslint/config';
import ts from 'typescript-eslint';

// ESLint only covers `.astro` templates: Oxlint (.oxlintrc.json) lints everything else,
// including `.astro` frontmatter and scripts, but cannot read the markup yet
// (so unused imports and variables in `.astro` are checked here too).
export default defineConfig(
  globalIgnores(['.worktrees/**']),
  astro.configs['recommended'],
  astro.configs['jsx-a11y-recommended'],
  {
    files: ['**/*.astro'],
    plugins: { '@typescript-eslint': ts.plugin },
    rules: {
      // Oxlint skips unused bindings in `.astro` files because it cannot see their template usage
      '@typescript-eslint/no-unused-vars': [
        'error',
        { vars: 'all', varsIgnorePattern: '^_', args: 'after-used', argsIgnorePattern: '^_' },
      ],
    },
    languageOptions: {
      parserOptions: {
        parser: ts.parser,
        tsconfigRootDir: import.meta.dirname,
      },
    },
  },
);
