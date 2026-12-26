# -*- coding: utf-8 -*-
"""Генератор сайта Sanitex: src/data.py -> dist/. Только стандартная библиотека Python."""
import html, json, re, shutil, hashlib
from datetime import date
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from data import *

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
TODAY = date.today().isoformat()
E = lambda s: html.escape(str(s), quote=True)
SITEMAP = []
PK = {p["key"]: p for p in PESTS}
SV = {s["slug"]: s for s in SERVICES}

def _h(p): return hashlib.md5(p.read_bytes()).hexdigest()[:8]
def V(path):  # ?v=хэш для кеша
    f = ROOT / path.lstrip("/")
    if not f.exists(): f = ROOT / "src" / Path(path).name
    return f"{path}?v={_h(f)}" if f.exists() else path

from urllib.parse import quote
def wa(text=WA_HELLO): return f"https://wa.me/{WA_NUMBER}?text=" + quote(text)
def wa_a(text, cls="btn btn-g", label="Написать в WhatsApp"):
    return f'<a class="{cls}" href="{wa(text)}" target="_blank" rel="noopener">{ic("wa")}<span>{label}</span></a>'
def tel_a(cls="btn btn-k", label="Позвонить"):
    return f'<a class="{cls}" href="tel:{PHONE_TEL}">{ic("tel")}<span>{label}</span></a>'

ICONS = {
    "tel": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "head": '<path d="M4 13v-1a8 8 0 0 1 16 0v1"/><path d="M4 13a2 2 0 0 1 2-2h1v6H6a2 2 0 0 1-2-2zM20 13a2 2 0 0 0-2-2h-1v6h1a2 2 0 0 0 2-2z"/><path d="M18 17c0 2-2 3-5 3h-1"/><circle cx="12" cy="10" r="2.6"/><path d="M8.8 16.2a4.2 4.2 0 0 1 6.4 0"/>',
    "send": '<path d="M22 2L11 13"/><path d="M22 2l-7 20-4-9-9-4z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>', "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "up": '<path d="M12 19V5M5 12l7-7 7 7"/>', "back": '<path d="M19 12H5M12 19l-7-7 7-7"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>', "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
}
WA_PATH = "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"
def ic(n):
    if n == "wa": return f'<svg class="i i-wa" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="{WA_PATH}"/></svg>'
    return _ic(n)
def _ic(n): return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</g></svg>'

# ---------------------------------------------------------------- цены
ROOMY = {"tarakany", "klopy", "blohi", "muravi", "mol", "kozheed", "mokricy", "cheshuynicy", "muhi", "krysy", "myshi"}
def pest_from(p):
    if p["price"] == "gel": return MIN_GEL
    if p["price"] == "plot": return MIN_PLOT
    return MIN_GRID
def from_txt(kind_or_p):
    k = kind_or_p if isinstance(kind_or_p, str) else kind_or_p["price"]
    if k == "plot": return f"от {fmt(MIN_PLOT)} ₸ за сотку"
    if k == "biz": return BIZ_FROM
    if k == "gel": return f"от {fmt(MIN_GEL)} ₸"
    return f"от {fmt(MIN_GRID)} ₸"
def price_table(tariffs=None, cap=""):
    ts = [t for t in TARIFFS if not tariffs or t["slug"] in tariffs]
    head = "".join(f'<th scope="col">{E(t["name"])}</th>' for t in ts)
    rows = ""
    for i, s in enumerate(SIZES):
        cells = "".join(f'<td>{fmt(t["p"][i])} ₸{"/м²" if i == 6 else ""}</td>' for t in ts)
        rows += f'<tr><th scope="row"><span class="sz-l">{E(s)}</span><span class="sz-s">{E(SIZES_SHORT[i])}</span></th>{cells}</tr>'
    subs = "".join(f'<p><b>{E(t["name"])}.</b> {E(t["sub"])}</p>' for t in ts)
    return (f'<div class="tw"><table class="pt"><caption>{E(cap or "Квартиры и дома, цена от, тенге")}</caption><thead><tr><th scope="col">Площадь</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<div class="pt-n">{subs}</div>')
def plot_table():
    rows = "".join(f'<tr><th scope="row">{E(a)}</th><td>от {fmt(b)} ₸</td></tr>' for a, b in PLOT)
    return f'<div class="tw"><table class="pt pt-s"><caption>Участки и дачи, цена за сотку</caption><thead><tr><th scope="col">Площадь участка</th><th scope="col">За 1 сотку</th></tr></thead><tbody>{rows}</tbody></table></div>'
def biz_table():
    rows = "".join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a, b, c, d in BIZ)
    return (f'<div class="tw"><table class="pt"><caption>Предприятия, склады, кафе и офисы</caption><thead><tr><th scope="col">Площадь</th><th scope="col">Разово</th>'
            f'<th scope="col">4 раза в год</th><th scope="col">Ежемесячно</th></tr></thead><tbody>{rows}</tbody></table></div>')

def calc_html():
    opts_t = "".join(f'<option value="{i}">{E(t["name"])}</option>' for i, t in enumerate(TARIFFS))
    opts_s = "".join(f'<option value="{i}">{E(s)}</option>' for i, s in enumerate(SIZES[:6])) + '<option value="6">Больше 120 м²</option>'
    return f'''<form class="calc" id="calc" onsubmit="return false">
<h3 class="h3">Калькулятор стоимости</h3>
<label>Вид обработки<select name="t">{opts_t}</select></label>
<label>Помещение<select name="s">{opts_s}</select></label>
<label class="calc-a" hidden>Площадь, м²<input name="a" type="number" min="121" max="5000" value="150" inputmode="numeric"></label>
<p class="calc-r">Ориентир: <output name="r">от {fmt(TARIFFS[0]["p"][0])} ₸</output></p>
<p class="calc-n">Итог специалист называет после осмотра, до начала работ.</p>
<a class="btn btn-g calc-w" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}<span>Отправить расчёт в WhatsApp</span></a>
</form>'''

# ---------------------------------------------------------------- общие блоки
def logo():
    return (f'<a class="logo" href="/" aria-label="{BRAND} — на главную"><img src="{V("/assets/img/logo-44.webp")}" srcset="{V("/assets/img/logo-88.webp")} 2x" width="{LOGO_W}" height="44" alt="{BRAND}"></a>')
NAV = [("/uslugi/", "Услуги"), ("/ceny/", "Цены"), ("/pest-kontrol/", "Бизнесу"), ("/licenziya/", "Лицензия"), ("/o-kompanii/", "О компании"), ("/kontakty/", "Контакты")]
def header(cur):
    nav = "".join(f'<a href="{u}"{" aria-current=page" if cur.startswith(u) else ""}>{t}</a>' for u, t in NAV)
    return f'''<header class="hd"><div class="w hd-in">{logo()}
<nav class="nav" aria-label="Основное меню">{nav}</nav>
<div class="hd-r"><a class="hd-tel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>{wa_a(WA_HELLO, "btn btn-g btn-s hd-wa", "WhatsApp")}
<a class="hd-ic" href="tel:{PHONE_TEL}" aria-label="Позвонить">{ic("tel")}</a>
<button class="hd-ic burger" type="button" aria-label="Меню" aria-expanded="false" aria-controls="drawer">{ic("menu")}</button></div></div></header>
<div class="drawer" id="drawer" hidden><div class="dr-in"><button class="hd-ic dr-x" type="button" data-close aria-label="Закрыть меню">{ic("x")}</button>
<nav aria-label="Меню">{"".join(f'<a href="{u}">{t}</a>' for u, t in [("/", "Главная")] + NAV + [("/goroda/", "Города и районы"), ("/voprosy/", "Вопросы"), ("/prilozhenie/", "Скачать приложение")])}</nav>
<div class="dr-b">{tel_a()}{wa_a(WA_HELLO)}</div></div></div>'''

def footer():
    pests = "".join(f'<a href="/{p["slug"]}/">{E(p["name"])}</a>' for p in PESTS[:10])
    svcs = "".join(f'<a href="/{s["slug"]}/">{E(s.get("short", s["name"]))}</a>' for s in SERVICES)
    dists = "".join(f'<a href="/almaty/{d[0]}/">{E(d[1])}</a>' for d in DISTRICTS)
    return f'''<footer class="ft"><div class="w">
<div class="ft-g">
<div class="ft-c ft-b">{logo()}<p>Санитарная служба: дезинфекция, дезинсекция и дератизация в Алматы и по всему Казахстану.</p>
<p><a class="ft-tel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><br><a href="{wa()}" target="_blank" rel="noopener">WhatsApp</a></p>
<p>{E(COMPANY["address"])}</p>
<a class="btn btn-k btn-s ft-app" href="/prilozhenie/" data-install>Скачать приложение</a></div>
<div class="ft-c"><p class="ft-h">Вредители</p>{pests}</div>
<div class="ft-c"><p class="ft-h">Услуги</p>{svcs}<a href="/ceny/">Цены</a></div>
<div class="ft-c"><p class="ft-h">Алматы</p>{dists}<a href="/goroda/">Другие города</a></div>
</div>
<div class="ft-l"><p>{E(COMPANY["legal"])}, БИН {COMPANY["bin"]}. Лицензия № {LICENSES[0]["no"]} от {LICENSES[0]["date"]}.</p>
<p><a href="/licenziya/">Лицензии</a><a href="/o-kompanii/">О компании</a><a href="/voprosy/">Вопросы</a><a href="/kontakty/">Контакты</a><a href="/politika-konfidencialnosti/">Политика конфиденциальности</a></p>
<p class="ft-dev">Разработка и продвижение <a href="{DEV[1]}" target="_blank" rel="noopener">{DEV[0]}</a></p></div>
</div></footer>'''

