# AGENTS.md — scripts/

One-off generators that produce committed, derived files. Not run automatically by CI.

## Guardrails

- `generate-pages.py` output (the 5 non-home HTML pages) is derived — never hand-edit those files'
  generated chrome directly; edit this script's templates instead and rerun it, then diff before
  committing (see `../public/AGENTS.md`).
- `generate-placeholder-images.py` output exists only so the site works without real media; it is meant to
  be fully replaced by real photography before launch (see `../README.md` "Replacing placeholder images").
  Don't spend effort improving the placeholder art itself.
- Both scripts are plain `python3`, no dependencies — keep it that way; don't introduce a requirements file
  or package manager for a one-off generator.
