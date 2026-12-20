#!/usr/bin/env python3
"""One-off generator: builds the 5 remaining HTML pages (main-hall,
football-field, orangerie, board-of-honor, library) from a shared
template, keeping header/footer/sidebar chrome identical to index.html.
Run once; the resulting HTML files are then hand-edited as needed.
"""
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")

FOOTER_ORDER = ["home", "main-hall", "board-of-honor", "library", "football-field", "orangerie"]
I18N_KEYS = {
    "home": "pages.home", "main-hall": "pages.mainHall", "board-of-honor": "pages.boardOfHonor",
    "library": "pages.library", "football-field": "pages.footballField", "orangerie": "pages.orangerie",
}

HEAD = """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} — Сердца на грани</title>
<meta name="description" content="Виртуальная экскурсия по миру книги «Сердца на грани»." />
<link rel="stylesheet" href="assets/css/style.css" />
</head>
<body data-page="{page_slug}" data-i18n-page="{i18n_key}">

<header class="site-header">
  <div class="header-cluster header-left">
    <div class="lang-switch" role="group" aria-label="Язык / Language / Sprache">
      <button type="button" data-lang="ru" aria-current="true">RU</button>
      <button type="button" data-lang="en" aria-current="false">EN</button>
      <button type="button" data-lang="de" aria-current="false">DE</button>
    </div>
  </div>
  <div class="brand">
    <svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 33Q12 27 2 29V8Q13 7 20 13Q27 7 38 8V29Q28 27 20 33ZM20 13V33M6 4Q13 4 20 9Q27 4 34 4M7 14L15 17M7 19L15 22M33 14L25 17M33 19L25 22"/></svg>
    <span class="title-text" data-i18n="common.bookTitle">Сердца на грани</span>
  </div>
  <div class="header-cluster header-right">
    <button type="button" id="clean" class="btn-pill" aria-label="Показать фон целиком" data-i18n-attr="aria-label:common.cleanViewLabelShow">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9V3H9M15 3H21V9M21 15V21H15M9 21H3V15"/></svg>
      <span data-i18n="common.cleanViewShow">Смотреть целиком</span>
    </button>
    <!-- TODO: point to the real preorder / storefront URL once available -->
    <a id="preorder" class="btn-pill" href="#preorder" data-i18n="common.preorder">Предзаказ</a>
  </div>
</header>
"""

MAIN_SIMPLE = """<main class="stage">
  <img class="location-image" src="assets/img/locations/{img_slug}.svg" alt="" />
  <nav class="story-links" aria-label="Переходы">
{links}
  </nav>
{sidebar}</main>
"""

MAIN_BOARD = """<main class="stage">
  <img class="location-image" src="assets/img/locations/{img_slug}.svg" alt="" />
  <div class="flip-cards" data-flip-cards aria-label="Персонажи"></div>
  <nav class="story-links" aria-label="Переходы">
{links}
  </nav>
{sidebar}</main>
"""

# Nested inside <main class="stage"> (not a sibling of header/main/footer) so its
# position:absolute is relative to the stage box, not the whole viewport — this
# keeps it clear of the header above and the footer below.
SIDEBAR = """  <aside class="sidebar">
    <div class="sidebar-tabs" role="tablist">
      <button type="button" role="tab" id="tab-location" aria-controls="panel-location" aria-selected="true" data-i18n="common.tabLocation">Локация</button>
      <button type="button" role="tab" id="tab-characters" aria-controls="panel-characters" aria-selected="false" data-i18n="common.tabCharacters">Персонажи</button>
    </div>
    <div class="sidebar-panels">
      <div role="tabpanel" id="panel-location" aria-labelledby="tab-location">
        <p data-i18n="{i18n_page}.sidebar">Загрузка…</p>
      </div>
      <div role="tabpanel" id="panel-characters" aria-labelledby="tab-characters" hidden data-sidebar-characters></div>
    </div>
  </aside>
"""

FOOTER_TPL = """
<footer class="tour-footer">
  <section>
    <article>
      <span data-i18n="common.tagline">Прогулка по академии</span>
      <h1 aria-live="polite" data-i18n="{i18n_page}.full">{title}</h1>
    </article>
    <button type="button" id="action" aria-expanded="false" data-i18n="common.allLocations">Все локации</button>
  </section>
  <nav aria-label="Локации" data-i18n-attr="aria-label:common.locationsNavLabel">
{thumbs}
  </nav>
</footer>

<footer class="meta-footer">
  <div class="social-links">
    <span data-i18n="common.footer.socialHeading">Мы в соцсетях</span>
    <!-- TODO: replace with real social profile links -->
    <a href="#" data-i18n="common.footer.vk">ВКонтакте</a>
    <a href="#" data-i18n="common.footer.telegram">Telegram</a>
    <a href="#" data-i18n="common.footer.instagram">Instagram</a>
  </div>
  <div class="resource-links">
    <!-- TODO: replace with real author / publisher / preview links -->
    <a href="#" data-i18n="common.footer.author">Страница автора</a>
    <a href="#" data-i18n="common.footer.publisher">Издательство</a>
    <a href="#" data-i18n="common.footer.preview">Читать отрывок</a>
  </div>
  <p data-i18n="common.footer.copyright">© Сердца на грани.</p>
</footer>

<script src="assets/js/i18n.js" defer></script>
<script src="assets/js/nav.js" defer></script>
<script src="assets/js/flip-cards.js" defer></script>
<script src="assets/js/analytics.js" defer></script>
</body>
</html>
"""

