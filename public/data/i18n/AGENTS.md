# AGENTS.md — public/data/i18n/

Content schema: `../../docs/SPEC.md` §5. The site is Russian-only; there is a single `ru.json`.

## Guardrails

- Only `ru.json` exists — do not reintroduce other language files or a language switcher without an
  explicit request; see `../../docs/SPEC.md` §6 for the current (single-language) rule.
- Adding/removing a character is schema-only: edit the `characters` array; no HTML changes are needed (see
  `../../public/AGENTS.md` for when HTML *does* need touching, e.g. a new page).
- Keep valid JSON (no trailing commas, no comments) — this file is loaded via `fetch()` at runtime with no
  build-time validation.
