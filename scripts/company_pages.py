"""Visual identity and the two public, bilingual editorial archives."""
from datetime import date
from html import escape as e
from json import loads
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPDATES = loads((ROOT / 'content/company-updates.json').read_text(encoding='utf-8'))
COPY = {
'ar': {
 'label': 'المركز الإعلامي', 'media_nav': 'أخبار الشركة وهويتها', 'explore': 'استكشف', 'home_title': 'زند الهنا عن قرب',
 'brand': ('الهوية البصرية', 'هويتنا تبدأ من الشعار الأصلي لزند الهنا. حافظنا على شكله المميّز وطوّرنا طريقة ظهوره في الموقع، من الألوان والخط إلى رموز القطاعات.'),
 'news': ('الأخبار', 'المستجدات الرسمية لشركة زند الهنا، من الإعلانات إلى أخبار مشاركاتها وشراكاتها.'),
 'achievements': ('الإنجازات', 'أعمال ومحطات من مسيرة زند الهنا، توضّح ما نفّذته الشركة وما تحقق من نتائج.'),
 'home_blurbs': ('تعرّف على الشعار وألوانه ورموز القطاعات.', 'أخبار الشركة وإعلاناتها الرسمية.', 'الأعمال والنتائج وراء كل إنجاز.'),
 'toc': ('فلسفة الشعار', 'الألوان', 'الخطوط', 'رموز القطاعات'),
 'philosophy': 'شكلان متقابلان، بعلامة واحدة',
 'ideas': [
  ('امتداد للشعار الأصلي', 'احتفظنا بالشكلين المتقابلين؛ فهما أول ما يميّز العلامة. صقلنا الأطراف والنسب لتبقى العلامة واضحة على الشاشة وفي المقاسات الصغيرة.'),
  ('اتجاه وحركة', 'تميل الحواف في اتجاهين متقابلين. هذا التكوين يعطي إحساسًا بالحركة والتنسيق بين خدمات الشركة، من التجهيز إلى التسليم.'),
  ('تباين واضح', 'يبرز السماوي في العلامة، ويمنح الكربوني أو الأبيض شكلها الثاني وضوحًا بحسب الخلفية. النسخة الأحادية مناسبة عندما يتاح لون واحد فقط.')],
 'variants': ('على خلفية فاتحة', 'على خلفية داكنة', 'نسخة أحادية'),
 'downloads': ('تحميل الشعار SVG', 'تحميل النسخة الأحادية SVG'),
 'palette_title': 'سبعة ألوان، لكل لون دور',
 'palette': [('السماوي','إبراز العلامة والإجراءات الرئيسية'),('الكربوني','خلفيات داكنة وهوية الشعار'),('الحبر','العناوين والنصوص الأساسية'),('البترولي','الروابط والتأكيد في الوضع الفاتح'),('الرمادي المزرق','النصوص المساندة'),('الورقي','الخلفية الفاتحة الرئيسية'),('الضبابي','فصل المساحات والأقسام')],
 'type_title': 'الخطوط', 'type_desc': 'تُكتب العربية بخط Noto Kufi Arabic؛ الوزن 800 للعناوين و400 للنصوص. وتستخدم الإنجليزية خط النظام لقراءة مريحة على الأجهزة المختلفة.',
 'type_example': ('من التجهيز إلى التسليم', 'From preparation to delivery'),
 'icons_title': 'رمز لكل قطاع', 'icons_desc': 'لكل قطاع رمز يعبّر عن عمله. تجمع الرموز كتلة هندسية واضحة وقطع مائل مستوحى من الشعار.',
 'news_empty': ('لا توجد أخبار منشورة حاليًا', 'يمكنك التعرف على الشركة وخدماتها إلى أن تُنشر أخبار جديدة.', 'تعرّف على الشركة', 'about.html'),
 'achievements_empty': ('لا توجد إنجازات منشورة في هذا القسم حاليًا', 'للتعرّف على الأعمال السابقة، اطّلع على صفحة المشاريع.', 'استعرض المشاريع', 'projects.html'),
 'outcome': 'النتيجة', 'contact': 'تواصل معنا', 'request': 'تحدّث معنا عن مشروعك', 'related': 'في المركز الإعلامي',
},
'en': {
 'label': 'Media centre', 'media_nav': 'Company news and identity', 'explore': 'Explore', 'home_title': 'A closer look at ZNDCO',
 'brand': ('Visual identity', 'Our identity starts with the original ZNDCO mark. We kept its distinctive form and refined how it appears across the website, from colour and typography to sector symbols.'),
 'news': ('News', 'Official updates from ZNDCO, including company announcements, events and partnerships.'),
 'achievements': ('Achievements', 'Milestones from across ZNDCO, showing what the company delivered and the results of its work.'),
 'home_blurbs': ('Explore the mark, palette and sector symbols.', 'Company updates and official announcements.', 'The work and results behind each milestone.'),
 'toc': ('The mark', 'Colour', 'Typography', 'Sector symbols'),
 'philosophy': 'Two opposing forms, one mark',
 'ideas': [
  ('Rooted in the original', 'The two opposing forms are what make the mark recognisable. We refined the edges and proportions so it stays clear on screen and at small sizes.'),
  ('Direction and movement', 'The angled edges point in opposite directions. The design suggests movement and coordination across our services, from preparation to delivery.'),
  ('Clear contrast', 'Cyan leads the mark. Carbon or white keeps the second form legible against different backgrounds. Use the monochrome version when only one colour is available.')],
 'variants': ('Light background', 'Dark background', 'Monochrome'),
 'downloads': ('Download the mark (SVG)', 'Download monochrome (SVG)'),
 'palette_title': 'Seven colours, seven roles',
 'palette': [('Cyan','Brand emphasis and primary actions'),('Carbon','Dark surfaces and the mark'),('Ink','Headings and main text'),('Petrol','Links and emphasis on light surfaces'),('Blue grey','Supporting copy'),('Paper','Main light background'),('Fog','Secondary surfaces and sections')],
 'type_title': 'Typography', 'type_desc': 'Arabic uses Noto Kufi Arabic, in weight 800 for headings and 400 for body text. English uses the system typeface for comfortable reading across devices.',
 'type_example': ('من التجهيز إلى التسليم', 'From preparation to delivery'),
 'icons_title': 'A symbol for each sector', 'icons_desc': 'Each symbol reflects the work of its sector. A strong geometric silhouette and a cut drawn from the mark connect the set.',
 'news_empty': ('No news has been published yet', 'Learn more about the company and what we do.', 'About ZNDCO', 'about.html'),
 'achievements_empty': ('No achievements have been published here yet', 'Visit the projects page to see past work.', 'Browse projects', 'projects.html'),
 'outcome': 'Outcome', 'contact': 'Contact', 'request': 'Tell us about your project', 'related': 'More from the media centre',
}}
KEYS=('brand','news','achievements')
HEX=('00D1EC','0B1017','14232D','006674','40545C','F8FAF9','EDF3F4')
ARROW='<svg class="glyph direction" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h13m-5-5 5 5-5 5"/></svg>'
ACCENTS={'brand':'<path d="M30 80h260M50 120h220M90 30v170M230 30v170"/><rect x="60" y="42" width="200" height="152" rx="5"/>',
 'news':'<path d="M54 50h212v140H54zM76 78h77v77H76zM176 80h67m-67 27h67m-67 27h45M76 170h170M43 38h234M43 202h234"/>',
 'achievements':'<path d="M45 183h230M62 183v-35h62v-35h61V78h62v105M62 148h185M124 113h123M185 78l32-29m0 0h-23m23 0v23"/>'
}
def arrow_link(key,lang):
 return f'<a class="text-link" href="{key}.html">{e(COPY[lang][key][0])}{ARROW}</a>'
