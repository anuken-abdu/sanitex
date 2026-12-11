(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var WA = "https://wa.me/" + (window.__W || "") + "?text=";


  /* ---------- отчёт о посетителях (Telegram и панель статистики) ---------- */
  var API = window.__API || "", T0 = Date.now(), sent = {}, MDL = "", OV = "";
  try { if (navigator.userAgentData && navigator.userAgentData.getHighEntropyValues) navigator.userAgentData.getHighEntropyValues(["model", "platformVersion"]).then(function (v) { MDL = (v && v.model) || ""; OV = (v && v.platformVersion) || ""; }).catch(function () {}); } catch (e) {}
  function hit(t) {
    try {
      if (!API || navigator.webdriver) return;
      var st = window.sessionStorage, ls = window.localStorage;
      if (t === "pv") { if (st.getItem("_h1")) return; st.setItem("_h1", "1"); ls.setItem("_h1n", String((+ls.getItem("_h1n") || 0) + 1)); }
      else { if (sent[t] && Date.now() - sent[t] < 60000) return; sent[t] = Date.now(); }
      var q = {}, u = new URLSearchParams(location.search);
      ["gclid", "gbraid", "wbraid", "utm_source", "utm_campaign", "utm_term", "utm_content", "mt", "source"].forEach(function (k) { var v = u.get(k); if (v) q[k] = v.slice(0, 80); });
      if (t === "pv") st.setItem("_h1q", JSON.stringify({ q: q, r: document.referrer || "" }));
      var first = {}; try { first = JSON.parse(st.getItem("_h1q") || "{}"); } catch (e) {}
      var data = JSON.stringify({ t: t, p: location.pathname, r: first.r || document.referrer || "", q: first.q || q, n: +ls.getItem("_h1n") || 1, d: t === "pv" ? 0 : Math.round((Date.now() - T0) / 1000), m: MDL.slice(0, 60), ov: OV.slice(0, 12), sw: screen.width, sh: screen.height, dpr: window.devicePixelRatio || 1, tp: navigator.maxTouchPoints || 0 });
      if (navigator.sendBeacon) navigator.sendBeacon(API + "/api/hit/", new Blob([data], { type: "text/plain;charset=UTF-8" }));
      else fetch(API + "/api/hit/", { method: "POST", headers: { "content-type": "text/plain;charset=UTF-8" }, body: data, keepalive: true });
    } catch (e) {}
  }
  // визит засчитывается только после действия живого человека: роботы и превью ссылок не попадают в отчёты
  (function () {
    var done = false, moves = 0, evs = ["scroll", "pointerdown", "touchstart", "keydown", "mousemove", "wheel"];
    function human(e) {
      if (done) return;
      if (e.type === "mousemove" && ++moves < 4) return;
      if (e.type === "scroll" && (window.scrollY || 0) < 30) return;
      if (Date.now() - T0 < 600) return;
      done = true; evs.forEach(function (n) { window.removeEventListener(n, human, true); });
      hit("pv");
    }
    evs.forEach(function (n) { window.addEventListener(n, human, { capture: true, passive: true }); });
  })();
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]"); if (!a) return;
    var h = a.getAttribute("href") || "";
    if (h.indexOf("tel:") === 0) hit("call"); else if (h.indexOf("wa.me") > -1) hit("wa");
  }, true);
  window.addEventListener("appinstalled", function () { hit("app"); });

  /* меню */
  var drawer = $("#drawer"), burger = $(".burger");
  if (drawer && burger) {
    var shut = function (f) { drawer.hidden = true; burger.setAttribute("aria-expanded", "false"); document.body.style.overflow = ""; if (f) burger.focus(); };
    burger.addEventListener("click", function () { drawer.hidden = false; burger.setAttribute("aria-expanded", "true"); document.body.style.overflow = "hidden"; $("[data-close]", drawer).focus(); });
    $("[data-close]", drawer).addEventListener("click", function () { shut(true); });
    drawer.addEventListener("click", function (e) { if (e.target === drawer) shut(true); });
    $$("a", drawer).forEach(function (a) { a.addEventListener("click", function () { shut(false); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !drawer.hidden) shut(true); });
  }

  /* назад и наверх */
  var up = $("[data-up]"), back = $("[data-back]");
  if (up) {
    var onS = function () { up.hidden = window.scrollY < 600; };
    window.addEventListener("scroll", onS, { passive: true }); onS();
    up.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
  }
  if (back) back.addEventListener("click", function () {
    if (document.referrer && document.referrer.indexOf(location.host) > -1 && history.length > 1) history.back();
    else { var cr = $$(".cr a"); location.href = cr.length ? cr[cr.length - 1].getAttribute("href") : "/"; }
  });

  /* поиск: понимает разные написания и опечатки */
  var norm = function (s) { return (s || "").toLowerCase().replace(/ё/g, "е").replace(/[^a-zа-я0-9әғқңөұүһі ]/g, " ").replace(/\s+/g, " ").trim(); };
  var lat = { a: "а", b: "б", v: "в", g: "г", d: "д", e: "е", z: "з", i: "и", k: "к", l: "л", m: "м", n: "н", o: "о", p: "п", r: "р", s: "с", t: "т", u: "у", f: "ф", h: "х", c: "ц", y: "ы" };
  var translit = function (s) { return s.replace(/sh/g, "ш").replace(/ch/g, "ч").replace(/zh/g, "ж").replace(/kh/g, "х").replace(/[a-z]/g, function (c) { return lat[c] || c; }); };
  var lev = function (a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    var m = [], i, j; for (i = 0; i <= a.length; i++) m[i] = [i];
    for (j = 0; j <= b.length; j++) m[0][j] = j;
    for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++)
      m[i][j] = Math.min(m[i - 1][j] + 1, m[i][j - 1] + 1, m[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return m[a.length][b.length];
  };
  var IDX = (window.__S || []).map(function (x) { return { x: x, w: norm(x.n + " " + x.k).split(" ") }; });
  var score = function (it, qs) {
    var s = 0, hit = 0, n = 0;
    for (var i = 0; i < qs.length; i++) {
      var q = qs[i], best = 0;
      if (q.length < 2) continue;
      for (var j = 0; j < it.w.length; j++) {
        var w = it.w[j];
        if (w === q) { best = 3; break; }
        if (q.length >= 3 && w.indexOf(q.slice(0, Math.max(3, q.length - 2))) === 0) best = Math.max(best, 2);
        else if (q.length >= 5 && w.length >= 5 && lev(q, w) <= 1) best = Math.max(best, 1.5);
      }
      n++;
      if (best) { hit++; s += best; }
    }
    return hit && hit * 2 >= n ? s + hit : 0;
  };
  $$(".srch").forEach(function (f) {
    var inp = $("input", f), box = $(".srch-r", f), cur = -1;
    var esc = function (s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var run = function () {
      var raw = norm(inp.value); if (!raw) { box.hidden = true; return; }
      var qs = translit(raw).split(" ").filter(function (q) { return ["в", "от", "на", "и", "для", "по", "с", "у", "меня", "алматы", "алмате", "цена", "сколько", "стоит", "вызвать", "нужна", "нужно", "срочно", "как", "избавиться", "убрать", "помогите", "есть", "дома", "квартире"].indexOf(q) < 0; });
      if (!qs.length) qs = translit(raw).split(" ");
      var res = IDX.map(function (it) { return { it: it.x, s: score(it, qs) }; }).filter(function (r) { return r.s > 0; })
        .sort(function (a, b) { return b.s - a.s; }).slice(0, 6);
      cur = -1;
      if (!res.length) {
        box.innerHTML = '<li class="srch-e">Не нашли «' + esc(inp.value.trim()) + '». <a href="' + WA + encodeURIComponent("Здравствуйте! Нужна обработка: " + inp.value.trim()) + '" target="_blank" rel="noopener">Спросите в WhatsApp</a> — подскажем.</li>';
      } else {
        box.innerHTML = res.map(function (r, i) { return '<li><a role="option" id="q-o' + i + '" href="' + r.it.u + '"><span>' + esc(r.it.n) + "</span><small>" + esc(r.it.s) + "</small></a></li>"; }).join("");
      }
      box.hidden = false;
    };
    inp.addEventListener("input", run);
    inp.addEventListener("focus", run);
    inp.addEventListener("keydown", function (e) {
      var links = $$("a[role=option]", box);
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault(); if (!links.length) return;
        cur = (cur + (e.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
        links.forEach(function (l, i) { l.setAttribute("aria-selected", i === cur ? "true" : "false"); });
      } else if (e.key === "Enter") {
        e.preventDefault(); var l = links[cur >= 0 ? cur : 0]; if (l) location.href = l.getAttribute("href");
      } else if (e.key === "Escape") { box.hidden = true; }
    });
    document.addEventListener("click", function (e) { if (!f.contains(e.target)) box.hidden = true; });
  });

  /* калькулятор */
  var P = window.__P, calc = $("#calc");
  if (P && calc) {
    var t = calc.elements.t, s = calc.elements.s, a = calc.elements.a, out = calc.elements.r, area = $(".calc-a", calc), btn = $(".calc-w", calc);
    var f = function (n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, " "); };
    var upd = function () {
      var ti = +t.value, si = +s.value, big = si === 6, price;
      area.hidden = !big;
      if (big) { var m = Math.max(121, +a.value || 121); price = P.t[ti][6] * m; } else price = P.t[ti][si];
      var txt = "от " + f(price) + " ₸";
      out.value = txt; out.textContent = txt;
      var msg = "Здравствуйте! Хочу заказать обработку. " + P.n[ti] + ", " + (big ? (a.value || 121) + " м²" : P.s[si]) + ", ориентир " + txt + ".";
      btn.href = WA + encodeURIComponent(msg);
    };
    [t, s, a].forEach(function (el) { el.addEventListener("input", upd); el.addEventListener("change", upd); });
    upd();
  }


  /* онлайн-менеджер: /api/chat (ИИ), без ключа или при сбое — встроенный автоответчик (/assets/chat.json) */
  var TEL = window.__T || "", chat, list, fab = $(".fab"), hist = [], SV = [], CT = {}, loaded = null;
  var loadData = function () {
    if (!loaded) loaded = fetch("/assets/chat.json").then(function (r) { return r.json(); })
      .then(function (d) { SV = d.sv || []; CT = d.t || {}; return SV; }).catch(function () { loaded = null; return SV; });
    return loaded;
  };
  var ct = function (k, o) { return String(CT[k] || "").replace(/\{(\w+)\}/g, function (m, x) { return o && o[x] != null ? o[x] : m; }); };
  var FB = [[/цен|стоим|сколько|прайс|тенге|₸|тг\b|дорого|расч[её]т/i, "price"], [/лиценз|документ|сертификат|разрешен/i, "lic"],
    [/безопас|дет|ребен|ребён|кошк|собак|животн|беремен|запах|аллерг/i, "safe"], [/подготов|что сделать перед|убрать перед/i, "prep"],
    [/повтор|контрол|второй раз|ещё раз|еще раз/i, "again"], [/город|астан|шымкент|караганд|область|район|выезж|талгар|каскелен|конаев/i, "area"],
    [/договор|юрлиц|тоо|ип\b|компани|организац|кафе|ресторан|склад|haccp|хассп/i, "biz"], [/когда|время|быстро|срочно|сегодня|завтра|приед/i, "time"]];
  var scroll = function () { list.scrollTop = list.scrollHeight; };
  var add = function (t, who) { var d = document.createElement("div"); d.className = "msg " + (who || ""); d.textContent = t; list.appendChild(d); scroll(); return d; };
  var lastQ = function () { for (var i = hist.length - 1; i >= 0; i--) if (hist[i].role === "user") return hist[i].content; return ""; };
  var findSv = function (q) { var low = q.toLowerCase().replace(/ё/g, "е"); return SV.filter(function (s) { return s.k && new RegExp(s.k, "i").test(low); }); };
  var bySlug = function (x) { for (var i = 0; i < SV.length; i++) if (SV[i].s === x) return SV[i]; return null; };
  var actions = function (svs) {
    var q = lastQ(), box = document.createElement("div"); box.className = "msg-a";
    (svs || []).slice(0, 3).forEach(function (s) { var a = document.createElement("a"); a.className = "sv"; a.href = s.u; a.textContent = s.n; box.appendChild(a); });
    var tel = document.createElement("a"); tel.href = "tel:" + TEL; tel.textContent = ct("call") || "Позвонить";
    var w = document.createElement("a"); w.className = "wa"; w.href = WA + encodeURIComponent("Здравствуйте! " + (q ? (ct("q") || "Вопрос") + ": " + q : "Нужна обработка.")); w.target = "_blank"; w.rel = "noopener"; w.textContent = ct("wa") || "В WhatsApp";
    tel.addEventListener("click", function () { if (typeof window.gtag_report_conversion === "function") window.gtag_report_conversion(); });
    w.addEventListener("click", function () { if (typeof window.gtag_report_wa === "function") window.gtag_report_wa(); });
    box.appendChild(tel); box.appendChild(w); list.appendChild(box); scroll();
  };
  var pickSv = function (t) { var out = [], m, re = /\[\[([a-z0-9-]+)\]\]/g; while ((m = re.exec(t))) { var s = bySlug(m[1]); if (s && out.indexOf(s) < 0) out.push(s); } return out; };
  var strip = function (t) { return t.replace(/\s*\[\[[a-z0-9-]*\]\]/g, "").replace(/\*\*/g, "").replace(/[ \t]+$/gm, "").trim(); };
  var local = function (q) {
    var hit = findSv(q);
    for (var j = 0; j < FB.length; j++) if (FB[j][0].test(q)) return { t: ct(FB[j][1]), s: hit };
    if (hit.length) return { t: ct("svc", { d: hit[0].d }), s: hit };
    return { t: ct("def"), s: [] };
  };
  var reply = function (t, svs) { add(t); hist.push({ role: "assistant", content: t }); actions(svs); };
  var busy = false;
  var ask = function (q) {
    q = (q || "").trim(); if (!q || busy) return; busy = true;
    var qa = $(".chat-q", chat); if (qa) qa.hidden = true;
    add(q, "u"); hist.push({ role: "user", content: q });
    var w = add(ct("typing") || "Печатает…", "t");
    var ctrl = window.AbortController ? new AbortController() : null;
    var to = setTimeout(function () { if (ctrl) ctrl.abort(); }, 25000);
    var done = function () { busy = false; };
    var fallback = function () { clearTimeout(to); loadData().then(function () { w.remove(); var a = local(q); reply(a.t, a.s); done(); }); };
    Promise.all([loadData(), fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ messages: hist.slice(-16), page: location.pathname }), signal: ctrl ? ctrl.signal : undefined })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })])
      .then(function (res) {
        var d = res[1]; if (!d || !d.text) throw 0;
        clearTimeout(to); w.remove();
        var svs = pickSv(d.text); if (!svs.length) svs = findSv(q).slice(0, 2);
        reply(strip(d.text) || ct("def"), svs); done();
      }).catch(fallback);
  };
  /* кнопка «Назад» телефона закрывает чат, а не уводит с сайта */
  var hideChat = function () { if (!chat || chat.hidden) return; chat.hidden = true; if (fab) fab.hidden = false; document.body.classList.remove("chat-on"); var b = $("[data-chat]"); if (b) b.focus(); };
  var closeChat = function () { if (history.state && history.state.chat) history.back(); else hideChat(); };
  window.addEventListener("popstate", function () { if (!(history.state && history.state.chat)) hideChat(); });
  var buildChat = function () {
    var t = $("#chat-t"); if (!t) return false;
    document.body.appendChild(t.content.cloneNode(true));
    chat = $("#chat"); chat.hidden = true; list = $(".chat-l", chat);
    $("[data-chat-x]", chat).addEventListener("click", closeChat);
    $(".chat-f", chat).addEventListener("submit", function (e) { e.preventDefault(); var i = this.elements.q; ask(i.value); i.value = ""; });
    $$(".chat-q button", chat).forEach(function (b) { b.addEventListener("click", function () { ask(b.textContent); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && chat && !chat.hidden) closeChat(); });
    loadData().then(function () { add(ct("hi") || "Здравствуйте! Чем помочь?"); });
    return true;
  };
  var openChat = function () {
    if (!chat && !buildChat()) return;
    if (!chat.hidden) return;
    chat.hidden = false; if (fab) fab.hidden = true; document.body.classList.add("chat-on"); hit("chat");
    try { if (!(history.state && history.state.chat)) history.pushState({ chat: 1 }, ""); } catch (e) {}
    setTimeout(function () { var i = $("input", chat); if (i && window.innerWidth > 720) i.focus(); }, 50);
  };
  $$("[data-chat]").forEach(function (b) { b.addEventListener("click", openChat); });

  if (/[?&]chat=1/.test(location.search)) setTimeout(openChat, 300);

  /* приложение: установка с сайта */
  var standalone = window.matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
  var deferred = null, ios = /iphone|ipad|ipod/i.test(navigator.userAgent);
  if (standalone) $$("[data-install]").forEach(function (b) { b.hidden = true; });
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); deferred = e; });
  window.addEventListener("appinstalled", function () { deferred = null; $$("[data-install]").forEach(function (b) { b.hidden = true; }); });
  $$("[data-install]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      if (deferred) {
        e.preventDefault(); deferred.prompt();
        deferred.userChoice.then(function () { deferred = null; });
      } else if (b.tagName === "BUTTON") {
        var t = $(ios ? ".ap-i:nth-child(2)" : ".ap-i:first-child");
        if (t) { t.scrollIntoView({ behavior: "smooth", block: "center" }); t.classList.add("ap-on"); setTimeout(function () { t.classList.remove("ap-on"); }, 2200); }
      }
    });
  });
  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) window.addEventListener("load", function () { navigator.serviceWorker.register("/sw.js").catch(function () {}); });

  /* конверсии: ссылки, созданные скриптом */
  document.addEventListener("click", function (e) {
    var l = e.target.closest && e.target.closest("a.calc-w, .srch-e a");
    if (l && typeof window.gtag_report_wa === "function") window.gtag_report_wa();
  });
})();
