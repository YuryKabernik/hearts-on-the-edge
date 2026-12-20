/**
 * i18n.js — loads the active locale JSON and renders text into elements
 * carrying [data-i18n] attributes. Exposes window.HOTE.i18n for other
 * modules (nav.js, flip-cards.js) to read the already-fetched dictionary.
 *
 * Supported attributes:
 *   data-i18n="path.to.key"          -> sets textContent
 *   data-i18n-html="path.to.key"     -> sets innerHTML (used sparingly,
 *                                        only for trusted local content)
 *   data-i18n-attr="attr:path.to.key" -> sets a given attribute instead
 *                                        of textContent (repeatable via
 *                                        a |-separated list)
 */
(function () {
  "use strict";

  const SUPPORTED_LANGS = ["ru", "en", "de"];
  const DEFAULT_LANG = "ru";
  const STORAGE_KEY = "hote-lang";

  function getStoredLang() {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored && SUPPORTED_LANGS.includes(stored)) return stored;
    } catch (e) { /* localStorage may be unavailable; fall back silently */ }
    return DEFAULT_LANG;
  }

  function setStoredLang(lang) {
    try { localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* ignore */ }
  }

  function resolvePath(dict, path) {
    return path.split(".").reduce((acc, key) => (acc && key in acc ? acc[key] : undefined), dict);
  }

  function dataBasePath() {
    // Pages live at the public/ root, so the data folder is a sibling.
    return "data/i18n/";
  }

  async function fetchDictionary(lang) {
    const res = await fetch(`${dataBasePath()}${lang}.json`, { cache: "no-cache" });
    if (!res.ok) throw new Error(`Failed to load locale "${lang}": ${res.status}`);
    return res.json();
  }

  function applyDictionary(dict) {
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const value = resolvePath(dict, el.getAttribute("data-i18n"));
      if (typeof value === "string") el.textContent = value;
    });

    document.querySelectorAll("[data-i18n-html]").forEach((el) => {
      const value = resolvePath(dict, el.getAttribute("data-i18n-html"));
      if (typeof value === "string") el.innerHTML = value;
    });

    document.querySelectorAll("[data-i18n-attr]").forEach((el) => {
      el.getAttribute("data-i18n-attr").split("|").forEach((rule) => {
        const [attr, path] = rule.split(":");
        const value = resolvePath(dict, path);
        if (attr && typeof value === "string") el.setAttribute(attr, value);
      });
    });

    document.documentElement.setAttribute("lang", window.HOTE.lang);
    document.querySelectorAll(".lang-switch button").forEach((btn) => {
      btn.setAttribute("aria-current", String(btn.dataset.lang === window.HOTE.lang));
    });

    document.dispatchEvent(new CustomEvent("hote:i18n-applied", { detail: { dict } }));
  }

  async function setLang(lang) {
    if (!SUPPORTED_LANGS.includes(lang)) lang = DEFAULT_LANG;
    window.HOTE.lang = lang;
    setStoredLang(lang);
    const dict = await fetchDictionary(lang);
    window.HOTE.dict = dict;
    applyDictionary(dict);
  }

  window.HOTE = window.HOTE || {};
  window.HOTE.setLang = setLang;
  window.HOTE.SUPPORTED_LANGS = SUPPORTED_LANGS;

  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".lang-switch button").forEach((btn) => {
      btn.addEventListener("click", () => setLang(btn.dataset.lang));
    });
    setLang(getStoredLang());
  });
})();
