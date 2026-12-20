/**
 * analytics.js — Umami analytics loader (EU-compliant, cookieless by
 * default: https://umami.is/docs/faq -- "Does umami use cookies?" -> No).
 *
 * TODO (required before launch): replace SCRIPT_URL and WEBSITE_ID below
 * with the values from your Umami instance (Settings -> Websites -> your
 * site -> Tracking code), once the site has been deployed and you've
 * created a website entry in Umami pointing at its live URL.
 *
 * Because Umami does not set cookies or collect personal data by default,
 * no cookie-consent banner is required for GDPR/EU compliance with the
 * default configuration. If you later enable cross-domain tracking or
 * any feature that stores identifiers, re-evaluate this assumption.
 */
(function () {
  "use strict";

  // TODO: replace with your self-hosted (or cloud) Umami script URL.
  const SCRIPT_URL = "https://REPLACE-WITH-YOUR-UMAMI-INSTANCE/script.js";
  // TODO: replace with the website-id shown in your Umami dashboard.
  const WEBSITE_ID = "REPLACE-WITH-WEBSITE-ID";

  if (SCRIPT_URL.includes("REPLACE-WITH") || WEBSITE_ID.includes("REPLACE-WITH")) {
    // Not configured yet -- skip loading so no broken network request is
    // made from the deployed site. Remove this guard once both TODOs
    // above are filled in.
    return;
  }

  const script = document.createElement("script");
  script.defer = true;
  script.src = SCRIPT_URL;
  script.setAttribute("data-website-id", WEBSITE_ID);
  document.head.appendChild(script);
})();