CHAT_Q = ["Сколько стоит обработка квартиры?", "Как избавиться от клопов?", "Безопасно ли для детей?", "Нужна обработка для кафе"]
def floats(inner):
    back = f'<button class="fl-b" type="button" data-back aria-label="Назад">{ic("back")}</button>' if inner else ""
    q = "".join(f'<button type="button">{E(x)}</button>' for x in CHAT_Q)
    return (f'''<div class="fl">{back}<button class="fl-b fl-up" type="button" data-up aria-label="Наверх" hidden>{ic("up")}</button></div>
<div class="fab"><a class="fab-b fab-wa" href="{wa()}" target="_blank" rel="noopener" aria-label="Написать в WhatsApp">{ic("wa")}</a>
<a class="fab-b fab-tel" href="tel:{PHONE_TEL}" aria-label="Позвонить {PHONE_DISPLAY}">{ic("tel")}</a>
<button class="fab-b fab-chat" type="button" data-chat aria-label="Онлайн-менеджер: задать вопрос">{ic("head")}<span>Менеджер</span></button></div>
<template id="chat-t"><section class="chat" id="chat" role="dialog" aria-label="Онлайн-менеджер {BRAND}">
<div class="chat-h"><span class="chat-av">{ic("head")}</span><span class="chat-n"><b>Менеджер {BRAND}</b><small>ИИ-консультант, отвечает сразу</small></span><button class="chat-x" type="button" data-chat-x aria-label="Закрыть чат">{ic("x")}</button></div>
<div class="chat-l" aria-live="polite"></div>
<div class="chat-q">{q}</div>
<form class="chat-f"><label class="sr" for="cq">Ваш вопрос</label><input id="cq" name="q" autocomplete="off" placeholder="Напишите вопрос" maxlength="600"><button type="submit" aria-label="Отправить">{ic("send")}</button></form>
<a class="chat-w" href="{wa()}" target="_blank" rel="noopener">{ic("wa")}<span>Написать специалисту в WhatsApp</span></a>
</section></template>''')

def crumbs(cr):
    if not cr: return ""
    items = [("/", "Главная")] + cr
    h = '<nav class="cr" aria-label="Навигация"><ol>' + "".join(
        f'<li><a href="{u}">{E(t)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{E(t)}</li>' for i, (u, t) in enumerate(items)) + "</ol></nav>"
    return h

def sec(title, inner, sid="", sub="", cls="", h="h2"):
    return (f'<section class="sec {cls}"{f" id={sid}" if sid else ""}><div class="w">'
            + (f'<div class="sh"><{h} class="h2">{title}</{h}>{f"<p>{sub}</p>" if sub else ""}</div>' if title else "") + inner + "</div></section>")

def s1(t): return t.split('. ')[0].rstrip('.')
def short_box(text):
    text = text[0].upper() + text[1:] if text and text[0] != "<" else text
    return f'<div class="kr"><p class="kr-h">Коротко</p><p>{text}</p></div>'

def pest_list(items=None, grouped=True):
    items = items or PESTS
    def row(p): return f'<li><a href="/{p["slug"]}/"><span>{E(p["name"])}</span><b>{from_txt(p)}</b></a></li>'
    if not grouped: return '<ul class="pl">' + "".join(row(p) for p in items) + "</ul>"
    groups = [("Насекомые", "ins"), ("Грызуны", "rod"), ("Участок и дача", "plot")]
    out = ""
    for t, g in groups:
        ps = [p for p in items if p["grp"] == g]
        if ps: out += f'<div class="pg"><h3 class="h3">{t}</h3><ul class="pl">{"".join(row(p) for p in ps)}</ul></div>'
    svc = [s for s in SERVICES if s["slug"] in ("dezinfekciya", "obrabotka-ot-pleseni", "udalenie-zapahov", "ozonirovanie", "dezinfekciya-posle-umershego")]
    out += '<div class="pg"><h3 class="h3">Микробы, плесень, запахи</h3><ul class="pl">' + "".join(
        f'<li><a href="/{s["slug"]}/"><span>{E(s.get("short", s["name"]))}</span><b>{from_txt(s["price"])}</b></a></li>' for s in svc) + "</ul></div>"
    return f'<div class="pgs">{out}</div>'

def svc_cards(items=None):
    full = items is None
    items = items or SERVICES
    extra = '<a class="sc-i sc-k" href="/ceny/"><span class="sc-t">Прайс и калькулятор</span><span class="sc-s">все цены: квартиры, участки, бизнес</span><span class="sc-p">Открыть цены</span></a>' if full else ""
    return '<div class="sc">' + "".join(
        f'<a class="sc-i" href="/{s["slug"]}/"><span class="sc-t">{E(s["name"])}</span><span class="sc-s">{E(s["sub"])}</span><span class="sc-p">{from_txt(s["price"])}</span></a>' for s in items) + extra + "</div>"

def obj_links(items=None):
    items = items or OBJECTS
    return '<div class="ol">' + "".join(f'<a href="/{o[0]}/"><span>{E(o[1])}</span>{ic("arrow")}</a>' for o in items) + "</div>"

def methods_html():
    return '<div class="mt">' + "".join(f'<div class="mt-i"><h3 class="h3">{E(a)}</h3><p>{E(b)}</p></div>' for a, b in METHODS) + "</div>"
def steps_html():
    return '<div class="st">' + "".join(f'<div class="st-i"><h3 class="h3">{E(a)}</h3><p>{E(b)}</p></div>' for a, b in STEPS) + "</div>"
def rows_html(items, cls="rw"):
    return f'<ul class="{cls}">' + "".join(f"<li>{E(x)}</li>" for x in items) + "</ul>"
def faq_html(faq):
    return '<div class="fq">' + "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq) + "</div>"

def team_html():
    out = ""
    for t in TEAM:
        b = f"/assets/img/team-{t['slug']}"
        out += (f'<figure class="tm-i"><img src="{V(b + "-480.webp")}" srcset="{V(b + "-480.webp")} 480w, {V(b + "-720.webp")} 720w" sizes="(min-width: 900px) 360px, 90vw" '
                f'width="480" height="640" loading="lazy" alt="{E(t["name"])}, {E(t["role"].lower())} {BRAND}"><figcaption><b>{E(t["name"])}</b><span>{E(t["role"])}</span><p>{E(t["text"])}</p></figcaption></figure>')
    return f'<div class="tm">{out}</div>'

def lic_html():
    out = ""
    for l in LICENSES:
        imgs = "".join(f'<a href="{V(f"/assets/img/{n}-560.webp")}" target="_blank" rel="noopener"><img src="{V(f"/assets/img/{n}-400.webp")}" width="400" height="563" loading="lazy" alt="{E(l["title"])}, страница {i + 1}"></a>' for i, n in enumerate(l["imgs"]))
        out += (f'<article class="lc-i"><div class="lc-im">{imgs}</div><div class="lc-t"><h3 class="h3">{E(l["title"])}</h3>'
                f'<p>№ {E(l["no"])} от {E(l["date"])}</p><p class="mut">Выдана: {E(COMPANY["legal"])}, БИН {COMPANY["bin"]}. Лицензиар: {E(l["by"])}.</p>'
                + (f'<p><a class="lnk" href="{V("/assets/docs/licenziya-KZ30LAM00001599.pdf")}" target="_blank" rel="noopener">{ic("doc")}Открыть PDF</a></p>' if l["no"] == "KZ30LAM00001599" else "")
                + '<p class="mut">Подлинность проверяется на портале elicense.kz по номеру лицензии.</p></div></article>')
    return f'<div class="lc">{out}</div>'

def reviews_html():
    if not REVIEWS: return ""
    items = "".join(f'<blockquote class="rv-i"><p>{E(r["text"])}</p><footer>{E(r["name"])}{f'<span>{E(r["where"])}</span>' if r.get("where") else ""}</footer></blockquote>' for r in REVIEWS)
    return sec("Отзывы клиентов", f'<div class="rv">{items}</div>', sid="otzyvy", sub="Ответы клиентов в WhatsApp, когда мы спрашиваем, как обстановка после обработки.")

def geo_html(cur=""):
    d = "".join(f'<a href="/almaty/{s}/"{" aria-current=page" if cur == s else ""}>{E(n)}</a>' for s, n, *_ in DISTRICTS)
    c = "".join(f'<a href="/goroda/{s}/"{" aria-current=page" if cur == s else ""}>{E(n)}</a>' for s, n, *_ in CITIES)
    return f'<div class="geo"><div><h3 class="h3">Районы Алматы</h3><div class="gl">{d}</div></div><div><h3 class="h3">Города Казахстана</h3><div class="gl">{c}</div></div></div>'

