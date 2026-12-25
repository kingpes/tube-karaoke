/*
 * Tube Karaoke — site config. Change the values here only; every page reads them.
 *
 * Elements opt in with attributes:
 *   data-config-href="key"   → sets href to TK_CONFIG[key]
 *   data-config-text="key"   → sets the text to TK_CONFIG[key]
 *   data-config-email        → mailto: link + text = TK_CONFIG.supportEmail
 * Values written in the HTML are only a fallback for browsers without JavaScript.
 */
window.TK_CONFIG = {
  /** Public address of the website, ending with "/". Used for SEO (canonical, hreflang, sitemap) by build.py. */
  siteUrl: "https://tube-karaoke.kingpes.net/",

  /** Contact email shown on Privacy, Terms and Support. */
  supportEmail: "support@kingpes.net",

  /** Google Play listing (Android). */
  googlePlayUrl: "https://play.google.com/store/apps/details?id=mobile.tube.karaoke",

  /** App Store listing (iPhone / iPad). */
  appStoreUrl: "https://apps.apple.com/app/kingpes-tubekaraoke/id6849552177",
};

(function () {
  "use strict";
  var c = window.TK_CONFIG;
  function apply() {
    document.querySelectorAll("[data-config-href]").forEach(function (el) {
      var v = c[el.getAttribute("data-config-href")];
      if (v) el.setAttribute("href", v);
    });
    document.querySelectorAll("[data-config-text]").forEach(function (el) {
      var v = c[el.getAttribute("data-config-text")];
      if (v) el.textContent = v;
    });
    document.querySelectorAll("[data-config-email]").forEach(function (el) {
      if (!c.supportEmail) return;
      el.setAttribute("href", "mailto:" + c.supportEmail);
      el.textContent = c.supportEmail;
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", apply);
  else apply();
})();
