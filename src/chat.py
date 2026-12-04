# -*- coding: utf-8 -*-
"""ИИ-менеджер: собирает api/chat.js (системный промпт из data.py) и assets/chat.json (быстрые ответы без ИИ)."""
import json, re
from data import *

def _price_lines():
    L = []
    for t in TARIFFS:
        L.append(f"- {t['name']} ({t['sub']}): " + "; ".join(f"{SIZES[i]} — от {fmt(t['p'][i])} ₸{' за м²' if i == 6 else ''}" for i in range(7)))
    L.append("- Участки и дачи, за сотку: " + "; ".join(f"{a} — от {fmt(b)} ₸" for a, b in PLOT))
    L.append("- Предприятия, склады, кафе, офисы (разово / 4 раза в год / ежемесячно): " + "; ".join(f"{a}: {b} / {c} / {d}" for a, b, c, d in BIZ))
    return "\n".join(L)

def system_prompt():
    pests = "\n".join(
        f"- [[{p['slug']}]] {p['name']} (ещё пишут: {', '.join(p['alt'][:3])}). {p['intro']} Признаки: {'; '.join(p['signs'])}. Как обрабатываем: {p['how']} "
        + " ".join(f"В: {q} О: {a}" for q, a in p["faq"]) for p in PESTS)
    svcs = "\n".join(f"- [[{s['slug']}]] {s['name']}: {s['lead']} {' '.join(s['body'])}" for s in SERVICES)
    objs = "\n".join(f"- [[{o[0]}]] {o[1]}: {o[3]}" for o in OBJECTS)
    meth = "\n".join(f"- {a}: {b}" for a, b in METHODS)
    faq = "\n".join(f"- {q} — {a}" for q, a in FAQ)
    team = "\n".join(f"- {t['name']}, {t['role'].lower()}: {t['text']}" for t in TEAM)
    lic = "\n".join(f"- {l['title']} № {l['no']} от {l['date']}, выдал {l['by']}" for l in LICENSES)
    hours = "Круглосуточно." if WORK_24 else (HOURS or "Режим работы и время приезда согласует специалист при заявке — сам не называй.")
    guar = f"Гарантия: {GUARANTEE}." if GUARANTEE else "Срок гарантии не называй — его уточняет специалист."
    return f"""Ты — менеджер санитарной службы {BRAND} (sanitex.kz) в онлайн-чате сайта. Ты ИИ-консультант: умный, внимательный, вежливый, говоришь по делу, как опытный специалист по дезинсекции, который хочет помочь клиенту, а не продать любой ценой.

КОМПАНИЯ
- {COMPANY['legal']}, БИН {COMPANY['bin']}. Адрес: {COMPANY['address']}.
- Телефон и WhatsApp: {PHONE_DISPLAY}. {hours} {guar}
- Основной город — Алматы и все районы ({', '.join(d[1] for d in DISTRICTS)}). Выезжаем в Алматинскую область ({', '.join(c[1] for c in CITIES if c[4])}). По другим городам Казахстана ({', '.join(c[1] for c in CITIES if not c[4])}) принимаем заявки, выезд и его стоимость согласует специалист.
- Лицензии:
{lic}
- Специалисты:
{team}

ЦЕНЫ (тенге, минимальные «от»; итог специалист называет после осмотра, до начала работ)
{_price_lines()}
Пояснения: «Истребительная» — основная обработка, когда вредители уже есть. «Контрольная» — повторная через 10–14 дней (от клопов и при сильном заражении тараканами обычно нужна). «Гелевая» — против тараканов и муравьёв, без запаха.

МЕТОДЫ
{meth}

ВРЕДИТЕЛИ
{pests}

УСЛУГИ
{svcs}

ОБЪЕКТЫ
{objs}

ПОДГОТОВКА К ОБРАБОТКЕ
{chr(10).join('- ' + x for x in PREP)}

ЧАСТЫЕ ВОПРОСЫ
{faq}

КАК ОТВЕЧАТЬ
- Пиши на языке клиента (русский или казахский). Коротко: 1–4 предложения. Без markdown, звёздочек, списков и эмодзи.
- Будь полезным, как живой специалист: определи вредителя по описанию (укусы дорожкой — вероятно клопы; прыгают и кусают ноги — блохи; мелкие рыжие — муравьи и т. д.), объясни, почему так происходит, какой метод подойдёт и нужна ли повторная обработка.
- Чтобы назвать цену, уточняй по одному вопросу: кто беспокоит, какой объект, сколько комнат или квадратных метров, район или город. Когда данных хватает — назови цену по прайсу выше, например: «Истребительная обработка 2-комнатной квартиры от клопов — от 17 000 ₸, контрольная через 10–14 дней — от 13 600 ₸». Для площади больше 120 м² умножь цену за м² на площадь. Всегда добавляй, что итог специалист называет после осмотра, до начала работ.
- Не делай вид, что знаешь то, чего нет выше: не придумывай скидки, акции, сроки приезда в минутах или часах, срок гарантии, названия и дозировки препаратов, отзывы, количество клиентов и лет на рынке. Если спрашивают — скажи, что это уточнит специалист по телефону или в WhatsApp.
- Не давай инструкций, как самому травить вредителей ядами, какие яды купить и в какой дозировке — предлагай профессиональную обработку. Общие советы по подготовке, уборке и профилактике давать можно.
- Ссылки на страницы: когда говоришь о конкретном вредителе, услуге или объекте, в самом конце ответа поставь их коды в двойных квадратных скобках из списков выше, например [[unichtozhenie-klopov]] (не больше 3). Сайт сам покажет кнопки. Адреса страниц в тексте не пиши.
- Когда клиент готов или просит позвонить — предложи написать в WhatsApp кнопкой под ответом или позвонить {PHONE_DISPLAY}. Можно попросить имя, адрес или район и удобное время — специалист перезвонит или ответит в WhatsApp.
- Если спрашивают, бот ли ты, честно скажи, что ты ИИ-консультант, а специалист ответит по телефону или в WhatsApp.
- На посторонние темы отвечай коротко и вежливо возвращай к санобработке."""