def cta(msg=WA_HELLO, title="Расскажите, кто беспокоит — назовём цену"):
    return f'''<section class="sec"><div class="w"><div class="cta"><div><h2 class="h2">{title}</h2><p>Звоните или пишите в WhatsApp: вид вредителя, объект, площадь и адрес. {E(COMPANY["legal"])}, лицензия № {LICENSES[0]["no"]}.</p></div>
<div class="cta-b">{tel_a("btn btn-w")}{wa_a(msg)}</div></div></div></section>'''

def search_html(big=True):
    return f'''<form class="srch{" srch-l" if big else ""}" role="search" action="/uslugi/" onsubmit="return false">
<label class="sr" for="q">Поиск по услугам</label>{ic("search")}
<input id="q" name="q" type="search" autocomplete="off" placeholder="Кто беспокоит? Например, клопы" aria-controls="q-r" aria-autocomplete="list">
<ul class="srch-r" id="q-r" role="listbox" hidden></ul></form>'''

# ---------------------------------------------------------------- schema
ORG_ID = SITE_URL + "/#org"
def org():
    return {"@type": ["LocalBusiness", "ProfessionalService"], "@id": ORG_ID, "name": BRAND, "legalName": COMPANY["legal"], "taxID": COMPANY["bin"],
            "url": SITE_URL + "/", "telephone": PHONE_TEL, "logo": SITE_URL + "/assets/icon-512.png", "image": SITE_URL + "/assets/og.png",
            "priceRange": f"{fmt(MIN_GEL)}–{fmt(TARIFFS[1]['p'][5])} ₸", "currenciesAccepted": "KZT",
            "address": {"@type": "PostalAddress", "streetAddress": COMPANY["street"], "addressLocality": "Алматы", "postalCode": COMPANY["postal"], "addressRegion": "Алматы", "addressCountry": "KZ"},
            "hasMap": COMPANY["map"],
            "areaServed": [{"@type": "City", "name": "Алматы"}, {"@type": "Country", "name": "Казахстан"}],
            "knowsAbout": ["дезинфекция", "дезинсекция", "дератизация", "фумигация", "озонирование", "акарицидная обработка"],
            "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "license", "name": f"{l['title']} № {l['no']} от {l['date']}",
                               "recognizedBy": {"@type": "GovernmentOrganization", "name": l["by"]}} for l in LICENSES],
            "employee": [{"@type": "Person", "name": t["name"], "jobTitle": t["role"]} for t in TEAM],
            "sameAs": []}
def service_ld(name, url, desc, low, area="Алматы"):
    return {"@type": "Service", "name": name, "serviceType": name, "url": url, "description": desc, "provider": {"@id": ORG_ID},
            "areaServed": {"@type": "City" if area != "Казахстан" else "Country", "name": area},
            "offers": {"@type": "Offer", "priceCurrency": "KZT", "price": str(low), "priceSpecification": {"@type": "PriceSpecification", "minPrice": low, "priceCurrency": "KZT"}, "url": url}}
def faq_ld(faq): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

# ---------------------------------------------------------------- страница
CSS = (ROOT / "src" / "styles.css").read_text(encoding="utf-8")
def minify(s):
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S); s = re.sub(r"\s*\n\s*", "", s)
    return re.sub(r"\s*([{};,>])\s*", r"\1", s).replace(";}", "}")
LOGO_W = 0
def gtag():
    # можно несколько тегов через запятую: контейнер рекламы и контейнер аналитики
    ids = [x.strip() for x in TAG_ID.split(",") if x.strip()]
    if not ids: return ""
    out = "".join(f'<script async src="https://www.googletagmanager.com/gtm.js?id={i}"></script>\n' if i.startswith("GTM-")
                  else f'<script async src="https://www.googletagmanager.com/gtag/js?id={i}"></script>\n' for i in ids)
    cfg = "".join(f"gtag('config','{i}');" for i in ids if not i.startswith("GTM-"))
    return out + f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());{cfg}</script>\n"
def conv_js():
    if not (GADS_ID and GADS_LABEL): return ""
    s = ("<script>function gtag_report_conversion(url){var d=false;var cb=function(){if(d)return;d=true;if(typeof(url)!='undefined'){window.location=url;}};"
         f"if(typeof gtag==='function'){{gtag('event','conversion',{{'send_to':'{GADS_ID}/{GADS_LABEL}','value':1.0,'currency':'USD','event_callback':cb}});}}setTimeout(cb,800);return false;}}")
    if GADS_WA_LABEL: s += f"function gtag_report_wa(){{if(typeof gtag==='function')gtag('event','conversion',{{'send_to':'{GADS_ID}/{GADS_WA_LABEL}'}});}}"
    return s + "</script>\n"

# превью-баннер для каждой страницы: крупное слово + короткая строка + цена
OGL = []
def og_slug(path): return "home" if path == "/" else path.strip("/").replace("/", "--")
def og_text(path):
    k = path.strip("/")
    for p in PESTS:
        if k == p["slug"]: return p["name"], ("Выведение в Алматы" if k.startswith("vyvedenie") else "Уничтожение в Алматы"), from_txt(p)
    for x in SERVICES:
        if k == x["slug"]: return x.get("short", x["name"]), "Алматы и весь Казахстан", from_txt(x["price"])
    for o in OBJECTS:
        if k == o[0]: return o[1], "Дезинсекция и дезинфекция", (f"от {fmt(MIN_GRID)} ₸" if o[0] in ("obrabotka-kvartiry", "obrabotka-doma", "obrabotka-avtotransporta") else BIZ_FROM)
    for d in DISTRICTS:
        if k == f"almaty/{d[0]}": return d[1].replace(" район", ""), "район Алматы, дезинфекция", f"от {fmt(MIN_GEL)} ₸"
    for c in CITIES:
        if k == f"goroda/{c[0]}": return c[1], "Дезинфекция и дезинсекция", f"от {fmt(MIN_GRID)} ₸"
    return {"": ("Дезинфекция", "Алматы и весь Казахстан", f"от {fmt(MIN_GEL)} ₸"), "ceny": ("Цены", "Прайс и калькулятор", f"от {fmt(MIN_GEL)} ₸"),
            "uslugi": ("Все услуги", "Санитарная служба в Алматы", f"от {fmt(MIN_GEL)} ₸"), "licenziya": ("Лицензии", "Минздрав РК", ""),
            "o-kompanii": ("О компании", "Санитарная служба в Алматы", ""), "kontakty": ("Контакты", PHONE_DISPLAY, ""),
            "voprosy": ("Вопросы", "Цены, подготовка, безопасность", ""), "prilozhenie": ("Приложение", "Sanitex на вашем телефоне", ""), "goroda": ("Города", "Алматы и весь Казахстан", ""), "politika-konfidencialnosti": ("Ваши данные", "Политика конфиденциальности", "")}.get(k, (BRAND, "Санитарная служба", ""))
def og_img(path):
    f = f"/assets/og/{og_slug(path)}.jpg"
    return V(f) if (ROOT / f.lstrip("/")).exists() else "/assets/og.png?v=1"
TITLES = {}  # названия страниц для панели статистики

def page(path, title, desc, body, ld=(), cr=None, prio="0.7", noindex=False, h1=None):
    TITLES[path] = title.split(" — ")[0].split(" | ")[0]
    url = SITE_URL + path
    graph = [org(), {"@type": "WebSite", "@id": SITE_URL + "/#site", "url": SITE_URL + "/", "name": BRAND, "inLanguage": "ru", "publisher": {"@id": ORG_ID}}]
    if cr: graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": SITE_URL + u} for i, (u, t) in enumerate([("/", "Главная")] + cr)]})
    graph += list(ld)
    assert len(title) <= 70, (len(title), title)
    assert 70 <= len(desc) <= 170, (len(desc), desc)
    doc = f'''<!doctype html>
<html lang="ru">
<head>
{gtag()}<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
{f'<meta name="google-site-verification" content="{GSC_META}">' if GSC_META else ""}
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_KZ"><meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}{og_img(path)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="KZ-75"><meta name="geo.placename" content="Алматы">
<link rel="icon" href="{V("/assets/favicon.ico")}" sizes="any"><link rel="icon" href="{V("/assets/favicon-32.png")}" type="image/png"><link rel="apple-touch-icon" href="{V("/assets/apple-touch-icon.png")}">
<link rel="manifest" href="/site.webmanifest">
<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="{BRAND}"><meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="preload" href="/assets/fonts/onest-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/unbounded-cyrillic-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS_MIN}</style>
{conv_js()}<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
<body>
<a class="skip" href="#main">К содержимому</a>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
{floats(path != "/")}
<script>window.__S={SEARCH_JSON};window.__P={PRICE_JSON};window.__W="{WA_NUMBER}";window.__T="{PHONE_TEL}";window.__API="https://sanitex-blond.vercel.app"</script>
<script src="{V("/assets/app.js")}" defer></script>
</body>
</html>'''
    if GADS_ID and GADS_LABEL:
        doc = re.sub(r'<a ([^>]*?)href="tel:([^"]+)"', lambda m: f'<a {m.group(1)}href="tel:{m.group(2)}" onclick="return gtag_report_conversion(&#39;tel:{m.group(2)}&#39;)"', doc)
        if GADS_WA_LABEL:
            doc = re.sub(r'<a ([^>]*?)href="(https://wa\.me/[^"]+)"', lambda m: f'<a {m.group(1)}href="{m.group(2)}" onclick="gtag_report_wa()"', doc)
    out = DIST / "404.html" if path == "/404.html" else DIST / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")
    if not noindex:
        SITEMAP.append((path, prio)); OGL.append([og_slug(path), *og_text(path)])

