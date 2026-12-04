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
for slug, top, k, cx, cy in [("nursultan", 0.35, 1, .5, .5), ("bakytzhan", 0.5, 1, .5, .5), ("temirlan", 0.5, 0.62, 0.36, 0.42)]:
    im = Image.open(SRC / f"team-{slug}.jpg")
    if k < 1: im = zoom(im, k, cx, cy)
    save(im, f"team-{slug}", [480, 720], ratio=3 / 4, top=top)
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
    return im.crop(im.getbbox())
lw = clear(Image.open(SRC / "logo-wide.png")); ls = clear(Image.open(SRC / "logo-square.png"))
for H in (44, 88):
    lw.resize((round(lw.width * H / lw.height), H), Image.LANCZOS).save(OUT / f"logo-{H}.webp", "WEBP", quality=92, method=6)
lw.save(OUT / "logo.png")
for S, n in [(32, "favicon-32.png"), (180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")]:
    c = Image.new("RGBA", (S, S), (255, 255, 255, 0 if S == 32 else 255)); pad = 0 if S == 32 else S // 10
    t = ls.copy(); t.thumbnail((S - 2 * pad, S - 2 * pad), Image.LANCZOS); c.paste(t, ((S - t.width) // 2, (S - t.height) // 2), t)
    c.save(R / "assets" / n)
c = Image.new("RGBA", (48, 48), (0, 0, 0, 0)); t = ls.copy(); t.thumbnail((48, 48), Image.LANCZOS); c.paste(t, ((48 - t.width) // 2, (48 - t.height) // 2), t)
c.save(R / "assets" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("ok")