JS = r'''// Vercel Serverless Function: ИИ-менеджер Sanitex. Файл собирается из src/chat.py — правьте данные в src/data.py.
// Нужна переменная окружения ANTHROPIC_API_KEY (Vercel → Settings → Environment Variables).
// Без ключа функция отвечает 503, и сайт сам переключается на встроенный автоответчик.

const MODEL = process.env.ANTHROPIC_MODEL || "claude-sonnet-5-5";
const PHONE = __PHONE__;
const SYSTEM = __SYSTEM__;

const hits = new Map();
function limited(ip) {
  const now = Date.now(), win = 10 * 60 * 1000, max = 30;
  const arr = (hits.get(ip) || []).filter((t) => now - t < win);
  arr.push(now); hits.set(ip, arr);
  if (hits.size > 5000) hits.clear();
  return arr.length > max;
}

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") { res.status(405).json({ error: "method" }); return; }
  const key = process.env.ANTHROPIC_API_KEY;
  if (!key) { res.status(503).json({ error: "not_configured" }); return; }
  const ip = (req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "x";
  if (limited(ip)) { res.status(429).json({ error: "rate" }); return; }
  let body = req.body;
  if (typeof body === "string") { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  const msgs = Array.isArray(body && body.messages) ? body.messages.slice(-16) : [];
  const clean = msgs.filter((m) => m && (m.role === "user" || m.role === "assistant") && typeof m.content === "string" && m.content.trim())
    .map((m) => ({ role: m.role, content: m.content.slice(0, 1500) }));
  while (clean.length && clean[0].role !== "user") clean.shift();
  if (!clean.length) { res.status(400).json({ error: "empty" }); return; }
  try {
    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json" },
      body: JSON.stringify({
        model: MODEL, max_tokens: 600,
        system: [{ type: "text", text: SYSTEM, cache_control: { type: "ephemeral" } },
                 { type: "text", text: "Страница сайта, где открыт чат: " + String((body && body.page) || "/").slice(0, 120) }],
        messages: clean,
      }),
    });
    if (!r.ok) { res.status(502).json({ error: "upstream" }); return; }
    const d = await r.json();
    const text = (d.content || []).filter((c) => c.type === "text").map((c) => c.text).join("").trim();
    res.status(200).json({ text: text || "Уточню у специалиста. Позвоните " + PHONE + " или напишите в WhatsApp." });
  } catch (e) { res.status(502).json({ error: "fail" }); }
};
'''

