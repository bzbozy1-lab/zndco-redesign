"""Profile-led editorial blocks, with documentary assets separated from illustrative ones."""
from html import escape
from profile_sections import GROUPS, HISTORY, PRINCIPLES

MEDIA={
 'building-site':(1200,800,True,'هيكل مبنى قيد الإنشاء ورافعة برجية','Building frame under construction with a tower crane'),
 'warehouse-handling':(1200,800,True,'رافعة شوكية تنقل حمولة بين رفوف المستودع','Forklift handling a pallet in a warehouse aisle'),
 'cafe-interior':(1200,800,True,'مقهى بتشطيبات داخلية دافئة','Café interior with warm finishes'),
 'equipment-lineup':(900,390,False,'رافعات ومعدات ثقيلة مصطفّة في ساحة','Cranes and heavy machinery lined up in a yard'),
 'workshop-bays':(620,502,False,'رافعات المركبات وأرضية العمل داخل ورشة الصيانة','Vehicle lifts and work floor inside the maintenance workshop'),
 'workshop-equipment':(620,502,False,'معدات الصيانة والمركبات داخل الجهة الأخرى من الورشة','Service equipment and vehicles in another area of the workshop'),
 'operations-yard':(960,390,False,'معدات وشاحنات في ساحة عمليات','Equipment and trucks in an operations yard'),
 'fleet-panorama':(960,455,False,'صفوف من المركبات في ساحة الأسطول','Rows of vehicles in a fleet yard'),
 'oasis-frontage':(900,225,False,'واجهة مجمّع الواحة التجاري','Frontage of Oasis Plaza'),
 'brochure-kitchen':(880,596,False,'تجهيز أطباق على طاولة عمل في مطبخ تجاري','Meals being plated on a commercial kitchen worktop'),
 'brochure-buffet':(753,1068,False,'مخبوزات وحلويات وأطباق مقدمة على طاولة بوفيه','Pastries, desserts and dishes on a buffet table'),
 'passenger-vans':(740,490,True,'فانات ركاب بيضاء مصطفة','White passenger vans lined up'),
 'pickup-trucks':(740,490,True,'مركبات بيك أب بيضاء في ساحة','White pickup trucks in a yard'),
 'shuttle-buses':(740,490,True,'حافلات ركاب في ساحة','Passenger buses in a yard'),
 'earthmoving':(740,490,True,'حفارة ولودر في ساحة معدات','Excavator and loader in an equipment yard'),
 'boxed-meals':(740,490,True,'وجبات فردية في عبوات مقسمة','Individual meals in compartmented trays'),
 'cold-chain':(740,490,True,'عبوات نقل أغذية في غرفة تبريد','Food transport boxes in a cold room'),
 'facility-team':(740,490,True,'فريق تشغيل يتفقد مرفقًا خدميًا','Facilities team inspecting a service corridor'),
 'site-renovation':(740,490,True,'تجهيز موقع إنشائي للأعمال المدنية','Site preparation for civil works'),
}
from photo_sizes import PHOTO_SIZES, SMALL_WIDTHS

LEAD={'construction':'building-site','logistics':'warehouse-handling','fleet':'fleet-panorama','hospitality':'cafe-interior'}

def photo(name,lang,*,priority=False):
 _,_,_,ar,en=MEDIA[name]
 width,height=PHOTO_SIZES[name]
 folder='assets/media' if lang=='ar' else '../assets/media'
 src=f'{folder}/{name}.webp?v=3'
 density=f' srcset="{folder}/{name}-640.webp?v=3 {SMALL_WIDTHS[name]}w, {src} {width}w" sizes="(max-width: 700px) 92vw, (max-width: 1060px) 52vw, 46vw"' if name in SMALL_WIDTHS else ''
 loading='fetchpriority="high"' if priority else 'loading="lazy" decoding="async"'
 return f'<img src="{src}"{density} width="{width}" height="{height}" {loading} alt="{escape(ar if lang=="ar" else en)}">'

def hero_photo(key,lang):
 return f'<figure class="sd-figure sd-figure--photo">{photo(LEAD[key],lang,priority=True)}</figure>'

def facts(key,lang):
 if key not in ('about','fleet'):
  return ''
 ar=lang=='ar'
 label='أرقام من الملف التعريفي' if ar else 'Figures reported in the company profile'
 desc='هذه الأعداد تعكس ما ورد في الملف وقت إعداده.' if ar else 'Figures reflect the capability statement, not a live count.'
 figures=(('2019','سنة التأسيس' if ar else 'Founded'),('75+','موظفًا' if ar else 'Employees'),('650+','مركبة' if ar else 'Vehicles'))
 return f'<aside class="p-facts" aria-label="{label}"><div class="wrap"><h2>{label}</h2><dl>' + ''.join(f'<div><dt>{word}</dt><dd dir="ltr">{value}</dd></div>' for value,word in figures if key=='about' or value=='650+')+f'</dl><p>{desc}</p></div></aside>'

def history(lang):
 heading, intro, cards=HISTORY[lang]
 label='الخدمة ذات الصلة' if lang=='ar' else 'Related service'
 items=[]
 for i,(tag,title,desc,href) in enumerate(cards,1):
  items.append(f'<article class="p-case"><span class="p-case__index" aria-hidden="true">{i:02}</span><div><p class="p-case__tag">{escape(tag)}</p><h3>{escape(title)}</h3><p>{escape(desc)}</p><a href="{escape(href)}" aria-label="{escape(label+": "+title)}">{label}</a></div></article>')
 return f'<section id="past-performance" class="p-history"><div class="wrap band"><header class="v-editorial__intro"><h2>{heading}</h2><p>{intro}</p></header><div class="p-case-grid">{"".join(items)}</div></div></section>'

def principles(lang):
 heading, items=PRINCIPLES[lang]
 cards=''.join(f'<article class="v-card"><div class="v-card__copy"><h3>{escape(title)}</h3><p>{escape(desc)}</p></div></article>' for title,desc in items)
 return f'<section id="catering-vision" class="v-editorial"><div class="wrap band"><header class="v-editorial__intro"><h2>{heading}</h2></header><div class="v-grid v-grid--3">{cards}</div></div></section>'

def editorial(key,lang):
 def block(card):
  name,title,desc,href,cta=card
  link=f'<a href="{escape(href)}">{escape(cta)}</a>' if href else ''
  return f'<article class="v-card v-card--{name}"><figure>{photo(name,lang)}</figure><div class="v-card__copy"><h3>{escape(title)}</h3><p>{escape(desc)}</p>{link}</div></article>'
 def group(data):
  ident,heading,intro,cards=data
  return f'<section class="v-editorial" id="{ident}"><div class="wrap band"><header class="v-editorial__intro"><h2>{escape(heading)}</h2><p>{escape(intro)}</p></header><div class="v-grid v-grid--{len(cards)}">{"".join(map(block,cards))}</div></div></section>'
 return facts(key,lang)+(history(lang) if key=='projects' else '')+''.join(map(group,GROUPS[lang].get(key,())))+(principles(lang) if key=='about' else '')
