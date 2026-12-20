/**
 * nav.js — global "virtual tour" quick-navigation shared by every page.
 *
 * Reads the current page's slug from <body data-page="...">, derives its
 * index in the fixed tour ORDER, and wires up:
 *   - #action: toggles the footer's "all locations" thumbnail drawer
 *   - #clean:  toggles an immersive view that hides all chrome
 *   - Escape:  closes clean view first, otherwise closes the menu
 *   - ArrowLeft / ArrowRight: step to the previous/next location (wraps)
 *   - single-finger swipe: same stepping, for touch devices
 *   - footer thumbnail buttons: jump straight to the clicked location
 */
(function () {
  "use strict";

  const ORDER = ["index", "main-hall", "board-of-honor", "library", "football-field", "orangerie"];

  function fileFor(slug) {
    return slug === "index" ? "index.html" : `${slug}.html`;
  }

  function go(n) {
    const len = ORDER.length;
    const target = ORDER[((n % len) + len) % len];
    window.location.href = fileFor(target);
  }

  document.addEventListener("DOMContentLoaded", () => {
    const body = document.body;
    const currentSlug = body.dataset.page || "index";
    const i = Math.max(0, ORDER.indexOf(currentSlug));

    window.HOTE = window.HOTE || {};
    window.HOTE.tourOrder = ORDER;
    window.HOTE.tourIndex = i;
    window.HOTE.go = go;

    const action = document.getElementById("action");
    const clean = document.getElementById("clean");

    function setMenu(open) {
      body.classList.toggle("menu", open);
      if (action) {
        action.setAttribute("aria-expanded", String(open));
        const key = open ? "common.closeMenu" : "common.allLocations";
        const dict = window.HOTE.dict;
        if (dict) {
          const text = key.split(".").reduce((a, k) => (a ? a[k] : undefined), dict);
          if (text) action.textContent = text;
        }
      }
    }

    if (action) {
      action.addEventListener("click", () => setMenu(!body.classList.contains("menu")));
    }

    if (clean) {
      const expandedMarkup = clean.innerHTML;
      clean.addEventListener("click", () => {
        const on = body.classList.toggle("clear");
        const dict = window.HOTE.dict;
        const hideLabel = (dict && dict.common && dict.common.cleanViewLabelHide) || "Return";
        const showLabel = (dict && dict.common && dict.common.cleanViewLabelShow) || "Show background in full";
        clean.setAttribute("aria-label", on ? hideLabel : showLabel);
        clean.innerHTML = on
          ? `<span aria-hidden="true">\u2715</span><span>${hideLabel}</span>`
          : expandedMarkup;
      });
    }

    document.querySelectorAll('footer.tour-footer nav[aria-label] button').forEach((btn, idx) => {
      btn.addEventListener("click", () => go(idx));
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        if (body.classList.contains("clear")) {
          clean && clean.click();
        } else {
          setMenu(false);
        }
      } else if (e.key === "ArrowRight") {
        go(i + 1);
      } else if (e.key === "ArrowLeft") {
        go(i - 1);
      }
    });

    let touchStartX = null;
    document.addEventListener("touchstart", (e) => {
      touchStartX = e.touches.length === 1 ? e.touches[0].clientX : null;
    }, { passive: true });

    document.addEventListener("touchend", (e) => {
      if (touchStartX === null) return;
      const delta = touchStartX - e.changedTouches[0].clientX;
      if (Math.abs(delta) > 65) go(i + Math.sign(delta));
      touchStartX = null;
    });
  });
})();