def hero_inner(h1, lead, cr, short, btn_msg, aside=""):
    return f'''<section class="ph"><div class="w">{crumbs(cr)}<div class="ph-g{" ph-2" if aside else ""}"><div>
<h1 class="h1">{h1}</h1><p class="lead">{lead}</p>{short_box(short)}<div class="bt">{tel_a()}{wa_a(btn_msg)}</div></div>{aside}</div></div></section>'''

def price_aside(lines):
    rows = "".join(f'<li><span>{E(a)}</span><b>{E(b)}</b></li>' for a, b in lines)
    return f'<aside class="pa"><p class="pa-h">Цены</p><ul>{rows}</ul><a class="lnk" href="/ceny/">Весь прайс{ic("arrow")}</a></aside>'

# ---------------------------------------------------------------- главная
def build_home():
    h1 = "Дезинфекция, дезинсекция и дератизация в Алматы"
    lead = f"Санитарная служба {BRAND}: уничтожаем тараканов, клопов, блох, крыс и мышей, убираем плесень и запахи в квартирах, домах и на предприятиях. Алматы, область и весь Казахстан."
    short = (f"обработка 1-комнатной квартиры от насекомых — от {fmt(TARIFFS[0]['p'][1])} ₸, гелевая — от {fmt(MIN_GEL)} ₸, участок — от {fmt(MIN_PLOT)} ₸ за сотку, "
             f"бизнес — {BIZ_FROM}. Работаем по лицензии Минздрава РК № {LICENSES[0]['no']}.")
    hero = f'''<section class="hero"><div class="w hero-g"><div class="hero-t">
<h1 class="h1 h1-x">{h1}</h1><p class="lead">{lead}</p>{search_html()}
<div class="bt">{tel_a()}{wa_a(WA_HELLO)}</div>
<p class="hero-l">{E(COMPANY["legal"])}, <a href="/licenziya/">лицензия № {LICENSES[0]["no"]}</a> от {LICENSES[0]["date"]}</p></div>
<div class="hero-p"><img src="{V("/assets/img/hero-1100.webp")}" srcset="{V("/assets/img/hero-700.webp")} 700w, {V("/assets/img/hero-1100.webp")} 1100w, {V("/assets/img/hero-1400.webp")} 1400w" sizes="(min-width: 900px) 46vw, 92vw" width="1100" height="880" fetchpriority="high" alt="Специалисты {BRAND} с оборудованием для дезинфекции"></div></div>
<div class="w">{short_box(short)}</div></section>'''
    body = hero
    body += sec("Кто беспокоит", pest_list(), sid="vrediteli", sub="Выберите вредителя или задачу — на странице описание, подготовка и цена. Цены указаны от, для квартиры или комнаты.")
    body += sec("Цены на обработку квартир и домов", f'<div class="pr-g"><div>{price_table(["istrebitelnaya", "bez-zapaha", "gelevaya"], cap="Цена от, тенге — за объект")}</div>{calc_html()}</div><p class="mut pr-x">{E(PRICE_NOTE)} <a class="lnk" href="/ceny/">Все цены, участки и бизнес{ic("arrow")}</a></p>', sid="ceny")
    body += sec("Услуги", svc_cards(), sid="uslugi")
    body += sec("Как обрабатываем", methods_html(), sub="Метод подбираем под вредителя, площадь и помещение — где-то хватает геля, где-то нужен горячий туман.")
    body += sec("Где работаем", obj_links(), sub="Квартиры и частные дома, кафе, склады, гостиницы, производства и автотранспорт.")
    body += sec("Специалисты", team_html(), sid="komanda", sub="Выезжают на объекты сами — без посредников и субподрядчиков.")
    body += reviews_html()
    body += sec("Лицензии", lic_html(), sid="licenziya")
    body += sec("Как проходит заказ", steps_html())
    body += f'''<section class="sec"><div class="w"><div class="bz"><div><h2 class="h2">Для бизнеса и ОСИ</h2><p>Кафе, рестораны, магазины, склады, гостиницы, офисы, производства и подвалы домов. Договор, безналичный расчёт, обработка по графику и журнал для проверок. Цена — {BIZ_FROM}.</p>
<div class="bt">{wa_a("Здравствуйте! Нужен договор на санобработку для организации.", "btn btn-g", "Запросить договор")}<a class="btn btn-w" href="/pest-kontrol/">Подробнее</a></div></div></div></div></section>'''
    body += sec("Частые вопросы", faq_html(FAQ), sid="voprosy")
    body += sec("Алматы и весь Казахстан", geo_html(), sub="Основной город — Алматы, выезжаем в область, принимаем заявки из других городов.")
    body += cta()
    t = "Дезинфекция в Алматы — СЭС, цены от 2 700 ₸ | Sanitex"
    d = f"Дезинфекция, дезинсекция, дератизация в Алматы и по Казахстану: тараканы, клопы, крысы, плесень. Лицензия Минздрава, цены от {fmt(MIN_GEL)} ₸. {PHONE_DISPLAY}"
    page("/", t, d, body, ld=[faq_ld(FAQ), service_ld("Дезинфекция, дезинсекция и дератизация", SITE_URL + "/", d, MIN_GEL)], prio="1.0")

# ---------------------------------------------------------------- вредители
def build_pests():
    for i, p in enumerate(PESTS):
        url = f"/{p['slug']}/"; gen = p["gen"]; low = pest_from(p)
        svc = SV[p["svc"]]
        verb = p["slug"].split("-")[0]
        h1 = (f"Выведение {gen} в Алматы" if verb == "vyvedenie" else f"Уничтожение {gen} в Алматы")
        if p["key"] == "kroty": h1 = "Выведение кротов и сусликов в Алматы"
        if p["key"] == "pauki": h1 = "Уничтожение пауков и каракуртов в Алматы"
        if p["key"] == "osy": h1 = "Уничтожение ос и осиных гнёзд в Алматы"
        alt = p["alt"]
        if p["price"] == "plot":
            prices = price_aside([(a, f"от {fmt(b)} ₸") for a, b in PLOT[:4]])
            ptab = plot_table(); tars = ""
        else:
            tars = ["istrebitelnaya", "gelevaya", "kontrolnaya"] if p["price"] == "gel" else ["istrebitelnaya", "bez-zapaha", "kontrolnaya"]
            prices = price_aside([(SIZES[k], f"от {fmt(TARIFFS[0 if p['price'] != 'gel' else 4]['p'][k])} ₸") for k in (0, 1, 2, 3)])
            ptab = price_table(tars, cap=f"Цены на обработку от {gen}, от, тенге")
        short = (f"{alt[0]} {CITY_IN} — {from_txt(p)}{' за комнату' if p['key'] in ROOMY else ''}. {s1(p['how'])}. "
                 f"Работаем по лицензии № {LICENSES[0]['no']}, выезжаем по всем районам Алматы и области.")
        short = short[0].upper() + short[1:]
        lead = p["intro"]
        faq = p["faq"] + [
            (f"Сколько стоит {alt[0]} в Алматы?", f"{'Обработка участка' if p['price'] == 'plot' else 'Обработка комнаты до 20 м²'} — {from_txt(p)}. Цена зависит от площади и степени заражения, итог специалист называет после осмотра."),
            (f"Можно ли вызвать специалиста от {gen} в другой город?", "Да. Основной город — Алматы и область, по другим городам Казахстана принимаем заявки и согласуем выезд."),
        ]
        body = hero_inner(h1, lead, [("/uslugi/", "Услуги"), (f"/{svc['slug']}/", svc.get("short", svc["name"]))], short, f"Здравствуйте! Нужно {alt[0]}.", prices)
        body += sec(f"Признаки, что у вас {p['name'].lower()}", rows_html(p["signs"]))
        body += sec(f"Как проходит обработка от {gen}", f'<p class="tx">{E(p["how"])}</p>' + ("" if p["price"] == "plot" else methods_html()))
        body += sec(f"Цены на обработку от {gen}", ptab + f'<p class="mut">{E(PRICE_NOTE)}</p>')
        if p["grp"] != "plot": body += sec("Как подготовиться к обработке", rows_html(PREP))
        body += sec(f"Вопросы про {gen}", faq_html(faq))
        rel_o = [o for o in OBJECTS if p["key"] in o[4]][:6]
        if rel_o: body += sec(f"Обработка от {gen} на объектах", obj_links(rel_o))
        others = [q for q in PESTS if q["grp"] == p["grp"] and q is not p][:8]
        body += sec("Другие вредители", pest_list(others, grouped=False))
        body += cta(f"Здравствуйте! Нужно {alt[0]}.", f"Вызвать специалиста от {gen}")
        t = f"{h1.replace(' в Алматы', '')} в Алматы — {from_txt(p).replace(' за сотку', '/сотка')} | {BRAND}"
        if len(t) > 70: t = f"{h1} — {from_txt(p).replace(' за сотку', '/сотка')}"
        d = f"{alt[0].capitalize()} в Алматы и области — {from_txt(p)}. {s1(p['how'])}."
        if len(d) > 170: d = f"{alt[0].capitalize()} в Алматы и области — {from_txt(p)}. {svc['name']} по лицензии Минздрава РК, выезд по всем районам. {PHONE_DISPLAY}"
        page(url, t, d, body, ld=[service_ld(h1, SITE_URL + url, d, low), faq_ld(faq)], cr=[("/uslugi/", "Услуги"), (f"/{svc['slug']}/", svc.get("short", svc["name"])), (url, p["name"])], prio="0.9")

