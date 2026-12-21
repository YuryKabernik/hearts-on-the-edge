# AGENTS.md — repo-wide guardrails

Promo site for the book «Сердца на грани». Read `docs/SPEC.md` for the structural/content contract and
`README.md` for human setup/editing instructions before changing anything here. Do not duplicate either
file's content in commits, comments, or other `AGENTS.md` files — reference them.

## Hard constraints

- No build step, framework, bundler, or package manager. Plain HTML/CSS/JS served as-is from `public/`.
- Do not change the GitHub Pages deploy root away from `public/` without updating `docs/SPEC.md` §1 first.
- Never commit real Umami credentials, API tokens, or secrets.
- Book content (title, character names, story text, real artwork) is rights-reserved, not MIT — don't
  relicense or redistribute it outside this repo's stated terms (see `LICENSE`).

## Directory map

| Path | Purpose | Guardrails |
|---|---|---|
| `public/` | deployed site (HTML, CSS, JS, images, i18n data) | `public/AGENTS.md` |
| `public/data/i18n/` | Russian site copy | `public/data/i18n/AGENTS.md` |
| `scripts/` | generators for derived files | `scripts/AGENTS.md` |
| `.github/workflows/` | CI deploy | `.github/workflows/AGENTS.md` |
| `docs/` | spec-driven contract (`SPEC.md`) | read-only reference, update only when the contract itself changes |

## Working rules

- Before structural or content changes, check `docs/SPEC.md` for the relevant section; update it in the
  same change if the contract itself is changing (not just an instance of it).
- Verify changes by serving `public/` locally (`python3 -m http.server`, see `README.md`) — `file://` does
  not work because locale JSON is loaded via `fetch()`.
- Keep edits minimal and scoped; this is a small static site, not a framework app.
