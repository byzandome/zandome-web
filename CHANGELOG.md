# zandome-web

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