# ---------------------------------------------------------------- услуги
def build_services():
    for s in SERVICES:
        url = f"/{s['slug']}/"; alt = s["alt"]
        rel = [p for p in PESTS if p["svc"] == s["slug"]]
        if s["price"] == "plot":
            ptab = plot_table(); aside = price_aside([(a, f"от {fmt(b)} ₸") for a, b in PLOT[:4]]); low = MIN_PLOT
        elif s["price"] == "biz":
            ptab = biz_table(); aside = price_aside([(a, b) for a, b, *_ in BIZ[:4]]); low = 18
        else:
            ptab = price_table(["istrebitelnaya", "bez-zapaha", "profilakticheskaya"], cap=f"{s['name']}: цена от, тенге"); low = MIN_GRID
            aside = price_aside([(SIZES[k], f"от {fmt(TARIFFS[0]['p'][k])} ₸") for k in (0, 1, 2, 3)])
        h1 = f"{s['name']} в Алматы"
        short = f"{alt[0].capitalize()} {CITY_IN} — {from_txt(s['price'])}. {s1(s['lead'])}. Лицензия № {LICENSES[0]['no']}."
        faq = [(f"Сколько стоит {s['name'].lower()} в Алматы?", f"{from_txt(s['price']).capitalize()}. Точную цену специалист называет после осмотра объекта, до начала работ."),
               ("Как быстро приедет специалист?", "Позвоните или напишите в WhatsApp — согласуем ближайшее удобное время приезда специалиста."),
               ("Работаете с юрлицами?", "Да, по договору с ТОО и ИП, безналичный расчёт и закрывающие документы.")] + FAQ[4:6]
        body = hero_inner(h1, s["lead"], [("/uslugi/", "Услуги")], short, f"Здравствуйте! Нужна услуга: {s['name'].lower()}.", aside)
        body += sec(f"Как проходит {alt[0]}", "".join(f'<p class="tx">{E(x)}</p>' for x in s["body"]))
        if rel: body += sec(f"{s['name']}: от кого обрабатываем", pest_list(rel, grouped=False))
        body += sec(f"Цены: {s['name'].lower()}", ptab + f'<p class="mut">{E(PRICE_NOTE)}</p>')
        if s["price"] not in ("plot", "biz"): body += sec("Методы обработки", methods_html())
        if s["slug"] == "pest-kontrol": body += sec("Объекты", obj_links(OBJECTS[2:]))
        body += sec("Вопросы", faq_html(faq))
        body += sec("Другие услуги", svc_cards([x for x in SERVICES if x is not s][:6]))
        body += cta(f"Здравствуйте! Нужна услуга: {s['name'].lower()}.")
        pt = from_txt(s["price"]).replace(" за сотку", "/сотка").replace(" за м²", "/м²")
        t = f"{s['name']} в Алматы — {pt} | {BRAND}"
        if len(t) > 70: t = f"{s['name']} в Алматы — {pt}"
        d = f"{s['name']} в Алматы и по Казахстану — {from_txt(s['price'])}. {s1(s['lead'])}."
        if len(d) > 170: d = f"{s['name']} в Алматы и по Казахстану — {from_txt(s['price'])}. Лицензия Минздрава РК, договор для юрлиц. {PHONE_DISPLAY}"
        page(url, t, d, body, ld=[service_ld(h1, SITE_URL + url, d, low), faq_ld(faq)], cr=[("/uslugi/", "Услуги"), (url, s.get("short", s["name"]))], prio="0.9")

# ---------------------------------------------------------------- объекты
def build_objects():
    for slug, name, gen, text, keys in OBJECTS:
        url = f"/{slug}/"; ps = [PK[k] for k in keys]
        h1 = f"Дезинсекция и дезинфекция {gen} в Алматы"
        short = (f"обработка {gen} от {', '.join(p['gen'] for p in ps[:3])} и других вредителей — "
                 + (f"от {fmt(MIN_GRID)} ₸" if slug in ("obrabotka-kvartiry", "obrabotka-doma", "obrabotka-avtotransporta") else BIZ_FROM)
                 + f". {s1(text)}. Лицензия № {LICENSES[0]['no']}.")
        short = short[0].upper() + short[1:]
        biz = slug not in ("obrabotka-kvartiry", "obrabotka-doma", "obrabotka-avtotransporta")
        body = hero_inner(h1, text, [("/uslugi/", "Услуги")], short, f"Здравствуйте! Нужна обработка {gen}.",
                          price_aside([(a, b) for a, b, *_ in BIZ[:4]]) if biz else price_aside([(SIZES[k], f"от {fmt(TARIFFS[0]['p'][k])} ₸") for k in (0, 1, 2, 3)]))
        body += sec(f"Частые заявки: {name.lower() if name != 'Подвалы и ОСИ' else 'подвалы и ОСИ'}", pest_list(ps, grouped=False))
        body += sec("Цены", (biz_table() if biz else price_table(["istrebitelnaya", "bez-zapaha", "gelevaya"])) + f'<p class="mut">{E(PRICE_NOTE)}</p>')
        body += sec("Методы обработки", methods_html())
        body += sec("Как проходит заказ", steps_html())
        faq = [(f"Сколько стоит обработка {gen} в Алматы?", (f"{BIZ_FROM}, для небольших помещений — фиксированная цена по площади." if biz else f"От {fmt(MIN_GRID)} ₸ за комнату, 1-комнатная квартира — от {fmt(TARIFFS[0]['p'][1])} ₸.") + " Итог — после осмотра."),
               ("Можно провести обработку вечером или в выходные?", "Время согласуем при заявке. Для бизнеса подбираем время, когда объект не работает.")] + FAQ[4:6]
        body += sec("Вопросы", faq_html(faq))
        body += sec("Другие объекты", obj_links([o for o in OBJECTS if o[0] != slug][:8]))
        body += cta(f"Здравствуйте! Нужна обработка {gen}.")
        t = f"Обработка {gen} от вредителей в Алматы | {BRAND}"
        if len(t) > 70: t = f"Обработка {gen} от вредителей в Алматы"
        d = f"Дезинсекция, дератизация и дезинфекция {gen} в Алматы: {', '.join(p['name'].lower() for p in ps[:3])}. Лицензия Минздрава РК, цены {'от ' + fmt(MIN_GRID) + ' ₸' if not biz else BIZ_FROM}."
        page(url, t, d, body, ld=[service_ld(h1, SITE_URL + url, d, 18 if biz else MIN_GRID), faq_ld(faq)], cr=[("/uslugi/", "Услуги"), (url, name)], prio="0.8")

