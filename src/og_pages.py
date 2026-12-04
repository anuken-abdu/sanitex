# -*- coding: utf-8 -*-
"""Превью-баннеры страниц (og:image 1200x630) по src/og_list.json -> assets/og/*.jpg.
Локально: python3 src/build.py && python3 src/og_pages.py && python3 src/build.py"""
import html, json
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parent.parent
OUT = R / "assets" / "og"; OUT.mkdir(parents=True, exist_ok=True)
F = (R / "assets/fonts").as_uri(); I = (R / "assets/img").as_uri()
TPL = """<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:U;font-weight:600;src:url({F}/unbounded-cyrillic-600-normal.woff2)}}
@font-face{{font-family:U;font-weight:600;src:url({F}/unbounded-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:O;font-weight:400;src:url({F}/onest-cyrillic-400-normal.woff2)}}
@font-face{{font-family:O;font-weight:400;src:url({F}/onest-latin-400-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:O;font-weight:600;src:url({F}/onest-cyrillic-600-normal.woff2)}}
@font-face{{font-family:O;font-weight:600;src:url({F}/onest-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:O;font-weight:600;src:url({F}/onest-tenge-600.woff2);unicode-range:U+20B8}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;position:relative;background:#fff;color:#0d110c;font-family:O;-webkit-font-smoothing:antialiased}}
.pat{{position:absolute;right:0;top:0;width:600px;height:600px;background:url({I}/uzor-ugol.webp) right top/contain no-repeat}}
.logo{{position:absolute;left:80px;top:60px;height:86px}}
h1{{position:absolute;left:76px;top:{top}px;font-family:U;font-weight:600;font-size:{fs}px;line-height:1.05;letter-spacing:-.025em;width:1040px}}
.s{{position:absolute;left:80px;top:{stop}px;font-size:40px;color:#59625a}}
.p{{position:absolute;left:80px;bottom:72px;font-size:44px;font-weight:600;color:#2e7320}}
.bar{{position:absolute;left:0;bottom:0;width:100%;height:14px;background:#2e7320}}
</style><div class="pat"></div><img class="logo" src="{I}/logo.png"><h1>{big}</h1><p class="s">{sub}</p>{price}<div class="bar"></div>"""
items = json.loads((R / "src" / "og_list.json").read_text(encoding="utf-8"))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630}); tmp = R / "assets" / "_og.html"
    for i, (slug, big, sub, price) in enumerate(items):
        L = len(big); fs = 120 if L <= 10 else 100 if L <= 14 else 84 if L <= 19 else 70
        lines = 2 if L > 22 else 1
        top = 210 if lines == 1 else 190; stop = top + int(fs * 1.05 * lines) + 22
        tmp.write_text(TPL.format(F=F, I=I, fs=fs, top=top, stop=stop, big=html.escape(big), sub=html.escape(sub),
                       price=f'<p class="p">{html.escape(price)}</p>' if price else ""), encoding="utf-8")
        pg.goto(tmp.as_uri()); pg.wait_for_timeout(500 if i == 0 else 80)
        pg.screenshot(path=str(OUT / f"{slug}.jpg"), type="jpeg", quality=86)
    tmp.unlink(); b.close()
print("ok", len(items))
