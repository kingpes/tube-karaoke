#!/usr/bin/env python3
"""SEO + HTML sanity check for every generated landing page.

    python3 .claude/skills/tube-karaoke-web/scripts/check_seo.py

Run from the project root after `python3 build.py`. Exit code 1 when something is wrong.
"""
import glob
import html
import json
import re
import sys
import xml.dom.minidom
from html.parser import HTMLParser

VOID = {"meta", "link", "img", "br", "input", "hr", "source", "path", "circle"}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errors.append(tag)


def main():
    problems = []
    doc = xml.dom.minidom.parse("sitemap.xml")
    n_urls = len(doc.getElementsByTagName("loc"))
    pages = ["index.html"] + sorted(glob.glob("*/index.html"))
    expected_hreflang = len(pages) + 1  # every language + x-default
    if n_urls != len(pages) + 3:
        problems.append(f"sitemap.xml has {n_urls} urls, expected {len(pages) + 3}")

    for p in pages:
        s = open(p, encoding="utf-8").read()
        title = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1))
        desc = html.unescape(re.search(r'<meta name="description" content="(.*?)">', s).group(1))
        lang = re.search(r'<html lang="(.*?)" dir="(ltr|rtl)"', s)
        checks = {
            "html lang/dir": bool(lang),
            "one h1": s.count("<h1") == 1,
            "canonical": 'rel="canonical"' in s,
            f"{expected_hreflang} hreflang": s.count('rel="alternate" hreflang=') == expected_hreflang,
            "og:image": 'property="og:image"' in s,
            "title <= 65": len(title) <= 65,
            "description <= 160": len(desc) <= 160,
            "no {{": "{{" not in s,
        }
        try:
            json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
        except Exception:
            checks["JSON-LD"] = False
        bal = Balance()
        bal.feed(s)
        checks["tags balanced"] = not bal.errors and not bal.stack
        bad = [k for k, ok in checks.items() if not ok]
        status = "OK " if not bad else "BAD"
        print(f"{status} {p:18} title={len(title):3} desc={len(desc):3} {'; '.join(bad)}")
        if bad:
            problems.append(p)

    print(f"\nsitemap.xml: {n_urls} urls")
    if problems:
        print("PROBLEMS:", problems)
        sys.exit(1)
    print("All pages OK")


if __name__ == "__main__":
    main()
