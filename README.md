# Hearts on the Edge — «Сердца на грани»

A virtual-tour promo site for the book **«Сердца на грани»** (Hearts on the Edge), publishing May 2027.
Visitors "walk" through the elite academy's locations (the Square, the Entrance Hall, the Football Field,
the Orangery, the Board of Honor, the Library), meet the book's characters, and can pre-order the book.

Live site (once deployed): `https://YuryKabernik.github.io/hearts-on-the-edge/`

> **Working with an AI agent?** Read the root `AGENTS.md` and `docs/SPEC.md` first — they hold the
> guardrails and structural contract and are kept short on purpose; this README won't repeat them.

## Tech stack

Plain HTML/CSS/JS — **no build step, no framework, no npm dependencies**. Every file under `public/` is
served as-is by GitHub Pages. This is a deliberate choice for long-term ease of maintenance.

```
public/                     <- GitHub Pages deployment root
  index.html                   Home: Площадь (The Square / Entrance)
  main-hall.html                Фойе (Main Hall)
  football-field.html           Футбольное поле (Football Field)
  orangerie.html                 Оранжерея (Orangery)
  board-of-honor.html            Доска почёта (Board of Honor) + character flip-cards
  library.html                   Библиотека (Library)
  assets/
    css/style.css              shared layout: header, full-bleed stage, floating sidebar,
                                location-switcher footer, meta footer, responsive rules
    js/i18n.js                 loads data/i18n/<lang>.json and fills [data-i18n] elements
    js/nav.js                  global "virtual tour" nav: menu drawer, clean view,
                                arrow-key / swipe cycling between locations
    js/flip-cards.js           Board of Honor flip cards + sidebar "Персонажи" tab, both
                                rendered from the locale JSON's `characters` array
    js/analytics.js            Umami loader (see "Analytics" below)
    img/locations/*.svg        full-bleed location backgrounds (placeholders, see below)
    img/thumbs/*.svg           small footer location-switcher thumbnails
    img/characters/*.svg       character portraits (placeholders)
  data/i18n/
    ru.json                    default locale — full Russian copy
    en.json                    English — UI chrome translated, long-form lore marked TODO
    de.json                    German — UI chrome translated, long-form lore marked TODO
scripts/
  generate-placeholder-images.py   regenerates the SVG placeholder artwork
  generate-pages.py                regenerates the 5 non-home HTML pages from a shared template
.github/workflows/deploy.yml  GitHub Actions: deploys public/ to GitHub Pages on push to main
```

## Running locally

No build step is required — just serve `public/` with any static file server, e.g.:

```bash
cd public && python3 -m http.server 8000
# open http://localhost:8000/
```

(Opening `index.html` directly via `file://` will NOT work, because `fetch()` of the locale JSON
requires an HTTP origin.)

## Editing content

All copy lives in `public/data/i18n/{ru,en,de}.json`, one file per language. Each file has:

- `common` — shared UI strings (header/footer buttons, labels).
- `pages.<page>.full` / `.short` — the location's full and short display names.
- `pages.<page>.sidebar` — the floating sidebar's "Локация" tab text (plain text, `\n\n` for a
  paragraph break).
- `pages.<page>.nav.*` — labels for the in-image story-link buttons on that page.
- `pages.<page>.characters` — an array of `{ id, name, role, quote, bio, image }`; rendered both in the
  sidebar's "Персонажи" tab (every page) and, on Board of Honor, as flip-cards in the main stage. Add or
  remove a character by editing this array only — no HTML changes needed.

**All current Russian lore/character text is clearly marked placeholder** (`[Заглушка текста]` /
`[Заглушка биографии]`) and should be replaced with real copy before launch. Location *names* (Площадь,
Фойе, Доска почёта, Библиотека, Поле, Оранжерея) are final, not placeholders. English and German UI
chrome is fully translated; the long-form lore/bio text in `en.json`/`de.json` is marked
`[EN translation TODO]` / `[DE Übersetzung ausstehend]` and needs real translation.

To add a 4th+ page, you'd need to: add an HTML file (copy an existing one and adjust IDs/links), add an
entry under `pages` in all three locale files, and add it to the `ORDER` array in
`assets/js/nav.js` plus a thumbnail/footer-nav button on every page.

## Replacing placeholder images

Location backgrounds, thumbnails, and character portraits are currently simple generated SVGs (see
`scripts/generate-placeholder-images.py`) so the site is visually complete without requiring any binary
assets. **Replace them with real photography before launch:**

1. Export final images at roughly 1920px wide (location backgrounds) and 400×500px (character
   portraits).
2. Convert to WebP with a JPEG fallback, e.g.:
   ```bash
   cwebp -q 80 location.jpg -o assets/img/locations/home.webp
   ```
3. Update the `<img>` tags (or switch to `<picture>` with `<source type="image/webp">` +
   a JPEG `<img>` fallback) in each HTML page and in `flip-cards.js`/`i18n.js`-rendered templates.
4. Keep footer thumbnails small (≈160×90, a few KB) since they load on every page.

## Localization

RU is the default and primary language; EN and DE are switchable via the header language buttons. The
choice is persisted in `localStorage` and re-applied via `fetch()` of the matching `data/i18n/<lang>.json`
file (no page reload). See "Editing content" above for how to update copy.

## Analytics (Umami)

`assets/js/analytics.js` is wired up but **intentionally inert until you fill in two TODOs**:

```js
const SCRIPT_URL = "https://REPLACE-WITH-YOUR-UMAMI-INSTANCE/script.js";
const WEBSITE_ID = "REPLACE-WITH-WEBSITE-ID";
```

Once the site is live, create a website entry in your Umami dashboard pointing at the deployed URL, copy
its tracking snippet's `src` and `data-website-id` into those two constants, and the script will start
loading. Umami's default configuration does not use cookies or collect personally identifiable
information, so **no cookie-consent banner is required** for EU/GDPR compliance under that default setup —
re-evaluate this if you later enable any identifying/cross-site tracking feature in Umami.

## Deployment

A GitHub Actions workflow (`.github/workflows/deploy.yml`) deploys `public/` to GitHub Pages on every push
to `main`. In the repository settings, set **Settings → Pages → Build and deployment → Source** to
**"GitHub Actions"** (one-time setup).

## Content & image rights

The site's code (HTML/CSS/JS, workflows, scripts) is MIT-licensed — see `LICENSE`. The book title,
character names, story text, and any real photography/artwork used to replace the placeholders are **not**
covered by that license; all rights to the book «Сердца на грани» and its content remain with the author.