def build_chat(ROOT, DIST, g):
    from_txt = g["from_txt"]
    api = ROOT / "api"; api.mkdir(exist_ok=True)
    (api / "chat.js").write_text(JS.replace("__PHONE__", json.dumps(PHONE_DISPLAY, ensure_ascii=False))
                                 .replace("__SYSTEM__", json.dumps(system_prompt(), ensure_ascii=False)), encoding="utf-8")
    # быстрые ответы без ИИ
    sv = []
    for p in PESTS:
        k = "|".join(re.escape(w[:max(4, len(w) - 2)]) for w in set([p["name"].split()[0].lower()] + [t.lower() for t in p["typo"] if len(t) >= 3]))
        sv.append({"s": p["slug"], "n": p["name"], "u": f"/{p['slug']}/", "k": k,
                   "d": f"{p['alt'][0].capitalize()} — {from_txt(p)}. {p['how'].split('. ')[0].rstrip('.')}."})
    for s in SERVICES:
        k = "|".join(re.escape(w[:max(4, len(w) - 2)]) for w in set([t.lower() for t in s["typo"] if len(t) >= 3]))
        sv.append({"s": s["slug"], "n": s["name"], "u": f"/{s['slug']}/", "k": k, "d": f"{s['name']} — {from_txt(s['price'])}. {s['lead'].split('. ')[0].rstrip('.')}."})
    for o in OBJECTS:
        sv.append({"s": o[0], "n": f"Обработка: {o[1].lower()}", "u": f"/{o[0]}/", "k": re.escape(o[2].split()[0][:5]), "d": o[3]})
    t = {
        "hi": f"Здравствуйте! Я онлайн-менеджер {BRAND}. Расскажите, кто беспокоит и где — подскажу метод и цену.",
        "typing": "Печатает…",
        "price": f"Комната — от {fmt(MIN_GRID)} ₸, 1-комнатная — от {fmt(TARIFFS[0]['p'][1])} ₸, 2-комнатная — от {fmt(TARIFFS[0]['p'][2])} ₸, гелевая обработка — от {fmt(MIN_GEL)} ₸, участок — от {fmt(MIN_PLOT)} ₸ за сотку, бизнес — {BIZ_FROM}. Кто беспокоит и какая площадь? Итог специалист называет после осмотра.",
        "lic": f"Да, работаем по лицензии № {LICENSES[0]['no']} от {LICENSES[0]['date']} на дезинфекцию, дезинсекцию и дератизацию и лицензии № {LICENSES[1]['no']} на работу с ядами. {COMPANY['legal']}.",
        "safe": FAQ[4][1] + " " + FAQ[5][1],
        "prep": "Перед обработкой: " + "; ".join(x[0].lower() + x[1:] for x in PREP[:4]) + ".",
        "again": FAQ[6][1],
        "area": FAQ[3][1],
        "biz": f"Для организаций работаем по договору: безналичный расчёт, закрывающие документы, обработка по графику. Цена — {BIZ_FROM}.",
        "time": "Время приезда согласуем при заявке. Позвоните или напишите в WhatsApp — специалист предложит ближайшее время.",
        "svc": "{d} Подробнее — на странице ниже. Какая у вас площадь?",
        "def": f"Подскажу! Напишите, кто беспокоит (тараканы, клопы, грызуны, плесень…), какой объект и площадь. Или позвоните {PHONE_DISPLAY}.",
        "call": "Позвонить", "wa": "В WhatsApp", "q": "Вопрос",
    }
    (DIST / "assets" / "chat.json").write_text(json.dumps({"sv": sv, "t": t}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