I18N_SHORT_KEYS = {
    "home": "pages.home.short", "main-hall": "pages.mainHall.short", "board-of-honor": "pages.boardOfHonor.short",
    "library": "pages.library.short", "football-field": "pages.footballField.short", "orangerie": "pages.orangerie.short",
}
FALLBACK_SHORT = {
    "home": "Площадь", "main-hall": "Фойе", "board-of-honor": "Доска почёта",
    "library": "Библиотека", "football-field": "Поле", "orangerie": "Оранжерея",
}


def thumbs_markup(current_slug):
    rows = []
    for slug in FOOTER_ORDER:
        current = "true" if slug == current_slug else "false"
        file_slug = "index" if slug == "home" else slug
        rows.append(
            f'    <button type="button" aria-current="{current}">'
            f'<img src="assets/img/thumbs/{slug}.svg" alt="" />'
            f'<span data-i18n="{I18N_SHORT_KEYS[slug]}">{FALLBACK_SHORT[slug]}</span></button>'
        )
    return "\n".join(rows)


PAGES = [
    {
        "file": "main-hall.html", "page_slug": "main-hall", "i18n_page": "pages.mainHall", "i18n_key": "mainHall",
        "img_slug": "main-hall", "title": "Фойе", "footer_slug": "main-hall",
        "links": [
            '    <a class="story-link story-link--a" href="board-of-honor.html" data-i18n="pages.mainHall.nav.boardOfHonor">Доска почёта</a>',
            '    <a class="story-link story-link--b" href="library.html" data-i18n="pages.mainHall.nav.library">Библиотека</a>',
            '    <a class="story-link story-link--back" href="index.html" data-i18n="pages.mainHall.nav.back">Площадь</a>',
        ],
        "is_board": False,
    },
    {
        "file": "football-field.html", "page_slug": "football-field", "i18n_page": "pages.footballField", "i18n_key": "footballField",
        "img_slug": "football-field", "title": "Футбольное поле", "footer_slug": "football-field",
        "links": [
            '    <a class="story-link story-link--back" href="index.html" data-i18n="pages.footballField.nav.back">Площадь</a>',
        ],
        "is_board": False,
    },
    {
        "file": "orangerie.html", "page_slug": "orangerie", "i18n_page": "pages.orangerie", "i18n_key": "orangerie",
        "img_slug": "orangerie", "title": "Оранжерея", "footer_slug": "orangerie",
        "links": [
            '    <a class="story-link story-link--back" href="index.html" data-i18n="pages.orangerie.nav.back">Площадь</a>',
        ],
        "is_board": False,
    },
    {
        "file": "board-of-honor.html", "page_slug": "board-of-honor", "i18n_page": "pages.boardOfHonor", "i18n_key": "boardOfHonor",
        "img_slug": "board-of-honor", "title": "Доска почёта", "footer_slug": "board-of-honor",
        "links": [
            '    <a class="story-link story-link--back" href="main-hall.html" data-i18n="pages.boardOfHonor.nav.back">Фойе</a>',
        ],
        "is_board": True,
    },
    {
        "file": "library.html", "page_slug": "library", "i18n_page": "pages.library", "i18n_key": "library",
        "img_slug": "library", "title": "Библиотека", "footer_slug": "library",
        "links": [
            '    <a class="story-link story-link--back" href="main-hall.html" data-i18n="pages.library.nav.back">Фойе</a>',
        ],
        "is_board": False,
    },
]

for p in PAGES:
    head = HEAD.format(title=p["title"], page_slug=p["page_slug"], i18n_key=p["i18n_key"])
    main_tpl = MAIN_BOARD if p["is_board"] else MAIN_SIMPLE
    sidebar = SIDEBAR.format(i18n_page=p["i18n_page"])
    main = main_tpl.format(img_slug=p["img_slug"], links="\n".join(p["links"]), sidebar=sidebar)
    footer = FOOTER_TPL.format(i18n_page=p["i18n_page"], title=p["title"], thumbs=thumbs_markup(p["footer_slug"]))
    html = head + main + footer
    out_path = os.path.join(ROOT, p["file"])
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", out_path)
