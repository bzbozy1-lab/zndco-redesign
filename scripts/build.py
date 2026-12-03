from html import escape
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
MARK=re.search(r' d="([^"]+)"',(ROOT/'assets/mark.svg').read_text())[1]
ARROW='<svg class="glyph direction" aria-hidden="true" viewBox="0 0 20 20"><path d="M3 10h13m-5-5 5 5-5 5"/></svg>'
AR={
 'brand':'زند الهنا','skip':'تجاوز إلى المحتوى','home':'الرئيسية','sectors':'القطاعات','contact':'التواصل','other':'English',
 'heading':('زند الهنا','للتجارة'),'desc':'المقاولات والبنية التحتية، الإمداد والخدمات اللوجستية، والضيافة والتجزئة.',
 'view':'استكشف القطاعات','talk':'ناقش مشروعك','about':'قطاعاتنا','intro':'ثلاثة مجالات عمل تحت اسم واحد. تعرّف على القطاع الأقرب إلى احتياجك.',
 'rows':[
 ('المقاولات والبنية التحتية','أعمال المقاولات العامة والمرافق والبنية التحتية.','construction.html','تفاصيل القطاع'),
 ('الإمداد واللوجستيات','التوريد والنقل والشحن وإدارة سلسلة الإمداد.','#contact','استفسر عن الإمداد'),
 ('الضيافة والتجزئة','المطاعم والمقاهي والبازارات، ومنها الواحة وهنا كافيه.','#contact','استفسر عن الضيافة')],
 'cTitle':('المقاولات','والبنية التحتية'),'cShort':'المقاولات والبنية التحتية',
 'cDesc':'أعمال المباني والمرافق والبنية التحتية، من المقاولات العامة إلى شبكات الخدمات.',
 'cAbout':'مجالات العمل','cIntro':'نظرة عامة على مجالات المقاولات والبنية التحتية التي تعرضها زند الهنا.',
 'cRows':[
 ('المقاولات العامة','أعمال إنشاء المباني والمرافق.',None,None),
 ('الطرق وشبكات الخدمات','أعمال الطرق وشبكات المياه والصرف الصحي والتمديدات الكهربائية.',None,None),
 ('توفير المعدات','معدات ثقيلة لأعمال البنية التحتية والإنشاءات.',None,None)],
 'scope':'استعرض مجالات العمل','outreach':'تواصل مع زند الهنا','question':'عرّفنا بنوع المشروع وموقعه ونطاق العمل حتى نوجّه استفسارك.',
 'email':'راسلنا بالبريد','call':'اتصل بنا','preview':'نسخة تطويرية • الرئيسية والمقاولات','nav':'التنقل الرئيسي'
}
EN={
 'brand':'ZNDCO','skip':'Skip to content','home':'Home','sectors':'Sectors','contact':'Contact','other':'العربية',
 'heading':('ZND Alhana','Trading Company'),'desc':'Construction and infrastructure, supply and logistics, and hospitality and retail.',
 'view':'Explore our sectors','talk':'Discuss your project','about':'Our sectors','intro':'Three areas of work under one name. Find the team that fits what you need.',
 'rows':[
 ('Construction & infrastructure','General contracting, facilities and infrastructure works.','construction.html','Sector details'),
 ('Supply & logistics','Supply, transportation, shipping and supply chain management.','#contact','Ask about logistics'),
 ('Hospitality & retail','Restaurants, cafés and bazaars, including Al Waha and Hana Café.','#contact','Ask about hospitality')],
 'cTitle':('Construction','& infrastructure'),'cShort':'Construction & infrastructure',
 'cDesc':'Building and facilities work, from general contracting to roads and utility networks.',
 'cAbout':'Scope of work','cIntro':'An overview of the construction and infrastructure services described by ZNDCO.',
 'cRows':[
 ('General contracting','Construction work for buildings and facilities.',None,None),
 ('Roads & utility networks','Roads, water and sewage networks, and electrical installations.',None,None),
 ('Heavy equipment','Equipment for construction and infrastructure works.',None,None)],
 'scope':'Explore the scope','outreach':'Contact ZNDCO','question':'Tell us the type, location and scope of your project so we can direct your enquiry.',
 'email':'Email us','call':'Call us','preview':'Development preview • Home and Construction','nav':'Main navigation'
}

def mark(classes='',motion=False):
 return f'<svg class="{classes}" aria-hidden="true" viewBox="-8 -8 88 86"><g class="a"><path d="{MARK}" fill="#00d1ec"/></g><g class="b"><path d="{MARK}" fill="#f8faf9" transform="translate(72 70) rotate(180)"/></g></svg>'