# ---------------------------------------------------------------- районы и города
TOP = ["tarakany", "klopy", "blohi", "krysy", "myshi", "muravi"]
def build_geo():
    for slug, name, loc, about in DISTRICTS:
        url = f"/almaty/{slug}/"
        h1 = f"Дезинфекция и дезинсекция {loc} Алматы"
        short = f"обработка квартиры {loc} — от {fmt(TARIFFS[0]['p'][1])} ₸ за 1-комнатную, гелевая — от {fmt(MIN_GEL)} ₸. Тараканы, клопы, блохи, грызуны, плесень. Лицензия № {LICENSES[0]['no']}."
        short = short[0].upper() + short[1:]
        body = hero_inner(h1, about + " Выезжаем по всему району, время согласуем при заявке.", [("/goroda/", "Города и районы")], short, f"Здравствуйте! Нужна обработка {loc} Алматы.",
                          price_aside([(SIZES[k], f"от {fmt(TARIFFS[0]['p'][k])} ₸") for k in (0, 1, 2, 3)]))
        body += sec(f"Частые заявки {loc}", pest_list([PK[k] for k in TOP], grouped=False))
        body += sec("Услуги", svc_cards(SERVICES[:6]))
        body += sec("Цены", price_table(["istrebitelnaya", "bez-zapaha", "gelevaya"]) + f'<p class="mut">{E(PRICE_NOTE)}</p>')
        faq = [(f"Выезжаете {loc}?", f"Да, по всему {name.replace('район', 'району').replace('ский', 'скому').replace('ий районуу', 'ий району')} и соседним районам Алматы."),
               (f"Сколько стоит вызвать СЭС {loc}?", f"1-комнатная квартира от насекомых — от {fmt(TARIFFS[0]['p'][1])} ₸, гелевая обработка — от {fmt(MIN_GEL)} ₸. Итог — после осмотра.")] + FAQ[4:6]
        faq[0] = (f"Выезжаете {loc}?", f"Да, выезжаем по всему району и в соседние районы Алматы, время согласуем при заявке.")
        body += sec("Вопросы", faq_html(faq))
        body += sec("Другие районы и города", geo_html(slug))
        body += cta(f"Здравствуйте! Нужна обработка {loc} Алматы.")
        t = f"СЭС {loc} Алматы — дезинфекция | {BRAND}"
        if len(t) > 70: t = f"Дезинфекция {loc} Алматы — {BRAND}"
        d = f"Дезинсекция, дератизация и дезинфекция {loc} Алматы: тараканы, клопы, блохи, крысы. Цены от {fmt(MIN_GEL)} ₸, лицензия Минздрава РК. {PHONE_DISPLAY}"
        page(url, t, d, body, ld=[service_ld(h1, SITE_URL + url, d, MIN_GEL), faq_ld(faq)], cr=[("/goroda/", "Города и районы"), (url, name)], prio="0.7")
    for slug, name, loc, region, near in CITIES:
        url = f"/goroda/{slug}/"
        h1 = f"СЭС {loc}: дезинфекция, дезинсекция, дератизация"
        if near:
            lead = f"{name} ({region}) — рядом с Алматы, выезжаем сюда так же, как по городу: квартиры, частные дома, дачи, кафе и склады."
            short = f"обработка {loc} — по прайсу Алматы, от {fmt(MIN_GRID)} ₸ за комнату и от {fmt(MIN_PLOT)} ₸ за сотку участка, выезд за город согласуем при заявке. Лицензия № {LICENSES[0]['no']}."
        else:
            lead = f"Принимаем заявки из города {name} ({region}): квартиры, дома, предприятия, склады. Объём работ, дату выезда специалиста и стоимость согласуем заранее."
            short = f"обработка {loc} — цены от {fmt(MIN_GRID)} ₸ за комнату, для бизнеса — {BIZ_FROM}, выезд согласуем заранее. Лицензия Минздрава РК № {LICENSES[0]['no']} действует на территории Казахстана."
        short = short[0].upper() + short[1:]
        body = hero_inner(h1, lead, [("/goroda/", "Города и районы")], short, f"Здравствуйте! Нужна обработка {loc}.",
                          price_aside([(SIZES[k], f"от {fmt(TARIFFS[0]['p'][k])} ₸") for k in (0, 1, 2)] + [("Бизнес", BIZ_FROM)]))
        body += sec(f"Вредители {loc}", pest_list([PK[k] for k in TOP + (["kleshchi"] if near else [])], grouped=False))
        body += sec("Услуги", svc_cards())
        faq = [(f"Работаете {loc}?", (f"Да, {name} рядом с Алматы — выезжаем по заявке." if near else f"Да, принимаем заявки {loc}: согласуем объём работ, дату и стоимость выезда специалиста.")),
               (f"Сколько стоит дезинсекция {loc}?", f"По прайсу — от {fmt(MIN_GRID)} ₸ за комнату, предприятия — {BIZ_FROM}. Стоимость выезда за пределы Алматы считаем при заявке."),
               ("Есть ли у вас лицензия?", FAQ[1][1])]
        body += sec("Вопросы", faq_html(faq))
        body += sec("Другие города", geo_html(slug))
        body += cta(f"Здравствуйте! Нужна обработка {loc}.")
        t = f"СЭС {loc} — дезинфекция и дезинсекция | {BRAND}"
        if len(t) > 70: t = f"СЭС {loc} — дезинфекция и дезинсекция"
        d = f"Дезинфекция, дезинсекция и дератизация {loc}: тараканы, клопы, грызуны, плесень. Лицензия Минздрава РК, цены от {fmt(MIN_GRID)} ₸. {PHONE_DISPLAY}"
        page(url, t, d, body, ld=[service_ld(f"Дезинфекция {loc}", SITE_URL + url, d, MIN_GRID, name), faq_ld(faq)], cr=[("/goroda/", "Города и районы"), (url, name)], prio="0.6")
    # индекс
    body = hero_inner("Города и районы", "Основной город — Алматы и все его районы. Выезжаем в Алматинскую область и принимаем заявки по всему Казахстану.", [], f"Алматы — 8 районов, ближайшие города области по прайсу Алматы, остальные города Казахстана — выезд по согласованию. Лицензия № {LICENSES[0]['no']}.", WA_HELLO)
    body += sec("", geo_html())
    body += cta()
    page("/goroda/", f"СЭС по районам Алматы и городам Казахстана | {BRAND}", f"Дезинфекция, дезинсекция и дератизация по районам Алматы, в Алматинской области и по городам Казахстана. Лицензия Минздрава РК. {PHONE_DISPLAY}", body, cr=[("/goroda/", "Города и районы")], prio="0.6")

