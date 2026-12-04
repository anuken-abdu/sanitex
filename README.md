# Sanitex (sanitex.kz)

Статический сайт санитарной службы: Python-генератор → `dist/` → Vercel (сборка `python3 src/build.py`, только стандартная библиотека).

- Все тексты, цены, вредители, услуги, районы, города, сотрудники, лицензии — `src/data.py`.
- Отзывы: заполните `REVIEWS` в `src/data.py` настоящими отзывами — блок появится на главной и в «О компании».
- Режим работы и гарантия: `WORK_24`, `HOURS`, `GUARANTEE` — после подтверждения клиентом.
- Тег Google и конверсии: `TAG_ID`, `GADS_ID`, `GADS_LABEL`, `GADS_WA_LABEL`.
- Картинки: исходники в `images/`, обработка `python3 src/images.py` (нужен Pillow), OG — `python3 src/og.py` (нужен Playwright). Результат в `assets/img/`.
- SEO/GEO: canonical, schema.org (LocalBusiness, Service, FAQPage, BreadcrumbList, лицензии), sitemap.xml, robots.txt, llms.txt.
