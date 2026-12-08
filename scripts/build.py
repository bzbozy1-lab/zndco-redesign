from html import escape
from pathlib import Path
from hashlib import sha256
from json import dumps
from pages import NAV, SECTORS, DATA
from sector_details import sector_document
import re
from visual_content import editorial
from about_page import about_document
from request_pages import request_document
from find_us import reach_section
from projects_page import projects_document
from company_pages import COPY as COMPANY_COPY, KEYS as COMPANY_KEYS, company_document, home_company

ROOT=Path(__file__).resolve().parents[1]
BOOT=(ROOT/'assets/bootstrap.js').read_text(encoding='utf-8')
SHARED='\n'.join((ROOT/'assets'/f).read_text(encoding='utf-8')
                 for f in ('experience.css','visual-content.css','company.css','reach.css'))
SHARED_REV=sha256(SHARED.encode()).hexdigest()[:12]
(ROOT/'assets/runtime.css').write_text(SHARED, encoding='utf-8')
SPECULATION=dumps({"prefetch":[{"where":{"and":[{"href_matches":"/*"},{"selector_matches":(
 ".top a[href$='.html']:not([download]):not([target]), .sector-cards a[href$='.html']:not([download]):not([target]), "
 ".company-related a[href$='.html']:not([download]):not([target])")}]},
 "eagerness":"moderate"}]},separators=(',',':'))
MARK=re.search(r' d="([^"]+)"',(ROOT/'assets/mark.svg').read_text())[1]
ARROW='<svg class="glyph direction" aria-hidden="true" viewBox="0 0 20 20"><path d="M3 10h13m-5-5 5 5-5 5"/></svg>'
AR={
 'brand':'زند الهنا','skip':'تجاوز إلى المحتوى','home':'الرئيسية','sectors':'القطاعات','contact':'التواصل','other':'English',
 'heading':('زند الهنا','للتجارة'),'desc':'المقاولات والبنية التحتية، الإمداد والخدمات اللوجستية، والضيافة والتجزئة.',
 'view':'استكشف القطاعات','talk':'تحدّث معنا عن مشروعك','about':'قطاعاتنا','intro':'اختر القطاع للاطّلاع على الخدمات وطرق طلبها.',
 'rows':[
 ('المقاولات والبنية التحتية','أعمال المقاولات العامة والمرافق والبنية التحتية.','construction.html','تفاصيل القطاع'),
 ('الإمداد واللوجستيات','التوريد والنقل والشحن وإدارة سلسلة الإمداد.','#contact','استفسر عن الإمداد'),
 ('الضيافة والتجزئة','المطاعم والمقاهي والبازارات، ومنها الواحة وهنا كافيه.','#contact','استفسر عن الضيافة')],
 'cTitle':('المقاولات','والبنية التحتية'),'cShort':'المقاولات والبنية التحتية',
 'cDesc':'نبني ونجدد المباني والمرافق، وننفّذ أعمال الطرق وشبكات المياه والصرف والتمديدات الكهربائية.',
 'cAbout':'مجالات العمل','cIntro':'تشمل أعمالنا المباني الجديدة والقائمة، إلى جانب تطوير المواقع والمرافق.',
 'cRows':[
 ('المقاولات العامة','ننفّذ أعمال إنشاء المباني والمرافق.',None,None),
 ('الطرق وشبكات الخدمات','ننفّذ الطرق وشبكات المياه والصرف الصحي والتمديدات الكهربائية.',None,None),
 ('توفير المعدات','نوفر معدات ثقيلة للمواقع الإنشائية وأعمال البنية التحتية.',None,None)],
 'scope':'استعرض مجالات العمل','outreach':'تواصل مع زند الهنا','question':'أخبرنا بما تحتاجه وأين سيُنفّذ المشروع، لنوجّه طلبك إلى الفريق المعني.',
 'email':'راسلنا بالبريد','call':'اتصل بنا','preview':'نسخة تطويرية • الرئيسية والمقاولات','nav':'التنقل الرئيسي'
}
EN={
 'brand':'ZNDCO','skip':'Skip to content','home':'Home','sectors':'Sectors','contact':'Contact','other':'العربية',
 'heading':('ZND Alhana','Trading Company'),'desc':'Construction and infrastructure, supply and logistics, and hospitality and retail.',
 'view':'Explore our sectors','talk':'Tell us about your project','about':'Our sectors','intro':'Choose a sector to see what we do and how to get in touch.',
 'rows':[
 ('Construction & infrastructure','General contracting, facilities and infrastructure works.','construction.html','Sector details'),
 ('Supply & logistics','Supply, transportation, shipping and supply chain management.','#contact','Ask about logistics'),
 ('Hospitality & retail','Restaurants, cafés and bazaars, including Al Waha and Hana Café.','#contact','Ask about hospitality')],
 'cTitle':('Construction','& infrastructure'),'cShort':'Construction & infrastructure',
 'cDesc':'We build and renovate buildings and facilities, and carry out road, water, sewer and electrical works.',
 'cAbout':'Scope of work','cIntro':'We work on new and existing buildings and help prepare sites and facilities for use.',
 'cRows':[
 ('General contracting','We carry out construction work on buildings and facilities.',None,None),
 ('Roads & utility networks','We carry out road, water, sewer and electrical works.',None,None),
 ('Heavy equipment','We supply heavy equipment for building and infrastructure work.',None,None)],
 'scope':'Explore the scope','outreach':'Contact ZNDCO','question':'Tell us what you need and where the work will take place. We’ll put you in touch with the right team.',
 'email':'Email us','call':'Call us','preview':'Development preview • Home and Construction','nav':'Main navigation'
}

