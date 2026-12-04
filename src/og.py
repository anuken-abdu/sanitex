# -*- coding: utf-8 -*-
"""OG-картинка assets/og.png 1200x630 через Playwright (локально)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parent.parent
F = (R / "assets/fonts").as_uri(); I = (R / "assets/img").as_uri()
html = f"""<html><head><style>
@font-face{{font-family:U;src:url({F}/unbounded-cyrillic-600-normal.woff2)}}@font-face{{font-family:U;src:url({F}/unbounded-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:O;src:url({F}/onest-cyrillic-600-normal.woff2)}}@font-face{{font-family:O;src:url({F}/onest-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
body{{margin:0;width:1200px;height:630px;background:#fff;display:flex;font-family:O;color:#0d110c}}
.l{{width:640px;padding:56px 0 0 64px;box-sizing:border-box}}
.l img{{height:58px}}
h1{{font-family:U;font-weight:600;font-size:56px;line-height:1.12;margin:56px 0 0;letter-spacing:-.01em}}
h1 b{{color:#2e7320;font-weight:600}}
p{{font-size:24px;color:#59625a;margin:26px 0 0}}
.r{{width:560px;padding:28px 28px 28px 0;box-sizing:border-box}}
.r img{{width:100%;height:100%;object-fit:cover;border-radius:24px}}
</style></head><body><div class="l"><img src="{I}/logo.png"><h1>Дезинфекция<br>в <b>Алматы</b></h1>
<p>Тараканы, клопы, грызуны, плесень<br>Лицензия Минздрава РК</p></div><div class="r"><img src="{I}/hero-1100.webp"></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    tmp = R / "assets" / "_og.html"; tmp.write_text(html, encoding="utf-8"); pg.goto(tmp.as_uri()); pg.wait_for_timeout(600); tmp.unlink(); pg.screenshot(path=str(R / "assets/og.png")); b.close()
print("ok")
