#!/usr/bin/env python3
"""Build the multilingual landing pages.

    python3 build.py

Reads  config.js                 (siteUrl, store links)
       src/template.html         (page template, {{key}} = translated text, {{@name}} = computed)
       src/i18n/*.json           ({ "<lang>": { "<key>": "<text>" } })
Writes index.html (Vietnamese, site root), <lang>/index.html for every other language,
       sitemap.xml and robots.txt.

Privacy, Terms and Support pages are not generated: they stay Vietnamese + English.
"""
import glob
import html
import json
import os
import re
import struct
import sys
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))

# folder ("" = site root), hreflang, og:locale, native name, text direction
LANGS = [
    ("vi", "", "vi", "vi_VN", "Tiếng Việt", "ltr"),
    ("en", "en", "en", "en_US", "English", "ltr"),
    ("ja", "ja", "ja", "ja_JP", "日本語", "ltr"),
    ("ko", "ko", "ko", "ko_KR", "한국어", "ltr"),
    ("zh-cn", "zh-cn", "zh-CN", "zh_CN", "简体中文", "ltr"),
    ("zh-tw", "zh-tw", "zh-TW", "zh_TW", "繁體中文", "ltr"),
    ("th", "th", "th", "th_TH", "ไทย", "ltr"),
    ("id", "id", "id", "id_ID", "Bahasa Indonesia", "ltr"),
    ("ms", "ms", "ms", "ms_MY", "Bahasa Melayu", "ltr"),
    ("fil", "fil", "fil", "tl_PH", "Filipino", "ltr"),
    ("km", "km", "km", "km_KH", "ខ្មែរ", "ltr"),
    ("lo", "lo", "lo", "lo_LA", "ລາວ", "ltr"),
    ("my", "my", "my", "my_MM", "မြန်မာ", "ltr"),
    ("mn", "mn", "mn", "mn_MN", "Монгол", "ltr"),
    ("kk", "kk", "kk", "kk_KZ", "Қазақша", "ltr"),
    ("hi", "hi", "hi", "hi_IN", "हिन्दी", "ltr"),
    ("es", "es", "es", "es_LA", "Español", "ltr"),
    ("pt-br", "pt-br", "pt-BR", "pt_BR", "Português (Brasil)", "ltr"),
    ("de", "de", "de", "de_DE", "Deutsch", "ltr"),
    ("nl", "nl", "nl", "nl_NL", "Nederlands", "ltr"),
    ("fi", "fi", "fi", "fi_FI", "Suomi", "ltr"),
    ("sv", "sv", "sv", "sv_SE", "Svenska", "ltr"),
    ("nb", "nb", "nb", "nb_NO", "Norsk bokmål", "ltr"),
    ("da", "da", "da", "da_DK", "Dansk", "ltr"),
    ("pl", "pl", "pl", "pl_PL", "Polski", "ltr"),
    ("ru", "ru", "ru", "ru_RU", "Русский", "ltr"),
    ("uk", "uk", "uk", "uk_UA", "Українська", "ltr"),
    ("tr", "tr", "tr", "tr_TR", "Türkçe", "ltr"),
    ("ar", "ar", "ar", "ar_AR", "العربية", "rtl"),
    ("he", "he", "he", "he_IL", "עברית", "rtl"),
]
X_DEFAULT = "en"
LEGAL_LANGS = ("vi", "en")  # languages the Privacy / Terms / Support pages exist in

GLOBE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
         'aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/>'
         '<path d="M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18"/></svg>')


def read_config():
    src = open(os.path.join(ROOT, "config.js"), encoding="utf-8").read()
    cfg = dict(re.findall(r'^\s*(\w+)\s*:\s*"([^"]*)"', src, re.M))
    for key in ("siteUrl", "googlePlayUrl", "appStoreUrl"):
        if not cfg.get(key):
            sys.exit(f"config.js: missing {key}")
    if not cfg["siteUrl"].endswith("/"):
        cfg["siteUrl"] += "/"
    return cfg


def read_strings():
    strings = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "src", "i18n", "*.json"))):
        for lang, table in json.load(open(path, encoding="utf-8")).items():
            if lang in strings:
                sys.exit(f"{path}: language {lang} defined twice")
            strings[lang] = table
    return strings


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def text(value):
    """Plain text (tags removed, entities decoded)."""
    return html.unescape(re.sub(r"<[^>]+>", "", value)).strip()


def attr(value):
    return html.escape(text(value), quote=True)


def page_url(cfg, folder):
    return cfg["siteUrl"] + (folder + "/" if folder else "")


def rel_link(from_folder, to_folder):
    base = "../" if from_folder else ""
    target = to_folder + "/" if to_folder else ""
    return (base + target) or "./"


