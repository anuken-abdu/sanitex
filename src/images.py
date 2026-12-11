# -*- coding: utf-8 -*-
"""Готовит картинки из images/ (исходники) в assets/img/ — webp без EXIF. Нужен Pillow, на Vercel не запускается."""
from pathlib import Path
from PIL import Image, ImageOps
R = Path(__file__).resolve().parent.parent; SRC = R / "images"; OUT = R / "assets" / "img"; OUT.mkdir(parents=True, exist_ok=True)

def save(im, name, widths, ratio=None, q=80, top=0.5):
    im = ImageOps.exif_transpose(im).convert("RGB")
    if ratio:
        w, h = im.size
        if w / h > ratio: nw = int(h * ratio); x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
        else:
            nh = int(w / ratio); y = int((h - nh) * top); im = im.crop((0, y, w, y + nh))
    for W in widths:
        H = round(W * im.height / im.width)
        im.resize((W, H), Image.LANCZOS).save(OUT / f"{name}-{W}.webp", "WEBP", quality=q, method=6)

def zoom(im, k, cx=0.5, cy=0.5):  # приблизить: k — доля ширины кадра
    w, h = im.size; nw, nh = int(w * k), int(h * k); x = int((w - nw) * cx); y = int((h - nh) * cy)
    return im.crop((x, y, x + nw, y + nh))
# кадр 3:4 по лицу: ширина головы ≈ половина кадра, глаза на одной высоте у всех
for slug, cx, eye, head in [("nursultan", 632, 400, 465), ("bakytzhan", 637, 395, 365), ("temirlan", 480, 440, 360)]:
    im = ImageOps.exif_transpose(Image.open(SRC / f"team-{slug}.jpg")).convert("RGB")
    cw = round(head / 0.5); ch = round(cw * 4 / 3); x = cx - cw // 2; y = max(0, eye - round(ch * 0.33))
    y = min(y, im.height - ch); x = max(0, min(x, im.width - cw))
    save(im.crop((x, y, x + cw, y + ch)), f"team-{slug}", [480, 720])
save(Image.open(SRC / "hero-photo.jpg"), "hero", [700, 1100, 1400], ratio=5 / 4)
for i, n in [(3, "licenziya-dezinfekciya-1"), (4, "licenziya-dezinfekciya-2"), (1, "licenziya-yady-1"), (2, "licenziya-yady-2")]:
    save(Image.open(SRC / f"cert-{i}.jpg"), n, [400, 560], ratio=0.71, top=0)

# логотип: белый фон -> прозрачный, обрезка полей
def clear(im):
    im = im.convert("RGBA"); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]; m = min(r, g, b)
            if m > 235: px[x, y] = (r, g, b, 0)
            elif m > 200: px[x, y] = (r, g, b, int(255 * (235 - m) / 35))
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 60 else 0).getbbox())
lw = clear(Image.open(SRC / "logo-wide.png")); ls = clear(Image.open(SRC / "logo-square.png"))
for H in (44, 88):
    lw.resize((round(lw.width * H / lw.height), H), Image.LANCZOS).save(OUT / f"logo-{H}.webp", "WEBP", quality=92, method=6)
lw.save(OUT / "logo.png")
# иконка вкладки: знак на белом скруглённом квадрате — виден и в тёмной теме браузера
from PIL import ImageDraw
def badge(S, pad_k=0.12, radius_k=0.22):
    big = S * 4
    c = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(c).rounded_rectangle((0, 0, big - 1, big - 1), radius=int(big * radius_k), fill=(255, 255, 255, 255))
    pad = int(big * pad_k); k = (big - 2 * pad) / max(ls.size); t = ls.resize((round(ls.width * k), round(ls.height * k)), Image.LANCZOS)
    c.paste(t, ((big - t.width) // 2, (big - t.height) // 2), t)
    return c.resize((S, S), Image.LANCZOS)
for S, n in [(32, "favicon-32.png"), (192, "icon-192.png"), (512, "icon-512.png")]:
    badge(S, 0.04 if S == 32 else 0.09).save(R / "assets" / n)
full = Image.new("RGBA", (180, 180), (255, 255, 255, 255)); t = ls.copy(); t.thumbnail((140, 140), Image.LANCZOS); full.paste(t, ((180 - t.width) // 2, (180 - t.height) // 2), t)
full.convert("RGB").save(R / "assets" / "apple-touch-icon.png")
for S in (192, 512):  # maskable: знак в безопасной зоне, фон на весь квадрат
    m = Image.new("RGBA", (S, S), (255, 255, 255, 255)); k = S * 0.56 / max(ls.size)
    t = ls.resize((round(ls.width * k), round(ls.height * k)), Image.LANCZOS); m.paste(t, ((S - t.width) // 2, (S - t.height) // 2), t)
    m.convert("RGB").save(R / "assets" / f"icon-maskable-{S}.png")
badge(48, 0.04).save(R / "assets" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("ok")

# узоры: белый фон -> прозрачность, линии одного цвета; тёмный — затемняем линии
from PIL import ImageChops
def lines_alpha(src, out, width, strength, color=(46, 115, 32)):
    im = Image.open(src).convert("L")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    a = ImageChops.invert(im).point(lambda v: 0 if v < 40 else min(255, int((v - 40) * 1.35 * strength)))
    rgba = Image.new("RGBA", im.size, color + (0,)); rgba.putalpha(a)
    rgba.save(OUT / out, "WEBP", quality=90, method=6)
U = SRC / "uzory"
if U.exists():
    lines_alpha(U / "ugol.png", "uzor-ugol.webp", 800, 0.33)
    lines_alpha(U / "polosa.png", "uzor-polosa.webp", 1500, 0.8)
    lines_alpha(U / "svetlyy.png", "uzor-svetlyy.webp", 900, 0.32)
    d = Image.open(U / "temnyy.png").convert("RGB").resize((1000, 1000), Image.LANCZOS)
    bg = Image.new("RGB", d.size, (13, 17, 12))
    Image.blend(bg, d, 0.75).save(OUT / "uzor-temnyy.webp", "WEBP", quality=82, method=6)
    print("uzory ok")
