# zandome-web

Miguel Mendoza's personal portfolio website, built with Astro and deployed to GitHub Pages at [zandome.dev](https://zandome.dev).

## Tech Stack

- **Framework:** [Astro](https://astro.build) (static output)
- **UI:** React, Tailwind CSS v4
- **Package Manager:** Bun
- **Build:** Docker (multi-stage)
- **Deploy:** GitHub Pages

## Getting Started

### Prerequisites

- [Bun](https://bun.sh) >= 1.2

### Setup

```sh
cp .env.example .env
# Fill in the values in .env
bun install
bun run start
```

### Environment Variables

| Variable                     | Description                    |
| :--------------------------- | :----------------------------- |
| `CLOUDFLARE_ANALYTICS_TOKEN` | Cloudflare Web Analytics token |

The release workflow uses the default `GITHUB_TOKEN`; no GitHub App or extra secrets are needed. The repository setting **Allow GitHub Actions to create and approve pull requests** (Settings → Actions → General) must be enabled.

## Commands

| Command                    | Action                                     |
| :------------------------- | :----------------------------------------- |
| `bun run start`            | Start local dev server at `localhost:4321` |
| `bun run build`            | Build production site to `./dist/`         |
| `bun run preview`          | Preview production build locally           |
| `bun run lint`             | Run Oxlint and ESLint (`.astro` templates) |
| `bun run format`           | Check formatting with Oxfmt                |
| `bun run changeset`        | Create a new changeset for release         |
| `bun run changeset status` | View pending changes and projected version |

## Project Structure

```text
/
├── public/
│   └── CNAME           # Custom domain for GitHub Pages
├── src/
│   ├── components/
│   ├── layouts/
│   └── pages/
│       ├── index.astro
│       ├── career.astro
│       └── 404.astro
├── Dockerfile
└── package.json
```

## Downloadable CV

`public/cv.pdf` is not built here. It is generated from the private job-search repository with `python tools/publish_cv.py`, which writes it into this folder. Do not edit it by hand. The `/career` page takes its content from this repository, so keep both in step.

## CI/CD

| Workflow      | Trigger        | Description                              |
| :------------ | :------------- | :--------------------------------------- |
| `ci.yml`      | Push / PR      | Lint, format check, typecheck, and build |
| `codeql.yml`  | Push / PR      | CodeQL code scanning                     |
| `release.yml` | Push to `main` | Open release PR; tag and GitHub Release  |
| `deploy.yml`  | Push to `main` | Docker build + deploy to GitHub Pages    |

The deploy workflow builds the site inside Docker, extracts the `dist/` folder, and publishes it to GitHub Pages.

## Releases

This project uses **Changesets** for structured releases. The release PR is opened by the workflow but must be **merged manually**; see [`.github/README.md`](./.github/README.md) for the complete release workflow and process.

### Required GitHub Secrets

| Secret                       | Description                    |
| :--------------------------- | :----------------------------- |
| `CLOUDFLARE_ANALYTICS_TOKEN` | Cloudflare Web Analytics token |
