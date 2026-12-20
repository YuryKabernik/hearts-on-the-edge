# Site Spec — single source of truth

Canonical contract for structure, navigation, content schema and non-functional rules.
Every `AGENTS.md` in this repo references sections here instead of restating them.
Human-facing setup/editing instructions live in `../README.md`, not here.

## 1. Non-negotiables

- Static HTML/CSS/JS only. No build step, no framework, no npm/package manager, no server code.
- Deploy root is `public/`; it is served as-is by GitHub Pages.
- Code is MIT-licensed; book title, character names, story text and real artwork are not (see `../LICENSE`).

## 2. Page inventory & story-link graph

| Slug | File | Links to (story-link buttons) | Notes |
|---|---|---|---|
| `home` | `index.html` | main-hall, football-field, orangerie | entrance |
| `main-hall` | `main-hall.html` | board-of-honor, library, home | |
| `football-field` | `football-field.html` | home | dead end |
| `orangerie` | `orangerie.html` | home | dead end |
| `board-of-honor` | `board-of-honor.html` | main-hall | renders flip-cards from `characters[]` |
| `library` | `library.html` | main-hall | |

Changing an edge = editing the `story-link` `<a>` set on both the source and target page, and keeping
`scripts/generate-pages.py`'s `PAGES[*]["links"]` in sync for generated pages.

## 3. Quick-nav order

Independent of the graph above: `assets/js/nav.js`'s `ORDER` array defines the flat cycle used by
arrow-keys, swipe, and the footer "all locations" drawer. Must list all 6 slugs exactly once; order is
cosmetic (footer thumbnail sequence), not a navigation restriction.

## 4. Layout contract

- **Header**: lang switch (left) · book title, centered (`common.bookTitle`) · clean-view + preorder
  buttons (right). Fixed, not part of scroll.
- **Stage** (`<main class="stage">`): full-bleed location image, no page scroll. Contains the
  `story-links` nav and the `<aside class="sidebar">` nested inside it (not a sibling) — this keeps the
  sidebar's `position:absolute` relative to the stage, clear of header/footer. Board of Honor additionally
  contains `.flip-cards`.
- **Sidebar**: two tabs, "Локация" (plain text + `\n\n` paragraph breaks) and "Персонажи" (character list,
  empty-state via `common.noCharacters` when none). Capped `max-height`, internally scrollable; never
  bottom-anchored full height (would cover story-link buttons).
- **Footer**: `tour-footer` (location-switcher thumbnails, all 6 slugs) + `meta-footer` (social links,
  author/publisher/preview links, copyright).

## 5. Content data schema (`public/data/i18n/<lang>.json`)

```
common: { bookTitle, preorder, cleanView*, allLocations, closeMenu, tagline, locationsNavLabel,
          tabLocation, tabCharacters, langName, noCharacters, footer: {...} }
pages.<pageKey>: {
  full, short,         # display names, long and short form
  sidebar,             # "Локация" tab body text
  nav: { ... },        # story-link button labels for this page's outgoing links
  characters: [ { id, name, role, quote, bio, image } ]  # rendered in sidebar + Board of Honor flip-cards
}
```

`pageKey` values: `home`, `mainHall`, `footballField`, `orangerie`, `boardOfHonor`, `library` (camelCase;
note this differs from the kebab-case file/slug names in §2).

## 6. Localization

RU (`ru.json`) is canonical and default. EN/DE must mirror RU's full key set — same keys present in all
three files, no omissions. Untranslated long-form copy is marked with an explicit TODO token (see existing
`[EN translation TODO]` / `[DE Übersetzung ausstehend]`), never left blank or silently copied from RU.

## 7. Non-functional requirements

- Responsive layout via flexbox only (no CSS grid frameworks, no JS-driven layout).
- Body/stage scroll is locked; only the sidebar panel scrolls for long text.
- Images optimized for web delivery (WebP + fallback); see `../README.md` for the conversion pipeline.
- Analytics: Umami only, default (cookie-less) config — no consent banner required under that config.
