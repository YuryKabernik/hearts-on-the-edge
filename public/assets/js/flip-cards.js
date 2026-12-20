/**
 * flip-cards.js — Board of Honor character flip interaction, and the
 * reusable floating-sidebar tab switcher (Location / Characters) used on
 * every page.
 *
 * Character data is pulled from the already-fetched i18n dictionary
 * (window.HOTE.dict), keyed by the current page, so the character roster
 * is fully data-driven -- adding/removing a character only requires
 * editing the locale JSON files, not the HTML.
 */
(function () {
  "use strict";

  function renderSidebarCharacters(container, characters, emptyMessage) {
    if (!container) return;
    container.innerHTML = "";
    if (!characters || !characters.length) {
      const empty = document.createElement("p");
      empty.className = "sidebar-characters-empty";
      empty.textContent = emptyMessage || "";
      container.appendChild(empty);
      return;
    }
    characters.forEach((c) => {
      const row = document.createElement("div");
      row.className = "sidebar-character";
      row.innerHTML = `
        <img src="${c.image}" alt="" />
        <div>
          <h3>${c.name}</h3>
          <p class="role">${c.role}</p>
        </div>`;
      container.appendChild(row);
    });
  }

  function renderFlipCards(container, characters) {
    if (!container) return;
    container.innerHTML = "";
    (characters || []).forEach((c) => {
      const card = document.createElement("div");
      card.className = "flip-card";
      card.innerHTML = `
        <div class="flip-card-inner">
          <button type="button" class="flip-card-face flip-card-face--front" aria-expanded="false">
            <img src="${c.image}" alt="${c.name}" />
            <span class="caption">${c.name}</span>
          </button>
          <button type="button" class="flip-card-face flip-card-face--back" aria-expanded="false">
            <h3>${c.name}</h3>
            <p class="role">${c.role}</p>
            <p class="quote">${c.quote || ""}</p>
            <p>${c.bio || ""}</p>
          </button>
        </div>`;
      const toggle = () => card.classList.toggle("is-flipped");
      card.querySelectorAll("button").forEach((btn) => {
        btn.addEventListener("click", toggle);
        btn.addEventListener("keydown", (e) => {
          if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); }
        });
      });
      container.appendChild(card);
    });
  }

  function initSidebarTabs() {
    const tabs = document.querySelectorAll(".sidebar-tabs button[role='tab']");
    tabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        tabs.forEach((t) => t.setAttribute("aria-selected", "false"));
        tab.setAttribute("aria-selected", "true");
        document.querySelectorAll(".sidebar-panels [role='tabpanel']").forEach((panel) => {
          panel.hidden = panel.id !== tab.getAttribute("aria-controls");
        });
      });
    });
  }

  document.addEventListener("hote:i18n-applied", (e) => {
    const dict = e.detail.dict;
    const pageKey = document.body.dataset.i18nPage;
    const page = pageKey && dict.pages ? dict.pages[pageKey] : null;
    const characters = page ? page.characters : [];

    const emptyMessage = dict.common ? dict.common.noCharacters : "";
    renderSidebarCharacters(document.querySelector("[data-sidebar-characters]"), characters, emptyMessage);

    const flipContainer = document.querySelector("[data-flip-cards]");
    if (flipContainer) renderFlipCards(flipContainer, characters);
  });

  document.addEventListener("DOMContentLoaded", initSidebarTabs);
})();
