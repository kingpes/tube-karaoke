# Tube Karaoke — website

Static landing page + Privacy Policy / Terms / Support pages for the Tube Karaoke iOS app.
Plain HTML/CSS/JS, no build step. Hosted on GitHub Pages (branch `main`, folder `/`).

- `index.html` — landing page (Vietnamese in HTML, English in `assets/js/i18n-home.js`)
- `privacy.html`, `terms.html`, `support.html` — bilingual (`?lang=en` / `?lang=vi`)
- Assets reused from the app: `assets/img/icon-512.png` (app icon), `assets/img/background.jpg`

## Config

Support email, Google Play link and App Store link live in **`config.js`** (project root) (`window.TK_CONFIG`).
Change them there only; every page picks them up through `data-config-href`, `data-config-text` and `data-config-email`.

Preview locally: `python3 -m http.server` then open http://localhost:8000
