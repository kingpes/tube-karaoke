# Tube Karaoke — website

Static site for the Tube Karaoke app (Android & iOS), hosted on GitHub Pages (branch `main`, folder `/`) at https://tube-karaoke.kingpes.net/ (custom domain, see `CNAME`).

## Pages
- `index.html` (Vietnamese) and `<lang>/index.html` — landing page in 30 languages. **Generated, don't edit by hand.**
- `privacy.html`, `terms.html` — standalone legal pages, Vietnamese + English (`?lang=vi|en`, `&embed=1` inside the app).
- `support.html` — help page, Vietnamese + English.
- `sitemap.xml`, `robots.txt` — generated.

## Config
Website address, support email, Google Play and App Store links live in **`config.js`** (project root).
After changing them, run `python3 build.py` so the static HTML (and SEO tags) are updated too.

## Landing page translations
- Template: `src/template.html` (`{{key}}` = translated text, `{{@name}}` = filled in by the build).
- Strings: `src/i18n/*.json` — `{ "<lang>": { "<key>": "<text>" } }`. Every language needs every key of `en`.
- Language list (folder, hreflang, og:locale, native name, rtl): `LANGS` in `build.py`.
- Rebuild: `python3 build.py`

To add a language: add its strings to a JSON file in `src/i18n/`, add a row to `LANGS`,
optionally add `assets/img/badges/google-play-<lang>.png`, then run the build.

## SEO
Each language has its own URL with `<html lang>`, canonical, `hreflang` alternates (+ `x-default` → English),
localized title/description, Open Graph + Twitter tags, JSON-LD (`MobileApplication` + `FAQPage`) and a sitemap entry.

## Preview
`python3 -m http.server` then open http://localhost:8000