# ---------------------------------------------------------------- прочие
def build_misc():
    # цены
    body = hero_inner("Цены на дезинфекцию и дезинсекцию в Алматы", "Прайс на обработку квартир и домов, участков и предприятий. Цены — минимальные, итог специалист называет после осмотра и до начала работ.", [("/ceny/", "Цены")],
                      f"комната — от {fmt(MIN_GRID)} ₸, 1-комнатная — от {fmt(TARIFFS[0]['p'][1])} ₸, гелевая обработка — от {fmt(MIN_GEL)} ₸, участок — от {fmt(MIN_PLOT)} ₸ за сотку, предприятия — {BIZ_FROM}.".capitalize(), "Здравствуйте! Хочу узнать цену обработки.")
    body += sec("Квартиры и частные дома", price_table(cap="Цена от, тенге — за объект"), sid="kvartiry")
    body += sec("Калькулятор", f'<div class="calc-w1">{calc_html()}</div>', sid="kalkulyator")
    body += sec("Участки и дачи", plot_table() + '<p class="mut">Обработка от клещей, комаров, ос, кротов, змей, гербицидная обработка.</p>', sid="uchastki")
    body += sec("Предприятия и организации", biz_table() + f'<p class="mut">Для юрлиц — договор и безналичный расчёт. Минимально — {BIZ_FROM}.</p>', sid="biznes")
    body += sec("От чего зависит цена", rows_html(["Вид вредителя и степень заражения", "Площадь и тип помещения", "Средство: со слабым запахом, без запаха или гель", "Нужна ли контрольная обработка", "Выезд за пределы Алматы"]))
    fq = [FAQ[0], FAQ[6], ("Платить до или после обработки?", "Порядок оплаты согласуем при заявке, для юрлиц — по договору.")]
    body += sec("Вопросы о цене", faq_html(fq))
    body += cta("Здравствуйте! Хочу узнать цену обработки.")
    offers = {"@type": "OfferCatalog", "name": "Прайс Sanitex", "itemListElement": [{"@type": "Offer", "name": f"{t['name']} обработка, {SIZES[1]}", "price": t["p"][1], "priceCurrency": "KZT"} for t in TARIFFS]}
    page("/ceny/", "Цены на дезинфекцию и дезинсекцию в Алматы 2026 | Sanitex", f"Прайс СЭС в Алматы: обработка квартиры от тараканов и клопов от {fmt(MIN_GRID)} ₸, гель от {fmt(MIN_GEL)} ₸, участок от {fmt(MIN_PLOT)} ₸/сотка. Калькулятор.", body,
         ld=[faq_ld(fq), {"@type": "WebPage", "name": "Цены", "mainEntity": offers}], cr=[("/ceny/", "Цены")], prio="0.9")
    # услуги — каталог
    body = hero_inner("Все услуги санитарной службы", "Выберите вредителя, услугу или объект. Если не нашли — напишите, подскажем.", [("/uslugi/", "Услуги")],
                      f"{len(PESTS)} видов вредителей, {len(SERVICES)} услуг, {len(OBJECTS)} типов объектов. Цены от {fmt(MIN_GEL)} ₸, лицензия № {LICENSES[0]['no']}.", WA_HELLO)
    body = body.replace('<div class="kr">', f'{search_html(False)}<div class="kr">', 1)
    body += sec("Вредители", pest_list()); body += sec("Услуги", svc_cards()); body += sec("Объекты", obj_links())
    body += cta()
    page("/uslugi/", f"Услуги СЭС в Алматы: все вредители и объекты | {BRAND}", f"Каталог услуг Sanitex: дезинсекция, дератизация, дезинфекция, фумигация, озонирование. Тараканы, клопы, крысы, плесень. Цены от {fmt(MIN_GEL)} ₸.", body, cr=[("/uslugi/", "Услуги")], prio="0.8")
    # лицензия
    body = hero_inner("Лицензии Sanitex", f"Обработку выполняет {COMPANY['legal']} по лицензиям государственного образца. Подлинность можно проверить на портале elicense.kz по номеру.", [("/licenziya/", "Лицензии")],
                      f"лицензия № {LICENSES[0]['no']} от {LICENSES[0]['date']} на дезинфекцию, дезинсекцию и дератизацию и лицензия № {LICENSES[1]['no']} от {LICENSES[1]['date']} на приобретение, хранение и использование ядов.".capitalize(), WA_HELLO)
    body += sec("Документы", lic_html()); body += cta()
    page("/licenziya/", f"Лицензия на дезинфекцию № {LICENSES[0]['no']} | {BRAND}", f"Лицензии {COMPANY['legal']} (Sanitex): дезинфекция, дезинсекция, дератизация № {LICENSES[0]['no']} и работа с ядами № {LICENSES[1]['no']}.", body, cr=[("/licenziya/", "Лицензии")], prio="0.6")
    # о компании
    body = hero_inner("О компании", f"{BRAND} — санитарная служба {COMPANY['legal']} из Алматы. Дезинфекция, дезинсекция, дератизация, фумигация и обработка участков для частных клиентов и бизнеса по всему Казахстану.", [("/o-kompanii/", "О компании")],
                      f"{COMPANY['legal']}, БИН {COMPANY['bin']}, {COMPANY['address']}. Лицензии № {LICENSES[0]['no']} и № {LICENSES[1]['no']}.", WA_HELLO)
    body += sec("Специалисты", team_html()); body += reviews_html(); body += sec("Лицензии", lic_html()); body += sec("Как проходит заказ", steps_html())
    body += sec("Реквизиты", f'<dl class="rq"><dt>Компания</dt><dd>{E(COMPANY["legal"])}</dd><dt>БИН</dt><dd>{COMPANY["bin"]}</dd><dt>Адрес</dt><dd>{E(COMPANY["postal"])}, {E(COMPANY["address"])}</dd><dt>Телефон</dt><dd><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></dd></dl>')
    body += cta()
    page("/o-kompanii/", f"О компании Sanitex — санитарная служба Алматы", f"Sanitex — {COMPANY['legal']}: специалисты, лицензии Минздрава РК, реквизиты. Дезинфекция и дезинсекция в Алматы и по Казахстану.", body, cr=[("/o-kompanii/", "О компании")], prio="0.6")
    # контакты
    hrs = ("Круглосуточно" if WORK_24 else HOURS)
    body = hero_inner("Контакты", "Позвоните или напишите в WhatsApp: расскажите, кто беспокоит, какой объект и площадь — назовём цену и согласуем время.", [("/kontakty/", "Контакты")],
                      f"телефон и WhatsApp {PHONE_DISPLAY}, адрес: {COMPANY['address']}. Выезд по Алматы, области и Казахстану.".capitalize(), WA_HELLO)
    body += sec("", f'''<div class="ct"><div class="ct-i"><p class="ct-h">Телефон</p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div>
<div class="ct-i"><p class="ct-h">WhatsApp</p><a href="{wa()}" target="_blank" rel="noopener">Написать</a></div>
<div class="ct-i"><p class="ct-h">Адрес</p><a href="{COMPANY["map"]}" target="_blank" rel="noopener">{E(COMPANY["address"])}</a></div>
{f'<div class="ct-i"><p class="ct-h">Режим работы</p><p>{E(hrs)}</p></div>' if hrs else ""}
<div class="ct-i"><p class="ct-h">Где работаем</p><p>Алматы, Алматинская область, весь Казахстан</p></div></div>''')
    body += sec("Реквизиты", f'<dl class="rq"><dt>Компания</dt><dd>{E(COMPANY["legal"])}</dd><dt>БИН</dt><dd>{COMPANY["bin"]}</dd><dt>Лицензия</dt><dd>№ {LICENSES[0]["no"]} от {LICENSES[0]["date"]}</dd></dl>')
    page("/kontakty/", f"Контакты Sanitex — СЭС в Алматы, {PHONE_DISPLAY}", f"Телефон и WhatsApp Sanitex {PHONE_DISPLAY}. Адрес: {COMPANY['address']}. Дезинфекция по Алматы и Казахстану.", body, cr=[("/kontakty/", "Контакты")], prio="0.6")
    # вопросы
    allq = FAQ + [q for p in PESTS[:6] for q in p["faq"][:1]]
    body = hero_inner("Вопросы и ответы", "Цены, подготовка, безопасность, лицензия и работа с организациями.", [("/voprosy/", "Вопросы")], f"короче всего: цены от {fmt(MIN_GEL)} ₸, лицензия № {LICENSES[0]['no']}, Алматы и весь Казахстан, звонок или WhatsApp {PHONE_DISPLAY}.".capitalize(), WA_HELLO)
    body += sec("", faq_html(allq)); body += sec("Как подготовиться к обработке", rows_html(PREP)); body += cta()
    page("/voprosy/", f"Вопросы о дезинфекции и дезинсекции — {BRAND}", "Ответы Sanitex: сколько стоит вызвать СЭС в Алматы, как подготовить квартиру, нужна ли повторная обработка, безопасно ли для детей.", body, ld=[faq_ld(allq)], cr=[("/voprosy/", "Вопросы")], prio="0.5")
    # приложение
    body = hero_inner("Приложение Sanitex", "Установите приложение на телефон: иконка Sanitex на главном экране, онлайн-менеджер, цены и вызов специалиста в одно касание. Бесплатно, без Play Market и App Store.", [("/prilozhenie/", "Приложение")],
                      "приложение ставится прямо с сайта за пару секунд и почти не занимает места. Внутри всё, что на сайте: прайс, калькулятор, ИИ-менеджер, звонок и WhatsApp.", WA_HELLO)
    body = body.replace('<div class="bt">', f'<div class="bt"><button class="btn btn-g" type="button" data-install>Установить приложение</button>', 1)
    body += sec("Как установить", '''<div class="ap"><div class="ap-i"><h3 class="h3">Android</h3><p>Нажмите «Установить приложение» выше и подтвердите. Если кнопка не сработала: откройте меню браузера Chrome и выберите «Установить приложение» или «Добавить на главный экран».</p></div>
<div class="ap-i"><h3 class="h3">iPhone</h3><p>Откройте сайт в Safari, нажмите кнопку «Поделиться» внизу экрана и выберите «На экран Домой», затем «Добавить».</p></div>
<div class="ap-i"><h3 class="h3">Компьютер</h3><p>В Chrome или Edge нажмите значок установки в адресной строке справа или выберите в меню «Установить Sanitex».</p></div></div>''')
    body += sec("Что внутри", rows_html(["Онлайн-менеджер: ответит на вопросы и посчитает цену", "Прайс и калькулятор стоимости", "Звонок и WhatsApp в одно касание", "Все вредители, услуги, лицензии и контакты", "Открывается быстро, последние страницы доступны даже без интернета"]))
    body += cta()
    page("/prilozhenie/", f"Приложение Sanitex — дезинфекция в Алматы", "Установите приложение Sanitex на телефон: онлайн-менеджер, цены, калькулятор, звонок и WhatsApp. Бесплатно, прямо с сайта, без Play Market.", body, cr=[("/prilozhenie/", "Приложение")], prio="0.4")
    # политика конфиденциальности (нужна и для подключения WhatsApp через Meta — ссылку из подвала не убирать)
    tel_l = f'<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>'
    body = hero_inner("Политика конфиденциальности", f"Как {COMPANY['legal']} (Sanitex) получает, использует и хранит данные клиентов и посетителей сайта sanitex.kz.", [("/politika-konfidencialnosti/", "Политика конфиденциальности")],
                      POLICY_SHORT, WA_HELLO).replace('<h1 class="h1">', '<h1 class="h1 h1-l">', 1)
    body += sec("", '<div class="lg">' + "".join(
        f'<h2 class="h3">{E(t)}</h2>' + "".join(rows_html(x) if isinstance(x, list) else f'<p>{E(x).replace(E(PHONE_DISPLAY), tel_l)}</p>' for x in parts) for t, parts in POLICY)
        + f'<p class="mut">Действует с {POLICY_DATE}.</p></div>')
    page("/politika-konfidencialnosti/", f"Политика конфиденциальности — {BRAND}", f"Какие данные получает {COMPANY['legal']} (Sanitex), зачем они нужны, как отказаться от рекламных сообщений и удалить свои данные.", body, cr=[("/politika-konfidencialnosti/", "Политика конфиденциальности")], prio="0.2")
    body = hero_inner("Нет подключения к интернету", "Проверьте связь и обновите страницу. Позвонить можно и без интернета.", [], f"телефон и WhatsApp {PHONE_DISPLAY}.", WA_HELLO)
    page("/offline/", f"Нет связи — {BRAND}", "Нет подключения к интернету. Позвоните Sanitex по телефону или откройте страницу позже, когда связь восстановится.", body, noindex=True)
    # 404
    body = hero_inner("Страница не найдена", "Возможно, адрес изменился. Найдите нужную услугу через поиск или напишите нам.", [], f"Все услуги — на странице <a href=\"/uslugi/\">услуг</a>, цены — на странице <a href=\"/ceny/\">цен</a>.", WA_HELLO)
    body = body.replace('<div class="kr">', f'{search_html(False)}<div class="kr">', 1)
    page("/404.html", f"Страница не найдена — {BRAND}", "Страница не найдена. Перейдите в каталог услуг Sanitex или напишите нам в WhatsApp — подскажем, сколько стоит обработка.", body, noindex=True)

