# زند الهنا | ZNDCO
نسخة تطويرية ثابتة للموقع. تشمل 11 صفحة بالعربية و11 بالإنجليزية: الرئيسية، من نحن، دليل القطاعات، التموين والإعاشة، المقاولات، اللوجستيات، المركبات والمعدات، الضيافة والتجزئة، المشاريع، التوظيف، والتواصل.

## التشغيل
افتح `index.html` مباشرة، أو شغّل `python -m http.server 8000` من الجذر وافتح `http://localhost:8000`. لا حاجة إلى npm أو قاعدة بيانات. زر اللغة يفتح الصفحة المقابلة.

## التطوير
- المحتوى المشترك في `scripts/build.py` ومحتوى الصفحات التفصيلي في `scripts/pages.py`. بعد أي تعديل شغّل `python -B scripts/build.py` ثم `python scripts/check.py`.
- الهوية وحركة دخول الرئيسية في `assets/`. الحركة اختيارية ولا تحجب عناصر الصفحة، وتستجيب لإعداد تقليل الحركة.
- تستعمل صفحة التواصل رقم الهاتف والبريد العام المعلنين في [موقع الشركة](https://zndco.com/). لا تخزّن طلبات التواصل ولا تستقبل مرفقات؛ روابطها تفتح تطبيق الهاتف أو البريد.
- تُعرض مجالات العمل دون ادعاء أنها مشاريع منفذة، ولا تُدرج بيانات العملاء أو مستندات التفويض. لا توجد شواغر معلنة في هذه النسخة.
- المعاينة تحمل `noindex`. العمل على المستودع لا يفعّل استضافة أو يبدّل الموقع الحي.

## مراجعة ما قبل الإطلاق
- [قائمة المراجعة والتسليم](docs/launch-checklist.md)
- [خريطة الروابط القديمة المقترحة](docs/legacy-redirects.csv) (غير مفعّلة)

## Media centre / المركز الإعلامي

- Visual identity: `brand.html` and `en/brand.html`.
- News and achievements: `news.html`, `achievements.html` and their English counterparts.
- Add approved entries to `content/company-updates.json` in the appropriate array. An entry has an ISO date (`YYYY-MM-DD`), then `ar` and `en` objects with `title` and `summary`. An achievement can include `outcome` in each language. Keep the arrays empty when there is nothing approved for publication.
- Regenerate both languages with `python scripts/build.py`; validate with `python scripts/check.py`. Check links in the header, footer and mobile menu.
