#!/usr/bin/env python3
"""İki PDF üretir: pdf/odoo-runbook-genel.pdf ve pdf/odoo-runbook-stgm.pdf.

Gereksinim: pip install -r requirements.txt  ve  Google Chrome (veya Chromium).
Kullanım:   python3 scripts/build_pdf.py
"""
import datetime
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "pdf"

BOOKS = {
    "odoo-runbook-genel.pdf": {
        "title": "Odoo 20 Kurulum ve Bakım Runbook'u",
        "subtitle": "Genel Kurulum (her STK için)",
        "logos": ["sevengates-logo.png"],
        "pages": ["genel/index.md", "genel/sunucu.md", "genel/odoo.md", "genel/nginx.md",
                  "genel/cloudflare.md", "genel/yedekleme.md", "genel/bakim.md",
                  "genel/sorun-giderme.md", "genel/dokumanlar.md"],
    },
    "odoo-runbook-stgm.pdf": {
        "title": "STGM Odoo 19 Kurulum ve Bakım Runbook'u",
        "subtitle": "STGM'ye Özel (odoo.stgm.org.tr)",
        "logos": ["stgm-logo.png", "sevengates-logo.png"],
        "pages": ["stgm/index.md", "stgm/ortam.md", "stgm/cloudflare.md", "stgm/nginx.md",
                  "stgm/modul.md", "stgm/bakim.md"],
    },
}

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;700&family=Roboto+Mono&display=swap');
@page { size: A4; margin: 18mm 16mm 26mm;
  @bottom-center { content: "7Gates Bilgi ve İletişim Teknolojileri A.Ş.\\A Yeşerti Sok. 12/3, 34335, Akatlar/ İstanbul - Türkiye   T: +90 212 351 70 65   F: +90 212 351 70 67\\A info@sevengates.co  —  www.sevengates.co";
    white-space: pre; text-align: center; font-family: 'Nunito Sans', sans-serif; font-size: 7pt; color: #666; line-height: 1.4; } }
body { font-family: 'Nunito Sans', sans-serif; font-size: 10.5pt; line-height: 1.5; color: #222; }
h1 { font-size: 20pt; font-weight: 400; border-bottom: 2px solid #c0212f; padding-bottom: 4pt; page-break-before: always; }
h2 { font-size: 14pt; margin-top: 18pt; } h3 { font-size: 12pt; }
a { color: #c0212f; text-decoration: none; }
code { font-family: 'Roboto Mono', monospace; font-size: 8.8pt; background: #f2f2f2; padding: 0 2pt; }
pre { background: #f6f6f6; border: 1px solid #e2e2e2; padding: 8pt; white-space: pre-wrap; word-break: break-all;
      page-break-inside: avoid; } pre code { background: none; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 9.5pt; }
th, td { border: 1px solid #ddd; padding: 4pt 6pt; text-align: left; vertical-align: top; } th { background: #f2f2f2; }
.admonition { border-left: 4px solid #448aff; background: #f4f8ff; padding: 6pt 10pt; margin: 10pt 0; page-break-inside: avoid; }
.admonition.warning, .admonition.danger { border-color: #c0212f; background: #fff5f5; }
.admonition.tip, .admonition.note { border-color: #00bfa5; background: #f2fcfa; }
.admonition-title { font-weight: 700; margin: 0 0 3pt; }
.tabbed-set input { display: none; }
.tabbed-set label { display: block; font-weight: 700; margin-top: 8pt; border-bottom: 1px solid #ccc; }
.cover { text-align: center; padding-top: 70mm; }
.cover img { height: 22mm; margin: 0 8mm; vertical-align: middle; }
.cover h1 { border: none; page-break-before: avoid; font-size: 26pt; margin-top: 22mm; }
.cover p { font-size: 13pt; color: #555; }
.footer { text-align: center; color: #666; font-size: 9pt; margin-top: 40mm; }
.logos { text-align: center; } .logos img { height: 14mm; margin: 0 6mm; }
.logos .sep { display: none; }
"""


def render(md_path: Path) -> str:
    text = md_path.read_text(encoding="utf-8")
    md = markdown.Markdown(extensions=[
        "admonition", "attr_list", "md_in_html", "tables", "toc",
        "pymdownx.superfences", "pymdownx.details", "pymdownx.tabbed",
        "pymdownx.snippets",
    ], extension_configs={"pymdownx.snippets": {"base_path": str(DOCS)}})
    body = md.convert(text)
    # sayfalar arası .md bağlantıları PDF'te çalışmaz: düz metne çevir
    body = re.sub(r'<a href="[^"]*\.md[^"]*">(.*?)</a>', r"\1", body)
    # sayfa içi görsel yolları (../assets/...) mutlak yola çevir
    body = re.sub(r'src="(?:\.\./)+assets/', f'src="file://{DOCS}/assets/', body)
    return body


def build(name: str, book: dict, chrome: str) -> None:
    logos = "".join(f'<img src="file://{DOCS}/assets/{l}">' for l in book["logos"])
    today = datetime.date.today().strftime("%d.%m.%Y")
    body = [f'<div class="cover">{logos}<h1>{html.escape(book["title"])}</h1>'
            f'<p>{html.escape(book["subtitle"])}</p>'
            f'<p class="footer">Seven Gates tarafından hazırlanmıştır · {today}<br>'
            f'Lisans: CC BY-SA 4.0 · https://github.com/7Gates/Odoo-Runbook</p></div>']
    body += [render(DOCS / p) for p in book["pages"]]
    page = f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{html.escape(book["title"])}</title>' \
           f'<style>{CSS}</style><body>{"".join(body)}</body></html>'
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "book.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=15000", f"--print-to-pdf={OUT / name}", f"file://{src}"],
                       check=True, capture_output=True)
    print("yazıldı:", OUT / name)


def find_chrome() -> str:
    for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")):
        if c and os.path.exists(c):
            return c
    sys.exit("Chrome/Chromium bulunamadı")


if __name__ == "__main__":
    chrome = find_chrome()
    for n, b in BOOKS.items():
        build(n, b, chrome)