def mark(classes='', *, mono=False):
 a,b=('currentColor','currentColor') if mono else ('#00d1ec','#f8faf9')
 return f'<svg class="{classes}" aria-hidden="true" viewBox="-8 -8 88 86"><g class="a"><path d="{MARK}" fill="{a}"/></g><g class="b"><path d="{MARK}" fill="{b}" transform="translate(72 70) rotate(180)"/></g></svg>'

ORDER=('index','about','sectors',*SECTORS,'projects','careers','contact',*COMPANY_KEYS)
NAV_PAGES=('about','sectors','projects','careers','contact')
ART={
'construction':'M28 328h502M56 324l117-111 112 49 139-164 84 63M76 324l97-89 111 49 141-164 70 49m-329 66v90m119-40v40m140-203v202',
'catering':'M280 348a149 149 0 1 0 0-298 149 149 0 1 0 0 298m0-34a115 115 0 1 0 0-230 115 115 0 1 0 0 230M78 85v222m-20-222v75q20 24 40 0V85m366 0v222m0-222q-33 46-29 93h29',
'logistics':'M60 326H206V236H352V118H504M56 346H229V260H375V143H510M61 322v9m145-101v11m146-129v12m145-13v13',
'fleet':'M70 306h420m-364-35h307m-295 0 45-66h136l62 66m-145-66v66m-134 12a24 24 0 1 0 48 0 24 24 0 1 0-48 0m208 0a24 24 0 1 0 48 0 24 24 0 1 0-48 0',
'hospitality':'M78 352V204a202 202 0 0 1 404 0v148M124 352V206a156 156 0 0 1 312 0v146M170 352V210a110 110 0 0 1 220 0v142',
'index':'M0 414L440 0M116 454L560 16M0 454L460 0'
}
def sectitle(rec):
 return ' '.join(rec['title'])

