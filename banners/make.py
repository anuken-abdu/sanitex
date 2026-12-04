# -*- coding: utf-8 -*-
"""Баннеры для рассылки Sanitex — рендер через Playwright: python3 banners/make.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
B = R / "banners"; S = (B / "src").as_uri(); F = (R / "assets/fonts").as_uri(); I = (R / "assets/img").as_uri()

BASE = f"""
@font-face{{font-family:U;font-weight:600;src:url({F}/unbounded-cyrillic-600-normal.woff2)}}
@font-face{{font-family:U;font-weight:600;src:url({F}/unbounded-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:O;font-weight:400;src:url({F}/onest-cyrillic-400-normal.woff2)}}
@font-face{{font-family:O;font-weight:400;src:url({F}/onest-latin-400-normal.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:O;font-weight:600;src:url({F}/onest-cyrillic-600-normal.woff2)}}
@font-face{{font-family:O;font-weight:600;src:url({F}/onest-latin-600-normal.woff2);unicode-range:U+0000-00FF}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{position:relative;overflow:hidden;font-family:O;-webkit-font-smoothing:antialiased}}
.u{{font-family:U;font-weight:600;letter-spacing:-.02em;line-height:1}}
.g{{color:#3d9a2b}}
.hex{{clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%)}}
"""

BANNERS = {
# 1. Чёрный, крупная типографика, фото в шестиугольнике — как знак логотипа
"sanitex-banner-dezinfekciya-1080x1080.png": (1080, 1080, f"""
<style>{BASE}
body{{width:1080px;height:1080px;background:#0d110c url({I}/uzor-temnyy.webp) center/760px repeat;color:#fff}}
.logo{{position:absolute;left:72px;top:64px;height:86px}}
h1{{position:absolute;left:68px;top:220px;font-size:100px}}
h1 span{{display:block}}
.sub{{position:absolute;left:72px;top:520px;font-size:34px;line-height:1.35;color:#c9d2c6;width:430px}}
.bar{{position:absolute;left:72px;top:480px;width:96px;height:6px;background:#3d9a2b}}
.ph{{position:absolute;right:-70px;bottom:-60px;width:640px;height:554px;background:url({I}/hero-1400.webp) 38% 30%/cover}}
.ring{{position:absolute;right:-92px;bottom:-81px;width:684px;height:592px;background:#3d9a2b}}
.lic{{position:absolute;left:72px;bottom:70px;font-size:26px;color:#8f9a8c;letter-spacing:.02em}}
</style>
<img class="logo" src="{S}/logo-white.png">
<h1 class="u"><span>Дезинфекция</span><span class="g" style="margin-top:18px">в Алматы</span></h1>
<div class="bar"></div>
<p class="sub">Тараканы, клопы, грызуны, плесень</p>
<div class="ring hex"></div><div class="ph hex"></div>
<p class="lic">Лицензия Минздрава РК</p>
"""),
# 2. Белый, спальня в шестиугольнике, зелёный акцент
"sanitex-banner-klopy-1080x1080.png": (1080, 1080, f"""
<style>{BASE}
body{{width:1080px;height:1080px;background:#fff;color:#0d110c}}
.pat{{position:absolute;right:0;top:0;width:620px;height:620px;background:url({I}/uzor-ugol.webp) right top/contain no-repeat;opacity:.9}}
.logo{{position:absolute;left:72px;top:64px;height:86px}}
h1{{position:absolute;left:68px;top:220px;font-size:104px}}
h1 span{{display:block}}
.sub{{position:absolute;left:72px;top:500px;font-size:40px;line-height:1.3;width:560px;color:#3a4238}}
.sub b{{color:#2e7320;font-weight:600}}
.ph{{position:absolute;right:-40px;bottom:-40px;width:600px;height:520px;background:url({S}/spalnya.jpg) 35% 60%/cover}}
.ring{{position:absolute;right:-62px;bottom:-59px;width:644px;height:558px;background:#2e7320}}
.tag{{position:absolute;left:72px;bottom:72px;font-size:30px;font-weight:600;color:#0d110c;border-left:6px solid #2e7320;padding-left:22px;line-height:1.3;width:430px}}
</style>
<div class="pat"></div>
<img class="logo" src="{I}/logo.png">
<h1 class="u"><span>Клопы</span><span>и тараканы</span></h1>
<p class="sub">Уничтожаем <b>без запаха</b> — можно в детских и спальнях</p>
<div class="ring hex"></div><div class="ph hex"></div>
<p class="tag">Работаем по лицензии Минздрава РК</p>
"""),
# 3. Сторис: чёрный, огромный заголовок, кухня в шестиугольнике
"sanitex-banner-biznes-1080x1920.png": (1080, 1920, f"""
<style>{BASE}
body{{width:1080px;height:1920px;background:#0d110c url({I}/uzor-temnyy.webp) center/760px repeat;color:#fff}}
.logo{{position:absolute;left:50%;transform:translateX(-50%);top:260px;height:100px}}
h1{{position:absolute;left:0;right:0;top:440px;text-align:center;font-size:92px}}
h1 span{{display:block;margin-bottom:10px}}
.sub{{position:absolute;left:0;right:0;top:820px;text-align:center;font-size:40px;color:#c9d2c6;line-height:1.35}}
.ph{{position:absolute;left:50%;transform:translateX(-50%);top:1010px;width:720px;height:624px;background:url({S}/kuhnya.jpg) 50% 50%/cover}}
.ring{{position:absolute;left:50%;transform:translateX(-50%);top:989px;width:768px;height:666px;background:#3d9a2b}}
</style>
<img class="logo" src="{S}/logo-white.png">
<h1 class="u"><span>Санобработка</span><span>для кафе</span><span class="g">и складов</span></h1>
<p class="sub">Договор, обработка по графику<br>и журнал для проверок</p>
<div class="ring hex"></div><div class="ph hex"></div>
"""),
}

with sync_playwright() as p:
    b = p.chromium.launch()
    for name, (w, h, html) in BANNERS.items():
        pg = b.new_page(viewport={"width": w, "height": h})
        tmp = B / "_tmp.html"; tmp.write_text("<!doctype html><meta charset=utf-8>" + html, encoding="utf-8")
        pg.goto(tmp.as_uri()); pg.wait_for_timeout(700)
        pg.screenshot(path=str(B / name)); pg.close(); tmp.unlink()
        print("ok", name)
    b.close()
