# zandome-web

## 1.9.2

### Patch Changes

- [`ca015fb`](https://github.com/byzandome/zandome-web/commit/ca015fb770928df90ec43c5ef3e3d5e64fcf4f67) Thanks [@byzandome](https://github.com/byzandome)! - Add security.txt with the contact for vulnerability reports.

## 1.9.1

### Patch Changes

- [#36](https://github.com/byzandome/zandome-web/pull/36) [`e381547`](https://github.com/byzandome/zandome-web/commit/e381547ec30449f6b8fbfc35ffe8f08fa429d316) Thanks [@byzandome](https://github.com/byzandome)! - The home page content enters in sequence on first load, along with the name.

- [#36](https://github.com/byzandome/zandome-web/pull/36) [`e381547`](https://github.com/byzandome/zandome-web/commit/e381547ec30449f6b8fbfc35ffe8f08fa429d316) Thanks [@byzandome](https://github.com/byzandome)! - Preload the fonts so the header does not move while the page loads.

## 1.9.0

### Minor Changes

- [#34](https://github.com/byzandome/zandome-web/pull/34) [`2f957eb`](https://github.com/byzandome/zandome-web/commit/2f957ebd919daafa69fafed9c9ac866c2fe33a48) Thanks [@byzandome](https://github.com/byzandome)! - Easter egg: the footer anagram strip spells MENDOZA on hover and moves its modules until they read ZANDOME.

- [#34](https://github.com/byzandome/zandome-web/pull/34) [`2f957eb`](https://github.com/byzandome/zandome-web/commit/2f957ebd919daafa69fafed9c9ac866c2fe33a48) Thanks [@byzandome](https://github.com/byzandome)! - The name on the home page is drawn as lines and then filled on first load.

## 1.8.0

### Minor Changes

- [#32](https://github.com/byzandome/zandome-web/pull/32) [`24a50db`](https://github.com/byzandome/zandome-web/commit/24a50db4c6e32b25329a8ad82b588c96af196ab5) Thanks [@byzandome](https://github.com/byzandome)! - Show Space, the first personal project, on the Projects page.

## 1.7.0

### Minor Changes

- [`e84a79f`](https://github.com/byzandome/zandome-web/commit/e84a79fae82b7c1bcfb6341f6f659fe8acc09f53) Thanks [@byzandome](https://github.com/byzandome)! - Rewrite the Career page around measured impact, AI engineering, goals and recommendations.

- [`e84a79f`](https://github.com/byzandome/zandome-web/commit/e84a79fae82b7c1bcfb6341f6f659fe8acc09f53) Thanks [@byzandome](https://github.com/byzandome)! - Rename the CV page to Career (`/career`); `/cv` redirects to it.

- [`187a2ec`](https://github.com/byzandome/zandome-web/commit/187a2ecb0614b46d179f018173980af645b2a6c7) Thanks [@byzandome](https://github.com/byzandome)! - Redesign the certificates page: highlighted courses first, search and category filters, and full course names.

- [`e84a79f`](https://github.com/byzandome/zandome-web/commit/e84a79fae82b7c1bcfb6341f6f659fe8acc09f53) Thanks [@byzandome](https://github.com/byzandome)! - Redesign the CV page for recruiters and serve a static CV PDF, removing Puppeteer from the build.

### Patch Changes

- [`3c9d5dd`](https://github.com/byzandome/zandome-web/commit/3c9d5dd817c8dac4e3735e1d6a59b275c7721a6b) Thanks [@byzandome](https://github.com/byzandome)! - Update the Open Graph images with the current role and use each page title in social cards.

- [`91b0e1f`](https://github.com/byzandome/zandome-web/commit/91b0e1fae015f6eb9fc61b5e2fa4415e91faec33) Thanks [@byzandome](https://github.com/byzandome)! - Show an empty state on the Projects page until the personal projects are ready.

- [`91b0e1f`](https://github.com/byzandome/zandome-web/commit/91b0e1fae015f6eb9fc61b5e2fa4415e91faec33) Thanks [@byzandome](https://github.com/byzandome)! - Update the home, projects and cover letter copy to match the Career page.

## 1.6.1

### Patch Changes

- [#27](https://github.com/byzandome/zandome-web/pull/27) [`ae434b7`](https://github.com/byzandome/zandome-web/commit/ae434b73ceb197d6c6e5b02fd406a034bd4fd55e) Thanks [@byzandome](https://github.com/byzandome)! - Replace Prettier with Oxfmt and move linting to Oxlint, keeping ESLint only for `.astro` templates.

## 1.6.0

### Minor Changes

- [#28](https://github.com/byzandome/zandome-web/pull/28) [`f8786a1`](https://github.com/byzandome/zandome-web/commit/f8786a10fe33fe222e1c84a5f865015eca01d0f4) Thanks [@byzandome](https://github.com/byzandome)! - Redesign the site with the Zandome design system (brand colours, Poppins, light and dark themes, new navigation, favicons and per-page social images), render the CV PDF in upright Poppins, refine the logo and profile photo animations, and fix the social image, canonical URLs, Spanish page language and buttons nested in links.

  Replace Google Analytics with Cloudflare Web Analytics, which uses no cookies, and remove the cookie consent banner.

## 1.5.2

### Patch Changes

- [#24](https://github.com/byzandome/zandome-web/pull/24) [`5764da4`](https://github.com/byzandome/zandome-web/commit/5764da47ddd9bb83990439388d4a70995ae90f9b) Thanks [@byzandome](https://github.com/byzandome)! - Use the default GITHUB_TOKEN in the release workflow instead of a GitHub App token.

## 1.5.1

### Patch Changes

- [#18](https://github.com/byzandome/zandome-web/pull/18) [`4ece8a9`](https://github.com/byzandome/zandome-web/commit/4ece8a9b9622ee5601cecfa064078b390caa7182) Thanks [@byzandome](https://github.com/byzandome)! - Fix dependency vulnerabilities: bump astro to 7.4.7 and add overrides for sharp, svgo and deepmerge-ts.

## 1.5.0

### Minor Changes

- [#13](https://github.com/byzandome/zandome-web/pull/13) [`c4cb45d`](https://github.com/byzandome/zandome-web/commit/c4cb45d5e6dd55975acf4515100f3b7cf238fba2) Thanks [@byzandome](https://github.com/byzandome)! - Update dependencies (Astro 7, @astrojs/react 7, ESLint 10, Puppeteer 25, Lucide 1.x, Bun 1.4), bump GitHub Actions versions and enable React Compiler.

### Patch Changes

- [#13](https://github.com/byzandome/zandome-web/pull/13) [`c4cb45d`](https://github.com/byzandome/zandome-web/commit/c4cb45d5e6dd55975acf4515100f3b7cf238fba2) Thanks [@byzandome](https://github.com/byzandome)! - Use TypeScript 6 (via `@typescript/typescript6`) for tooling, fix `tsconfig` for TS 7 compatibility and add a type-check step to CI.

## 1.4.0

### Minor Changes

- [#10](https://github.com/byzandome/zandome-web/pull/10) [`48244b5`](https://github.com/byzandome/zandome-web/commit/48244b5fc771a121ff9779b6623b9e4e01bf4106) Thanks [@byzandome](https://github.com/byzandome)! - Add Changesets workflow for automated releases and improve security

  ## Features
  - **Changesets integration**: Developers now use `bun run changeset` to document changes before creating PRs
  - **Automated versioning**: Version bumps are handled automatically based on change types (patch/minor/major)
  - **CHANGELOG generation**: Changelog is auto-generated from changesets using GitHub links
  - **Git tags & releases**: Version PRs automatically create `vX.Y.Z` tags and GitHub Releases
  - **Security improvements**: Explicit workflow permissions following least-privilege principle
  - **Better documentation**: Comprehensive guides in `.github/README.md` and `SECURITY.md`

  ## Changes
  - Added `@changesets/cli` and `@changesets/changelog-github` dependencies
  - Created `.changeset/config.json` with Changesets configuration
  - Added `.changeset/README.md` with Spanish usage guide
  - Added `.github/workflows/release.yml` for automated release management
  - Updated `.github/workflows/ci.yml` with:
    - Changeset status check (non-blocking warning)
    - Explicit permissions following least-privilege principle
  - Updated `package.json`:
    - Added `changeset`, `version`, and `release` scripts
    - Updated `packageManager` to bun@1.3.4
    - Removed obsolete `release` configuration block
  - Removed obsolete `.husky/post-checkout` hook
  - Created `SECURITY.md` with comprehensive security policy
  - Updated `README.md` with changesets commands and release section
  - Updated `.github/README.md` with complete new release workflow documentation

  ## Migration

  Existing release process is replaced with Changesets. See `.github/README.md` for the new workflow.