def build_page(template, cfg, lang, strings, all_keys):
    code, folder, hreflang, og_locale, native, direction = lang
    t = strings[code]
    missing = sorted(all_keys - t.keys())
    if missing:
        sys.exit(f"{code}: missing keys {missing}")

    base = "../" if folder else ""
    legal = code if code in LEGAL_LANGS else "en"

    badge = f"google-play-{code}.png"
    if not os.path.exists(os.path.join(ROOT, "assets", "img", "badges", badge)):
        badge = "google-play-en.png"
    bw, bh = png_size(os.path.join(ROOT, "assets", "img", "badges", badge))
    stores = (
        '          <div class="stores">\n'
        f'            <a class="store" data-config-href="googlePlayUrl" href="{html.escape(cfg["googlePlayUrl"])}" target="_blank" rel="noopener">\n'
        f'              <img src="{base}assets/img/badges/{badge}" alt="{attr(t["play.alt"])}" width="{bw}" height="{bh}">\n'
        '            </a>\n'
        f'            <a class="store" data-config-href="appStoreUrl" href="{html.escape(cfg["appStoreUrl"])}" target="_blank" rel="noopener">\n'
        f'              <img src="{base}assets/img/badges/app-store.svg" alt="Download on the App Store" width="120" height="40">\n'
        '            </a>\n'
        '          </div>'
    )

    hreflangs = "\n".join(
        f'  <link rel="alternate" hreflang="{l[2]}" href="{page_url(cfg, l[1])}">' for l in LANGS
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{page_url(cfg, dict((l[0], l[1]) for l in LANGS)[X_DEFAULT])}">'
    og_alternates = "\n".join(
        f'  <meta property="og:locale:alternate" content="{l[3]}">' for l in LANGS if l[0] != code
    )

    items = []
    for l in LANGS:
        current = ' aria-current="page"' if l[0] == code else ""
        items.append(f'<li><a href="{rel_link(folder, l[1])}" hreflang="{l[2]}" lang="{l[2]}"{current}>{l[4]}</a></li>')
    lang_menu = (
        '        <details class="lang-menu">\n'
        f'          <summary aria-label="{attr(t["nav.lang"])}: {html.escape(native)}">{GLOBE}<span>{code.split("-")[0].upper()}</span></summary>\n'
        f'          <ul>{"".join(items)}</ul>\n'
        '        </details>'
    )

    canonical = page_url(cfg, folder)
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "MobileApplication",
                "name": "Tube Karaoke",
                "url": canonical,
                "description": text(t["meta.desc"]),
                "inLanguage": hreflang,
                "operatingSystem": "Android, iOS",
                "applicationCategory": "MultimediaApplication",
                "image": cfg["siteUrl"] + "assets/img/icon-512.png",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "downloadUrl": [cfg["googlePlayUrl"], cfg["appStoreUrl"]],
            },
            {
                "@type": "FAQPage",
                "inLanguage": hreflang,
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": text(t[f"q{i}.q"]),
                        "acceptedAnswer": {"@type": "Answer", "text": text(t[f"q{i}.a"])},
                    }
                    for i in range(1, 6)
                ],
            },
        ],
    }

    computed = {
        "hreflang": hreflang,
        "dir": direction,
        "base": base,
        "home": "./",
        "siteUrl": cfg["siteUrl"],
        "canonical": canonical,
        "hreflangs": hreflangs,
        "ogLocale": og_locale,
        "ogAlternates": og_alternates,
        "jsonld": json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/"),
        "langMenu": lang_menu,
        "stores": stores,
        "privacyUrl": f"{base}privacy.html?lang={legal}",
        "termsUrl": f"{base}terms.html?lang={legal}",
        "supportUrl": f"{base}support.html?lang={legal}",
    }

    out = template
    out = re.sub(r"<title>\{\{([\w.]+)\}\}</title>",
                 lambda m: "<title>" + html.escape(text(t[m.group(1)]), quote=False) + "</title>", out)
    out = re.sub(r'="\{\{([\w.]+)\}\}"', lambda m: '="' + attr(t[m.group(1)]) + '"', out)
    out = re.sub(r"\{\{@(\w+)\}\}", lambda m: computed[m.group(1)], out)
    out = re.sub(r"\{\{([\w.]+)\}\}", lambda m: t[m.group(1)], out)
    if "{{" in out:
        sys.exit(f"{code}: unreplaced placeholder near {out[out.index('{{'):][:40]}")

    path = os.path.join(ROOT, folder, "index.html") if folder else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(out)
    return path


def write_sitemap(cfg):
    today = date.today().isoformat()
    folders = {l[0]: l[1] for l in LANGS}
    alternates = "".join(
        f'\n    <xhtml:link rel="alternate" hreflang="{l[2]}" href="{page_url(cfg, l[1])}"/>' for l in LANGS
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url(cfg, folders[X_DEFAULT])}"/>'
    urls = [
        f"  <url>\n    <loc>{page_url(cfg, l[1])}</loc>\n    <lastmod>{today}</lastmod>{alternates}\n  </url>"
        for l in LANGS
    ]
    for page in ("privacy.html", "terms.html", "support.html"):
        urls.append(f"  <url>\n    <loc>{cfg['siteUrl']}{page}</loc>\n    <lastmod>{today}</lastmod>\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        f"User-agent: *\nAllow: /\n\nSitemap: {cfg['siteUrl']}sitemap.xml\n")


def main():
    cfg = read_config()
    strings = read_strings()
    template = open(os.path.join(ROOT, "src", "template.html"), encoding="utf-8").read()
    codes = [l[0] for l in LANGS]
    extra = sorted(set(strings) - set(codes))
    if extra:
        sys.exit(f"translations without a LANGS entry: {extra}")
    all_keys = set(strings["en"])
    for lang in LANGS:
        path = build_page(template, cfg, lang, strings, all_keys)
        print("wrote", os.path.relpath(path, ROOT))
    write_sitemap(cfg)
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
