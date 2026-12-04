(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var WA = "https://wa.me/" + (window.__W || "") + "?text=";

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

  /* конверсии: ссылки, созданные скриптом */
  document.addEventListener("click", function (e) {
    var l = e.target.closest && e.target.closest("a.calc-w, .srch-e a");
    if (l && typeof window.gtag_report_wa === "function") window.gtag_report_wa();
  });
})();
