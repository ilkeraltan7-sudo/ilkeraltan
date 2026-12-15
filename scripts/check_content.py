#!/usr/bin/env python3
"""Check that Turkish copy in index.html matches js/main.js, and that
English covers the same keys. Also flags achievement words and unexpected links.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / "index.html").read_text(encoding="utf-8")
js = (ROOT / "js" / "main.js").read_text(encoding="utf-8")

APPROVED_BIO = (
    "THY Women assistant coach. Ex-VakıfBank & Turkish NT. "
    "DataVolley analyst, founder of VolleyZones.com. FIVB L2 · TVF L4."
)

ALLOWED_URLS = {
    "https://women.volleybox.net/tr/ilker-altan-p47504",
    "https://instagram.com/ilkeraltan7",
    "https://linkedin.com/in/ilker-altan-51354b149",
    "https://volleyzones.com",
    "https://schema.org",
    "https://ilkeraltan7-sudo.github.io/ilkeraltan/",
    "https://ilkeraltan7-sudo.github.io/ilkeraltan/img/og.webp",
}

EXTRA_KEYS = {"meta.title", "meta.desc", "meta.imageAlt", "nav.close", "lang.changed"}

FORBIDDEN = re.compile(
    r"şampiyon|champion|madalya|\bmedal\b|\bMVP\b|Sultanlar|olimpiyat|Olympic|\bCEV\b",
    re.IGNORECASE,
)


def norm(value):
    return re.sub(r"\s+", " ", value).strip()


def parse_js(lang):
    out = {}
    collecting = False
    for line in js.splitlines():
        if line.strip() == f"{lang}: {{":
            collecting = True
            continue
        if not collecting:
            continue
        if line.strip() in ("},", "}"):
            break
        stripped = line.strip().rstrip(",")
        if not stripped:
            continue
        key, value = next(iter(json.loads("{" + stripped + "}").items()))
        out[key] = value
    if not out:
        raise SystemExit(f"could not find {lang} dictionary")
    return out


def main():
    errors = []
    tr = parse_js("tr")
    en = parse_js("en")

    if set(tr) != set(en):
        errors.append(f"key mismatch tr-en {sorted(set(tr) ^ set(en))}")

    if en.get("hero.bio") != APPROVED_BIO:
        errors.append("English hero bio is not the approved sentence.")

    html_strings = {}

    def add(key, value, where):
        value = norm(value)
        prev = html_strings.get(key)
        if prev is not None and prev != value:
            errors.append(f"{key} differs inside HTML ({where})")
        html_strings[key] = value

    for match in re.finditer(r'data-i18n="([^"]+)"[^>]*>([^<]*)<', html):
        add(match.group(1), match.group(2), "text")
    for match in re.finditer(r'<[^>]*data-i18n-aria="([^"]+)"[^>]*>', html):
        tag = match.group(0)
        label = re.search(r'aria-label="([^"]*)"', tag)
        add(match.group(1), label.group(1) if label else "", "aria")
    for match in re.finditer(r"<img\b[^>]*>", html):
        tag = match.group(0)
        key = re.search(r'data-i18n-alt="([^"]+)"', tag)
        alt = re.search(r'\balt="([^"]*)"', tag)
        if key:
            add(key.group(1), alt.group(1) if alt else "", "alt")

    meta = {
        "meta.title": norm(re.search(r"<title>([^<]*)</title>", html).group(1)),
        "meta.desc": norm(re.search(r'<meta name="description" content="([^"]*)"', html).group(1)),
        "meta.imageAlt": norm(re.search(r'<meta property="og:image:alt" content="([^"]*)"', html).group(1)),
    }
    for key, value in meta.items():
        if tr.get(key) != value:
            errors.append(f"{key} HTML/JS mismatch: {value!r} vs {tr.get(key)!r}")

    for key, value in html_strings.items():
        if key not in tr:
            errors.append(f"HTML key missing from JS: {key}")
        elif tr[key] != value:
            errors.append(f"TR mismatch {key}: HTML {value!r} JS {tr[key]!r}")

    missing_html = set(tr) - set(html_strings) - EXTRA_KEYS
    if missing_html:
        errors.append(f"JS keys missing from HTML: {sorted(missing_html)}")

    for key, value in list(tr.items()) + list(en.items()):
        if not value.strip():
            errors.append(f"empty string: {key}")

    blob = html + "\n" + js
    for match in FORBIDDEN.finditer(blob):
        errors.append(f"forbidden word {match.group(0)!r}")

    visible_html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    for url in re.findall(r"https://[^\s\"')<]+", visible_html):
        url = url.rstrip(".,")
        if url not in ALLOWED_URLS:
            errors.append(f"unexpected URL {url}")

    required = [
        "img/portrait.webp",
        "img/profile.webp",
        "img/og.webp",
        "css/styles.css",
        "js/main.js",
        "favicon.svg",
    ]
    for rel in required:
        if not (ROOT / rel).is_file():
            errors.append(f"missing file {rel}")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK — {len(tr)} strings, TR matches HTML, EN hero bio is the approved line.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
