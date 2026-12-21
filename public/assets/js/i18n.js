/**
 * i18n.js — loads the (sole) Russian locale JSON and renders text into
 * elements carrying [data-i18n] attributes. Exposes window.HOTE.dict for
 * other modules (nav.js, flip-cards.js) to read the fetched dictionary.
 *
 * The JSON-driven rendering is kept even though only one language exists,
 * so copy edits stay in public/data/i18n/ru.json rather than inline HTML.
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

  function resolvePath(dict, path) {
    return path.split(".").reduce((acc, key) => (acc && key in acc ? acc[key] : undefined), dict);
  }

  function dataBasePath() {
    // Pages live at the public/ root, so the data folder is a sibling.
    return "data/i18n/";
  }

  async function fetchDictionary() {
    const res = await fetch(`${dataBasePath()}ru.json`, { cache: "no-cache" });
    if (!res.ok) throw new Error(`Failed to load locale: ${res.status}`);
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

    document.dispatchEvent(new CustomEvent("hote:i18n-applied", { detail: { dict } }));
  }

  window.HOTE = window.HOTE || {};
  window.HOTE.lang = "ru";

  document.addEventListener("DOMContentLoaded", async () => {
    const dict = await fetchDictionary();
    window.HOTE.dict = dict;
    applyDictionary(dict);
  });
})();