def render(lang,is_construction):
 l=AR if lang=='ar' else EN
 rtl=lang=='ar'
 asset='assets' if rtl else '../assets'
 other=('en/' if rtl else '../')+('construction.html' if is_construction else 'index.html')
 direction='rtl' if rtl else 'ltr'
 altlang='en' if rtl else 'ar'
 h=l['cTitle'] if is_construction else l['heading']
 desc=l['cDesc'] if is_construction else l['desc']
 about=l['cAbout'] if is_construction else l['about']
 title=f"{l['cShort']} | {l['brand']}" if is_construction else 'زند الهنا للتجارة | ZNDCO' if rtl else 'ZND Alhana Trading Company | ZNDCO'
 rows=[]
 for i,(row,detail,href,cta) in enumerate(l['cRows'] if is_construction else l['rows'],1):
  link=f'<a class="text-link" href="{href}">{escape(cta)}{ARROW}</a>' if href else ''
  rows.append(f'<li><b aria-hidden="true">{i:02}</b><div><h3>{escape(row)}</h3><p>{escape(detail)}</p></div>{link}</li>')
 if is_construction:
  art='<path d="M28 328h502M56 324l117-111 112 49 139-164 84 63M76 324l97-89 111 49 141-164 70 49m-329 66v90m118-40v40m141-203v202" stroke="#466778" stroke-width="1.3" fill="none"/><path d="M56 324l117-111 112 49 139-164 84 63" stroke="#00d1ec" stroke-width="2" fill="none"/>'
 else:
  art='<path d="M0 414L440 0M116 454L560 16" stroke="#426979" fill="none"/><path d="M0 454L460 0" stroke="#437487" stroke-dasharray="4 9" fill="none"/>'
 crumb=f'<div class="wrap breadcrumb"><a href="index.html">{l["home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{l["cShort"]}</span></div>' if is_construction else ''
 current=' aria-current="page"' if not is_construction else ''
 stageattr='' if is_construction else ' data-entrance'
 stagecls=' stage--construction' if is_construction else ''
 sectorurl='index.html#sectors' if is_construction else '#sectors'
 return f'''<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#0b1017"><meta name="description" content="{escape(desc)}">
<meta name="robots" content="noindex,follow">
<title>{escape(title)}</title>
<link rel="icon" href="{asset}/mark.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{altlang}" href="{other}">
<link rel="stylesheet" href="{asset}/site.css">
<script src="{asset}/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{l['skip']}</a>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"{current}>{mark()}<span>{l['brand']}<small lang="en">{'ZNDCO' if rtl else 'ALHANA TRADING'}</small></span></a>
<nav class="nav" aria-label="{l['nav']}"><a href="{sectorurl}">{l['sectors']}</a><a href="#contact">{l['contact']}</a><a class="lang" href="{other}" lang="{altlang}" hreflang="{altlang}">{l['other']}</a></nav></div></header>
<main id="main" tabindex="-1">
<div class="dark">{crumb}<section class="wrap hero{' sub-hero' if is_construction else ''}">
<div><h1>{escape(h[0])}<br><span class="accent">{escape(h[1])}</span></h1><p>{escape(desc)}</p>
<div class="actions"><a class="button" href="#contact">{l['talk']}{ARROW}</a><a class="text-link" href="#{'scope' if is_construction else 'sectors'}">{l['scope'] if is_construction else l['view']}</a></div></div>
<div class="stage{stagecls}"{stageattr} aria-hidden="true"><svg class="axis" viewBox="0 0 560 454" preserveAspectRatio="none">{art}</svg><div class="slit"></div>{mark('symbol')}<div class="meta" lang="en" dir="ltr">ZNDCO / {'CONSTRUCTION' if is_construction else 'ALHANA TRADING'}</div></div>
</section></div>
<section class="wrap band" id="{'scope' if is_construction else 'sectors'}"><h2>{about}</h2><p class="section-intro">{l['cIntro'] if is_construction else l['intro']}</p><ul class="service-list">{''.join(rows)}</ul></section>
<section class="mist" id="contact"><div class="wrap band contact"><div><h2>{l['outreach']}</h2><p>{l['question']}</p></div>
<div class="actions"><a class="button" href="mailto:info@zndco.com">{l['email']}{ARROW}</a><a class="text-link" href="tel:+966534000400">{l['call']}</a></div></div></section>
</main>
<footer class="dark site-foot"><div class="wrap"><span>{escape(l['brand'])}</span><small>{l['preview']}</small></div></footer>
</body></html>
'''

for lang in ('ar','en'):
 folder=ROOT if lang=='ar' else ROOT/'en'
 folder.mkdir(exist_ok=True)
 for name,sector in [('index.html',False),('construction.html',True)]:
  (folder/name).write_text(render(lang,sector),encoding='utf-8')