def home_company(lang):
 d=COPY[lang]
 return f'<section class="mist home-company"><div class="wrap band home-company__grid"><div><h2>{d["home_title"]}</h2><p class="section-intro">{d["label"]}</p></div><ul>' + ''.join(f'<li><a href="{k}.html"><span><strong>{d[k][0]}</strong><small>{desc}</small></span>{ARROW}</a></li>' for k,desc in zip(KEYS,d['home_blurbs'])) + '</ul></div></section>'
def ornament(key):
 return f'<svg class="company-ornament" viewBox="0 0 320 230" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5">{ACCENTS[key]}</svg>'
def rows(key,lang):
 d=COPY[lang]; items=[]
 for item in sorted(UPDATES[key],key=lambda row:row['date'],reverse=True):
  iso=date.fromisoformat(item['date']).isoformat()
  entry=item.get(lang)
  if not entry: continue
  outcome=f'<p><strong>{d["outcome"]}: </strong>{e(entry["outcome"])}</p>' if key=='achievements' and entry.get('outcome') else ''
  items.append(f'<li><article><time datetime="{iso}" dir="ltr">{iso}</time><div><h2>{e(entry["title"])}</h2><p>{e(entry["summary"])}</p>{outcome}</div></article></li>')
 return ''.join(items)
