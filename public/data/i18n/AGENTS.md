# AGENTS.md — public/data/i18n/

Content schema: `../../docs/SPEC.md` §5. Localization rule: §6.

## Guardrails

- `ru.json` is canonical. Add or rename any key there first, then mirror the exact same key in `en.json`
  and `de.json` — never let the three files' key sets diverge.
- Never leave a translation blank or silently copy Russian text into `en.json`/`de.json`. Use the existing
  TODO token style (`[EN translation TODO]`, `[DE Übersetzung ausstehend]`) for anything not yet
  translated.
- UI chrome strings (`common.*`, `pages.*.nav.*`) must stay translated in all three files — only long-form
  lore/bio (`pages.*.sidebar`, `characters[].bio`, `.quote`) may carry TODO placeholders.
- Adding/removing a character is schema-only: edit the `characters` array; no HTML changes are needed (see
  `../../public/AGENTS.md` for when HTML *does* need touching, e.g. a new page).
- Keep valid JSON (no trailing commas, no comments) — these files are loaded via `fetch()` at runtime with
  no build-time validation.