def get_records(lang):
 l=AR if lang=='ar' else EN
 n=NAV[lang]
 records=dict(DATA[lang])
 facilities={'ar':('دعم المرافق','نساعد في تشغيل المرافق بحسب الأعمال المطلوبة في الموقع.',None,None),'en':('Facility support','We help operate facilities according to what the site needs.',None,None)}
 siteworks={'ar':('الأعمال المدنية وتطوير المواقع','نطوّر المواقع ونجدد المباني ونجهّز المرافق بحسب متطلبات المشروع.',None,None),'en':('Civil works and site development','We develop sites, renovate buildings and prepare facilities for use.',None,None)}
 records['construction']=dict(title=l['cTitle'],desc=l['cDesc'],section=l['cAbout'],intro=l['cIntro'],rows=(*l['cRows'],facilities[lang],siteworks[lang]))
 sectorrows=tuple((sectitle(records[s]),records[s]['desc'],s+'.html',n['more']) for s in SECTORS)
 about_intro=('نُجهّز وجبات للجهات، وننفّذ أعمال المقاولات، ونتولى خدمات الإمداد وتأجير المركبات والمعدات وتشغيل منافذ الضيافة والتجزئة.' if lang=='ar' else 'We prepare meals for organisations, carry out construction work, handle logistics, rent out vehicles and equipment, and operate hospitality and retail outlets.')
 records['sectors']=dict(title=(n['sectors'],),desc=('اطّلع على خدمات كل قطاع، من عقود الإعاشة إلى تأجير معدات المشاريع.' if lang=='ar' else 'Browse each service area, from catering contracts to equipment hire.'),section=n['all'],intro=l['intro'],rows=sectorrows)
 records['index']=dict(title=l['heading'],desc=about_intro,section=l['about'],intro=l['intro'],rows=sectorrows)
 for key in COMPANY_KEYS:
  title,desc=COMPANY_COPY[lang][key]
  records[key]=dict(title=(title,),desc=desc,section='',intro='',rows=())
 return records

def row_html(rows):
 result=[]
 for i,(row,detail,href,cta,*key) in enumerate(rows,1):
  link=f'<a class="text-link" href="{escape(href)}">{escape(cta)}{ARROW}</a>' if href else ''
  rowid=f' id="{escape(key[0])}"' if key else ''
  result.append(f'<li{rowid}><b aria-hidden="true">{i:02}</b><div><h3>{escape(row)}</h3><p>{escape(detail)}</p></div>{link}</li>')
 return ''.join(result)

# Original 64-unit industrial pictograms, optical alignment for light/dark surfaces.
CARD_ART={'catering': ('M7 40H10C11 27 20 18 32 18C44 18 53 27 54 40H57C58.7 40 60 41.3 60 43S58.7 46 57 46H7C5.3 46 4 44.7 4 43S5.3 40 7 40ZM16 40H33L43 30C44.4 28.6 44.4 26.4 43 25L41 23C40.2 26 38.8 28.2 36.5 30.5L27 40H23L28 35L26 33Z', 'M29 13C29 11.3 30.3 10 32 10S35 11.3 35 13V15H29ZM10 50H54L48 56H17C14.8 56 13.1 55.1 11.7 53.6L9 50.9Z'), 'construction': ('M5 14H55L59 18V24H5ZM9 28H19V51H25V55H5V51H9ZM45 28H55V51H59V55H39V51H45Z', 'M23 29H41V34H25ZM24 49L40 33V40L30 50ZM33 49H40V54H28Z'), 'logistics': ('M7 24L31 35V57L7 46ZM33 35L57 24V46L33 57ZM9 20L33 8L55 19L31 31Z', 'M21 14L25 12L47 23L43 25ZM41 42L52 37V42L41 47Z'), 'fleet': ('M6 23H32L39 27H46L56 37H59V49H51C50 45 47 42 42 42S34 45 33 49H25C24 45 21 42 16 42S8 45 7 49H5V26ZM11 49A5 5 0 1 1 21 49A5 5 0 0 1 11 49ZM37 49A5 5 0 1 1 47 49A5 5 0 0 1 37 49Z', 'M36 31H45L51 37H36ZM10 28H29V32H10Z'), 'hospitality': ('M11 12H53L59 24V30H5V24ZM10 34H54V54H37V42H28V54H10ZM16 39V46H24V39ZM41 39V46H48V39Z', 'M16 16H22L19 26H13ZM29 16H35V26H29ZM42 16H48L51 26H45Z')}
CARD_COPY={
'ar':{
 'catering':('وجبات فردية وتوريد دوري، مع خيارات لضيافة الفعاليات.','استكشف التموين'),
 'construction':('إنشاء وتجديد المباني، وأعمال الطرق وشبكات الخدمات.','استكشف المقاولات'),
 'logistics':('توريد المواد وتخزينها ونقلها إلى وجهتها.','استكشف اللوجستيات'),
 'fleet':('تأجير المركبات والمعدات، مع خدمات إدارة الأسطول.','استكشف المركبات'),
 'hospitality':('تشغيل المطاعم والمقاهي ومنافذ التجزئة.','استكشف الضيافة')},
'en':{
 'catering':('Individually packed meals, regular deliveries and catering for events.','Explore catering'),
 'construction':('Building and renovation work, roads and utility networks.','Explore construction'),
 'logistics':('We source, store and move goods.','Explore logistics'),
 'fleet':('Hire vehicles or equipment, with fleet management support.','Explore fleet services'),
 'hospitality':('We operate restaurants, cafés, bazaars and retail outlets.','Explore hospitality')}
}

