#!/usr/bin/env python3
"""
Generates lightweight placeholder SVG artwork for locations, their footer
thumbnails, and character portraits.

These are intentionally simple (gradient + label) stand-ins so the site is
visually complete and functional out of the box. Replace them with real,
optimized photography (WebP + JPEG fallback via <picture>) before launch --
see README.md "Replacing placeholder images" for the recommended pipeline.
"""
import os

ROOT = os.path.join(os.path.dirname(__file__), "..", "public", "assets", "img")

LOCATIONS = [
    # slug, full name, short name, gradient colors, accent shape color
    ("home", "Площадь перед академией", "Площадь", "#2b1f3d", "#ffb26b", "#ffd9a0"),
    ("main-hall", "Фойе", "Фойе", "#3a2616", "#e7b464", "#f6dca0"),
    ("board-of-honor", "Доска почёта", "Доска почёта", "#3b0f16", "#c23b4b", "#f0a7b0"),
    ("library", "Библиотека", "Библиотека", "#152318", "#4f8f67", "#a9d8b8"),
    ("football-field", "Футбольное поле", "Поле", "#0f2a1e", "#3f9d5c", "#bdeccb"),
    ("orangerie", "Оранжерея", "Оранжерея", "#132b1f", "#59b37d", "#d5f2df"),
]

CHARACTERS = [
    # id, name, initials, accent color
    ("alisa-starova", "Алиса Старова", "АС", "#c23b4b"),
    ("mark-snezhin", "Марк Снежин", "МС", "#3f6fa3"),
    ("victoria-dorn", "Виктория Дорн", "ВД", "#8a5fc2"),
    ("edward-grossman", "Эдвард Гроссман", "ЭГ", "#b98a2e"),
    ("timofey-volkov", "Тимофей Волков", "ТВ", "#3f9d5c"),
    ("irene-lefevre", "Ирен Лефевр", "ИЛ", "#4f8f67"),
]

LOCATION_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-label="{full}">
  <defs>
    <linearGradient id="g-{slug}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#g-{slug})"/>
  <g opacity="0.35" stroke="{c3}" stroke-width="2" fill="none">
    <circle cx="200" cy="200" r="140"/>
    <circle cx="1400" cy="700" r="220"/>
    <path d="M0 650 Q 400 550 800 650 T 1600 650" />
    <path d="M0 250 Q 400 350 800 250 T 1600 250" />
  </g>
  <text x="800" y="430" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="86" fill="{c3}" opacity="0.95">{full}</text>
  <text x="800" y="500" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="30" fill="{c2}" opacity="0.85">Сердца на грани · заглушка изображения</text>
</svg>"""

THUMB_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 90" role="img" aria-label="{short}">
  <defs>
    <linearGradient id="tg-{slug}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="100%" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect width="160" height="90" fill="url(#tg-{slug})"/>
  <text x="80" y="50" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="16" fill="{c3}">{short}</text>
</svg>"""

CHARACTER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500" role="img" aria-label="{name}">
  <defs>
    <linearGradient id="cg-{id}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#15121a"/>
    </linearGradient>
  </defs>
  <rect width="400" height="500" fill="url(#cg-{id})"/>
  <circle cx="200" cy="190" r="110" fill="none" stroke="#f3e9dc" stroke-width="3" opacity="0.8"/>
  <text x="200" y="215" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="92" fill="#f3e9dc">{initials}</text>
  <text x="200" y="430" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="34" fill="#f3e9dc">{name}</text>
  <text x="200" y="465" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif"
        font-size="18" fill="#cbb" opacity="0.8">заглушка портрета</text>
</svg>"""

os.makedirs(os.path.join(ROOT, "locations"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "thumbs"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "characters"), exist_ok=True)

for slug, full, short, c1, c2, c3 in LOCATIONS:
    with open(os.path.join(ROOT, "locations", f"{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(LOCATION_SVG.format(slug=slug, full=full, c1=c1, c2=c2, c3=c3))
    with open(os.path.join(ROOT, "thumbs", f"{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(THUMB_SVG.format(slug=slug, short=short, c1=c1, c2=c2, c3=c3))

for cid, name, initials, color in CHARACTERS:
    with open(os.path.join(ROOT, "characters", f"{cid}.svg"), "w", encoding="utf-8") as f:
        f.write(CHARACTER_SVG.format(id=cid, name=name, initials=initials, color=color))

print("Generated", len(LOCATIONS), "location images,", len(LOCATIONS), "thumbnails, and",
      len(CHARACTERS), "character portraits.")