# ---------------------------------------------------------------- поиск и файлы
def search_index():
    idx = []
    for p in PESTS: idx.append({"n": p["name"], "s": from_txt(p), "u": f"/{p['slug']}/", "k": " ".join([p["name"], p["gen"], "сэс"] + p["alt"] + p["typo"])})
    for s in SERVICES: idx.append({"n": s["name"], "s": from_txt(s["price"]), "u": f"/{s['slug']}/", "k": " ".join([s["name"], s["sub"]] + s["alt"] + s["typo"])})
    for o in OBJECTS: idx.append({"n": f"Обработка: {o[1].lower()}", "s": "", "u": f"/{o[0]}/", "k": f"{o[1]} {o[2]}"})
    for d in DISTRICTS: idx.append({"n": d[1], "s": "Алматы", "u": f"/almaty/{d[0]}/", "k": d[1]})
    for c in CITIES: idx.append({"n": f"СЭС {c[2]}", "s": c[3], "u": f"/goroda/{c[0]}/", "k": c[1] + " " + c[2]})
    idx[:0] = [{"n": "Цены", "s": "прайс и калькулятор", "u": "/ceny/", "k": "цена цены стоимость прайс сколько стоит калькулятор тариф"},
            {"n": "Лицензия", "s": "документы", "u": "/licenziya/", "k": "лицензия документы сертификаты разрешение"},
            {"n": "СЭС Алматы — главная", "s": "", "u": "/", "k": "сэс санэпидстанция санэпидемстанция санстанция ses вызвать сэс алматы"}]
    return json.dumps(idx, ensure_ascii=False, separators=(",", ":"))

SW_JS = """const C = "sanitex-__VER__";
const CORE = ["/", "/offline/", "/ceny/", "/assets/app.js", "/assets/chat.json", "/assets/img/logo-44.webp", "/assets/img/logo-88.webp", "/assets/favicon-32.png"];
self.addEventListener("install", (e) => { e.waitUntil(caches.open(C).then((c) => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== C).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", (e) => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== location.origin || u.pathname.startsWith("/api/")) return;
  if (r.mode === "navigate") {
    e.respondWith(fetch(r).then((res) => { const cp = res.clone(); caches.open(C).then((c) => c.put(r, cp)); return res; })
      .catch(() => caches.match(r).then((m) => m || caches.match("/offline/"))));
    return;
  }
  if (u.pathname.startsWith("/assets/")) {
    e.respondWith(caches.match(r).then((m) => m || fetch(r).then((res) => { if (res.ok) { const cp = res.clone(); caches.open(C).then((c) => c.put(r, cp)); } return res; })));
  }
});
"""

def build_files():
    sm = "".join(f"<url><loc>{SITE_URL}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for p, pr in SITEMAP)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    # подтверждение Google Search Console — не удалять
    (DIST / "google99b361064e6172ac.html").write_text("google-site-verification: google99b361064e6172ac.html", encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /stats/\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    # панель статистики (не индексируется, в карту сайта не входит)
    (DIST / "stats").mkdir(parents=True, exist_ok=True)
    (DIST / "stats" / "index.html").write_text((ROOT / "src" / "stats.html").read_text(encoding="utf-8").replace("/*PAGES*/{}", json.dumps(TITLES, ensure_ascii=False)), encoding="utf-8")
    ic = lambda f, sz, purpose="any": {"src": V(f), "sizes": sz, "type": "image/png", "purpose": purpose}
    (DIST / "site.webmanifest").write_text(json.dumps({
        "id": "/", "name": f"{BRAND} — санитарная служба", "short_name": BRAND, "lang": "ru",
        "description": "Дезинфекция, дезинсекция и дератизация в Алматы и по всему Казахстану: цены, онлайн-менеджер, звонок и WhatsApp.",
        "start_url": "/?source=app", "scope": "/", "display": "standalone", "orientation": "portrait",
        "background_color": "#ffffff", "theme_color": "#ffffff", "categories": ["business", "lifestyle"],
        "icons": [ic("/assets/icon-192.png", "192x192"), ic("/assets/icon-512.png", "512x512"),
                  ic("/assets/icon-maskable-192.png", "192x192", "maskable"), ic("/assets/icon-maskable-512.png", "512x512", "maskable")],
        "shortcuts": [{"name": "Онлайн-менеджер", "short_name": "Менеджер", "url": "/?chat=1"},
                      {"name": "Цены и калькулятор", "short_name": "Цены", "url": "/ceny/"},
                      {"name": "Уничтожение тараканов", "short_name": "Тараканы", "url": "/unichtozhenie-tarakanov/"},
                      {"name": "Уничтожение клопов", "short_name": "Клопы", "url": "/unichtozhenie-klopov/"}]},
        ensure_ascii=False), encoding="utf-8")
    # service worker: страницы — сначала сеть, без сети — из кеша или страница «нет связи»; файлы — из кеша
    ver = hashlib.md5("".join(V(f) for f in ["/assets/app.js", "/assets/img/logo-44.webp", "/assets/favicon-32.png"]).encode() + TODAY.encode()).hexdigest()[:8]
    (DIST / "sw.js").write_text(SW_JS.replace("__VER__", ver), encoding="utf-8")
    L = [f"# {BRAND} — санитарная служба (sanitex.kz)", "",
         f"> {BRAND} ({COMPANY['legal']}, БИН {COMPANY['bin']}) — дезинфекция, дезинсекция, дератизация, фумигация, озонирование и обработка участков. Основной город — Алматы, работаем по всему Казахстану.", "",
         "## Контакты", f"- Телефон и WhatsApp: {PHONE_DISPLAY}", f"- Адрес: {COMPANY['address']}", f"- Сайт: {SITE_URL}/", "",
         "## Лицензии"] + [f"- {l['title']}: № {l['no']} от {l['date']}, выдал {l['by']}" for l in LICENSES] + ["",
         "## Цены (тенге, минимальные, итог после осмотра)"] + \
        [f"- {t['name']} обработка: " + ", ".join(f"{SIZES_SHORT[i]} — от {fmt(t['p'][i])}{' за м²' if i == 6 else ''}" for i in range(7)) for t in TARIFFS] + \
        ["- Участки: " + ", ".join(f"{a} — от {fmt(b)} за сотку" for a, b in PLOT), f"- Предприятия: {BIZ_FROM}", "",
         "## Специалисты"] + [f"- {t['name']} — {t['role']}" for t in TEAM] + ["",
         "## Вредители"] + [f"- [{p['name']}]({SITE_URL}/{p['slug']}/): {from_txt(p)}" for p in PESTS] + ["",
         "## Услуги"] + [f"- [{s['name']}]({SITE_URL}/{s['slug']}/): {s['lead']}" for s in SERVICES] + ["",
         "## Объекты"] + [f"- [{o[1]}]({SITE_URL}/{o[0]}/)" for o in OBJECTS] + ["",
         "## География", "- Районы Алматы: " + ", ".join(d[1] for d in DISTRICTS), "- Города: " + ", ".join(c[1] for c in CITIES), "",
         "## Частые вопросы"] + [f"- {q} {a}" for q, a in FAQ]
    (DIST / "llms.txt").write_text("\n".join(L) + "\n", encoding="utf-8")

def main():
    global CSS_MIN, LOGO_W, SEARCH_JSON, PRICE_JSON
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "assets", DIST / "assets")
    (DIST / "assets" / "app.js").write_text((ROOT / "src" / "app.js").read_text(encoding="utf-8"), encoding="utf-8")
    CSS_MIN = re.sub(r'url\((/assets/img/[^)]+)\)', lambda m: f'url({V(m.group(1))})', minify(CSS))
    import struct
    b = (ROOT / "assets/img/logo-44.webp").read_bytes()
    # ширина логотипа из заголовка webp (VP8X / VP8L / VP8)
    if b[12:16] == b"VP8X": LOGO_W = 1 + int.from_bytes(b[24:27], "little")
    elif b[12:16] == b"VP8L": LOGO_W = 1 + (int.from_bytes(b[21:25], "little") & 0x3FFF)
    else: LOGO_W = struct.unpack("<H", b[26:28])[0] & 0x3FFF
    SEARCH_JSON = search_index()
    PRICE_JSON = json.dumps({"t": [t["p"] for t in TARIFFS], "n": [t["name"] for t in TARIFFS], "s": SIZES}, ensure_ascii=False, separators=(",", ":"))
    build_home(); build_pests(); build_services(); build_objects(); build_geo(); build_misc(); build_files()
    from chat import build_chat
    build_chat(ROOT, DIST, globals())
    (ROOT / "src" / "og_list.json").write_text(json.dumps(OGL, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"ok: {len(SITEMAP)} страниц в sitemap")

if __name__ == "__main__":
    main()