def sector_cards(lang,rows):
 cards=[]
 for key,(title,_,href,_) in zip(SECTORS,rows,strict=True):
  brief,action=CARD_COPY[lang][key]
  featured=' sector-card--lead' if key=='catering' else ''
  ident='card-'+key
  cards.append(f'<li class="sector-card{featured}"><a href="{escape(href)}" aria-labelledby="{ident}"><div class="sector-card__art" aria-hidden="true"><svg viewBox="0 0 64 64" data-pictogram="{key}" focusable="false"><path fill-rule="evenodd" d="{CARD_ART[key][0]}"/><path class="pictogram-accent" d="{CARD_ART[key][1]}"/></svg></div><div class="sector-card__copy"><h3 id="{ident}">{escape(title)}</h3><p>{escape(brief)}</p><span class="sector-card__action" aria-hidden="true">{escape(action)}</span></div></a></li>')
 return '<ul class="sector-cards">'+''.join(cards)+'</ul>'

def render(lang,key,records):
 rtl=lang=='ar'
 l=AR if rtl else EN
 n=NAV[lang]; record=records[key]
 asset='assets' if rtl else '../assets'
 file=key+'.html'
 other=('en/' if rtl else '../')+file
 direction='rtl' if rtl else 'ltr'
 altlang='en' if rtl else 'ar'
 h=record['title']; desc=record['desc']
 home=key=='index'; sector=key in SECTORS
 title=('زند الهنا للتجارة | ZNDCO' if rtl else 'ZND Alhana Trading Company | ZNDCO') if home else f"{sectitle(record)} | {l['brand']}"
 headline=escape(h[0])+('<br><span class="accent">'+escape(h[1])+'</span>' if len(h)>1 else '')
 current=' aria-current="page"' if home else ''
 def link(k):
  here=' aria-current="page"' if key==k else ''
  sectorparent=' aria-current="location"' if k=='sectors' and sector else ''
  return f'<a href="{k}.html"{here}{sectorparent}>{n[k]}</a>'
 company=COMPANY_COPY[lang]
 def media_link(k):
  here=' aria-current="page"' if key==k else ''
  return f'<a href="{k}.html"{here}>{escape(company[k][0])}</a>'
 media=''.join(map(media_link,COMPANY_KEYS))
 media_flag=' class="media-menu media-menu--current"' if key in COMPANY_KEYS else ' class="media-menu"'
 desktop_media=f'<details{media_flag}><summary>{company["label"]}<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg></summary><div>{media}</div></details>'
 nav=''.join(map(link,NAV_PAGES[:3]))+desktop_media+''.join(map(link,NAV_PAGES[3:]))
 mobile_nav=''.join(map(link,NAV_PAGES[:3]))+f'<div class="mobile-media"><span>{company["label"]}</span>{media}</div>'+''.join(map(link,NAV_PAGES[3:]))
 langlink=f'<a class="lang lang-switch" href="{other}" lang="{altlang}" hreflang="{altlang}" aria-label="{l["other"]}"><span class="lang-switch__track" aria-hidden="true" dir="ltr"><span class="lang-switch__cursor"></span><span class="lang-switch__ar" lang="ar">ع</span><span class="lang-switch__en" lang="en">EN</span></span></a>'
 theme_label='الوضع الداكن' if rtl else 'Dark mode'
 theme=f'''<button class="theme-toggle" type="button" aria-label="{theme_label}" aria-pressed="false" title="{theme_label}" hidden>
 <svg aria-hidden="true" viewBox="0 0 24 24"><path class="theme-moon" d="M20.6 15.1A8.5 8.5 0 0 1 8.9 3.4 8.6 8.6 0 1 0 20.6 15.1Z"/><g class="theme-sun"><circle cx="12" cy="12" r="4"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2"/></g></svg></button>'''
 crumb='' if home else f'<div class="wrap breadcrumb" aria-label="{l["nav"]}"><a href="index.html">{l["home"]}</a><span aria-hidden="true">/</span>'+(
 f'<a href="sectors.html">{n["sectors"]}</a><span aria-hidden="true">/</span>' if sector else '')+f'<span aria-current="page">{escape(sectitle(record))}</span></div>'
 scope='sectors' if home else 'scope'
 secondary_target='past-performance' if key=='projects' else scope
 cta=l['talk'] if home else n['enquire'] if sector else n['career'] if key=='careers' else n['project'] if key=='projects' else n['talk']
 primary_href='#contact' if key=='contact' else 'contact.html'
 subcta=l['view'] if home else n['go'] if sector else ('سجل الأعمال السابقة' if rtl else 'Past performance') if key=='projects' else n['areas']
 label='ALHANA TRADING' if home else {'construction':'CONSTRUCTION','catering':'FOOD CATERING','logistics':'SUPPLY & LOGISTICS','fleet':'VEHICLES & EQUIPMENT','hospitality':'HOSPITALITY & RETAIL'}.get(key,'')
 art=ART.get(key)
 stage=f'<div class="stage{" stage--construction" if sector else ""}" aria-hidden="true"><svg class="axis" viewBox="0 0 560 454" preserveAspectRatio="none"><path d="{art}" stroke="#3e7e8e" stroke-width="1.3" fill="none"/></svg>{mark("symbol")}<div class="meta" lang="en" dir="ltr">ZNDCO / {escape(label)}</div></div>' if art else ''
 email='mailto:info@zndco.com'
 contacts=f'<div class="actions"><a class="button" href="{email}">{l["email"]}{ARROW}</a><a class="text-link" href="tel:+966534000400">{l["call"]}</a></div>'
 channel_lines=f'<ul class="contact-details"><li><span>{n["mail"]}</span><a dir="ltr" href="{email}">info@zndco.com</a></li><li><span>{n["phone"]}</span><a dir="ltr" href="tel:+966534000400">+966 53 400 0400</a></li></ul>'
 if key=='contact':
  flow=f'<section class="mist" id="contact"><div class="wrap band"><h2>{l["outreach"]}</h2>{channel_lines}</div></section>'
  actions=f'<a class="button" href="{email}">{l["email"]}{ARROW}</a><a class="text-link" href="tel:+966534000400">{l["call"]}</a>'
 else:
  flow=f'<section class="mist" id="contact"><div class="wrap band contact"><div><h2>{l["outreach"]}</h2><p>{l["question"] if key!="careers" else records["careers"]["intro"]}</p></div>{contacts}</div></section>'
  actions=f'<a class="button" href="{primary_href}">{cta}{ARROW}</a><a class="text-link" href="#{secondary_target}">{subcta}</a>'
 section_list=sector_cards(lang,record['rows']) if key in ('index','sectors') else '<ul class="service-list">'+row_html(record['rows'])+'</ul>'
 section_style=' sector-directory' if key in ('index','sectors') else ''
 foot_copy = 'ZNDCO' if rtl else 'ALHANA TRADING'
 foot_find = "الموقع والقنوات" if rtl else "Location and channels"
 studio_label = "تصميم وتطوير الموقع:" if rtl else "Website design and development:"
 studio_name = "آور استوديو" if rtl else "Awar Studio"
 studio_arrow = '<svg class="site-credit__arrow" aria-hidden="true" viewBox="0 0 16 16" width="12" height="12"><path d="M4 12 12 4M5 4h7v7"/></svg>'
 studio_credit = f'<div class="site-credit"><a id="studio-credit" class="site-credit__link" href="https://awar-studio.usefulash2.chatgpt.site/"><img src="{asset}/awar-studio-mark.svg" width="32" height="20" alt="" decoding="async" loading="lazy"><span>{studio_label} <strong>{studio_name}</strong></span>{studio_arrow}</a></div>'
 footer=f'<a class="site-foot__name" href="index.html">{mark("foot-mark",mono=True)}<span>{escape(l["brand"])}<small>{foot_copy}</small></span></a><nav aria-label="{company["media_nav"]}">{media}<a href="contact.html#find-us">{foot_find}</a></nav>{studio_credit}'
 rendered=f'''<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f8faf9"><meta name="description" content="{escape(desc)}">
<meta name="robots" content="noindex,follow">
<title>{escape(title)}</title>
<link rel="icon" href="{asset}/mark.svg" type="image/svg+xml">
<link rel="alternate" hreflang="{altlang}" href="{other}">
{f'<link rel="preload" href="{asset}/kufi-800.woff2" as="font" type="font/woff2" crossorigin>' if rtl else ''}
<script>{BOOT}</script>
<script src="{asset}/appearance.js?v=polish1" defer></script>
<link rel="stylesheet" href="{asset}/site.css?v=polish1">{f'<link rel="stylesheet" href="{asset}/sector-details.css">' if sector else ""}{f'<link rel="stylesheet" href="{asset}/catering.css?v=brand3">' if key=="catering" else ""}
<link rel="stylesheet" href="{asset}/runtime.css?v={SHARED_REV}">
<script type="speculationrules">{SPECULATION}</script>
<script src="{asset}/site.js?v=media1" defer></script>{f'<link rel="stylesheet" href="{asset}/about.css?v=story1"><script src="{asset}/about.js?v=story2" defer></script>' if key=='about' else ''}
{f'<link rel="stylesheet" href="{asset}/requests.css?v=1"><script src="{asset}/requests.js?v=1" defer></script>' if key in ('contact','careers') else ''}
{f'<script src="{asset}/reach.js?v=2" defer></script>' if key=="contact" else ""}
{f'<link rel="stylesheet" href="{asset}/projects.css?v=1"><script src="{asset}/projects.js?v=1" defer></script>'+chr(10) if key=='projects' else ''}</head>
<body>
<div class="motion-screen" aria-hidden="true">
 <i class="motion-panel motion-panel--a"></i><i class="motion-panel motion-panel--b"></i>
 <div class="motion-brand">{mark('motion-mark')}<b>{'زند الهنا للتجارة' if rtl else 'ZND ALHANA TRADING'}</b></div>
</div>
<a class="skip" href="#main">{l['skip']}</a>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"{current}>{mark()}<span>{l['brand']}<small lang="en">{'ZNDCO' if rtl else 'ALHANA TRADING'}</small></span></a>
<nav class="nav" aria-label="{l['nav']}">{nav}</nav>
<div class="nav-controls">{langlink}{theme}<details class="mobile-menu"><summary>{n['menu']}</summary><nav aria-label="{l['nav']}">{mobile_nav}</nav></details></div>
</div></header>
<main id="main" tabindex="-1">
<div class="dark">{crumb}<section class="wrap hero{' sub-hero' if sector else ''}{'' if stage else ' editorial-hero'}">
<div><h1>{headline}</h1><p>{escape(desc)}</p><div class="actions">{actions}</div></div>{stage}
</section></div>
<section class="wrap band{section_style}" id="{scope}"><h2>{record['section']}</h2><p class="section-intro">{record['intro']}</p>{section_list}</section>
{editorial(key,lang)}
{home_company(lang) if home else ""}
{flow}
</main>
<footer class="dark site-foot"><div class="wrap">{footer}</div></footer>
</body></html>
'''

 if sector or key in ('about','contact','careers','projects',*COMPANY_KEYS):
  main_start=rendered.index('<main id="main" tabindex="-1">')+len('<main id="main" tabindex="-1">')
  main_end=rendered.index('</main>',main_start)
  rendered=rendered[:main_start]+(company_document(key,lang,mark,CARD_ART,{s:sectitle(records[s]) for s in SECTORS}) if key in COMPANY_KEYS else about_document(lang) if key=='about' else projects_document(lang,CARD_ART) if key=='projects' else sector_document(key,lang,record,CARD_ART[key]) if sector else request_document(key,lang,record))+(reach_section(lang) if key=="contact" else "")+rendered[main_end:]
 return rendered

for lang in ('ar','en'):
 folder=ROOT if lang=='ar' else ROOT/'en'
 folder.mkdir(exist_ok=True)
 records=get_records(lang)
 for key in ORDER:
  (folder/(key+'.html')).write_text(render(lang,key,records),encoding='utf-8')