def identity(lang,mark,card_art,sector_labels):
 d=COPY[lang]; a='assets' if lang=='ar' else '../assets'
 ideas=''.join(f'<div><dt>{e(t)}</dt><dd>{e(s)}</dd></div>' for t,s in d['ideas'])
 swatches=''.join(f'<li><i class="swatch swatch-{i}" aria-hidden="true"></i><div><b>{e(t)}</b><code dir="ltr">#{code}</code><small>{e(role)}</small></div></li>' for i,(code,(t,role)) in enumerate(zip(HEX,d['palette'])))
 modes=('paper','carbon','mono')
 uses=''.join(f'<figure><div class="brand-variant brand-variant--{k}">{mark("guide-mark")}</div><figcaption>{caption}</figcaption></figure>' for k,caption in zip(modes,d['variants']))
 icons=''.join(f'<li><a href="{key}.html"><svg viewBox="0 0 64 64" aria-hidden="true"><path fill-rule="evenodd" d="{paths[0]}"/><path class="company-icon-accent" d="{paths[1]}"/></svg><span>{e(sector_labels[key])}</span></a></li>' for key,paths in card_art.items())
 return f'''
 <nav class="wrap company-toc" aria-label="{d["brand"][0]}">{''.join(f'<a href="#{ident}">{label}</a>' for ident,label in zip(("mark","palette","typography","symbols"),d["toc"]))}</nav>
 <div class="wrap company-guide">
 <section id="mark" class="company-rule brand-story"><div><h2>{d["philosophy"]}</h2><dl>{ideas}</dl></div>
 <div><div class="brand-variants">{uses}</div><div class="brand-downloads"><a href="{a}/mark.svg" download>{d["downloads"][0]}</a><a href="{a}/mark-monochrome.svg" download>{d["downloads"][1]}</a></div></div></section>
 <section id="palette" class="company-rule"><h2>{d["palette_title"]}</h2><ul class="brand-palette">{swatches}</ul></section>
 <section id="typography" class="company-rule"><h2>{d["type_title"]}</h2><p class="section-intro">{d["type_desc"]}</p><div class="brand-type"><p lang="ar" dir="rtl">{d["type_example"][0]}</p><p lang="en" dir="ltr">{d["type_example"][1]}</p></div></section>
 <section id="symbols" class="company-rule"><h2>{d["icons_title"]}</h2><p class="section-intro">{d["icons_desc"]}</p><ul class="brand-symbols">{icons}</ul></section>
 </div>'''
def company_document(key,lang,mark,card_art,sector_labels):
 d=COPY[lang]; title,desc=d[key]
 home='الرئيسية' if lang=='ar' else 'Home'
 art=f'{ornament(key)}{mark("guide-mark")}' if key=='brand' else ornament(key)
 out=f'''<div class="dark company-top company-top--{key}"><div class="wrap breadcrumb"><a href="index.html">{home}</a><span aria-hidden="true">/</span><span aria-current="page">{title}</span></div>
 <section class="wrap company-hero"><div><h1>{title}</h1><p>{desc}</p></div><div class="company-hero__art" aria-hidden="true">{art}</div></section></div>'''
 if key=='brand': body=identity(lang,mark,card_art,sector_labels)
 else:
  listing=rows(key,lang)
  if listing: body=f'<div class="wrap band"><ul class="company-entries">{listing}</ul></div>'
  else:
   a,b,c,href=d[key+'_empty']
   body=f'<section class="wrap company-empty company-empty--{key}"><div><div class="company-empty__signature">{mark("editorial-mark",mono=True)}<h2>{a}</h2></div><p>{b}</p><a href="{href}" class="text-link">{c}{ARROW}</a></div></section>'
 sib=''.join(arrow_link(k,lang) for k in KEYS if k!=key)
 return out+body+f'<nav class="mist company-related" aria-label="{d["related"]}" id="contact"><div class="wrap"><p>{d["related"]}</p>{sib}<a class="text-link" href="contact.html">{d["contact"]}{ARROW}</a></div></nav>'
