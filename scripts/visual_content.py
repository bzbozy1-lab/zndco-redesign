"""Profile-led editorial blocks, with documentary assets separated from illustrative ones."""
from html import escape
from profile_sections import GROUPS, HISTORY, PRINCIPLES

MEDIA={
 'building-site':(1200,800,True,'هيكل مبنى قيد الإنشاء ورافعة برجية','Building frame under construction with a tower crane'),
 'warehouse-handling':(1200,800,True,'رافعة شوكية تنقل حمولة بين رفوف المستودع','Forklift handling a pallet in a warehouse aisle'),
 'cafe-interior':(1200,800,True,'مقهى بتشطيبات داخلية دافئة','Café interior with warm finishes'),
 'equipment-lineup':(1016,760,True,'رافعة متنقلة ورافعات شوكية ومعدات مناولة في ساحة','Mobile crane, forklifts and handling equipment in a yard'),
 'workshop-bays':(1016,760,True,'رافعتان حمراوان ومركبة بيك أب في ورشة صيانة','Red vehicle lifts and a pickup in a maintenance workshop'),
 'workshop-equipment':(1016,760,True,'فني أمام محطة عمل زرقاء بجانب مركبة مفتوحة الغطاء','Technician at a blue workbench beside a vehicle with its hood open'),
 'operations-yard':(1016,760,True,'شاحنات مسطحة ومنصات تحميل أمام مستودع','Flatbed trucks and palletised goods outside a depot'),
 'fleet-panorama':(1320,880,True,'صفّان من الفانات ومركبات البيك أب البيضاء في ساحة أسطول','White vans and pickups parked in rows in a fleet yard'),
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

# These replacements are illustrations, never evidence of a ZNDCO location or vehicle.
NEW_ILLUSTRATIONS={'equipment-lineup','workshop-bays','workshop-equipment','operations-yard','fleet-panorama'}

def photo_note(lang):
 return 'صورة توضيحية' if lang=='ar' else 'Illustrative image'

def photo(name,lang,*,priority=False):
 _,_,_,ar,en=MEDIA[name]
 version=4 if name in NEW_ILLUSTRATIONS else 3
 alt=(ar if lang=='ar' else en)
 if name in NEW_ILLUSTRATIONS: alt=f'{photo_note(lang)}: {alt}'
 width,height=PHOTO_SIZES[name]
 folder='assets/media' if lang=='ar' else '../assets/media'
 src=f'{folder}/{name}.webp?v={version}'
 variants=[(640, f'{folder}/{name}-640.webp?v={version}')] if name in SMALL_WIDTHS else []
 if name in {'building-site','warehouse-handling','cafe-interior','operations-yard','fleet-panorama'}:
  variants.append((480, f'{folder}/{name}-480.webp'))
 if name in {'building-site','warehouse-handling','cafe-interior'}:
  variants.append((800, f'{folder}/{name}-800.webp'))
 variants.append((width,src))
 sizes='(max-width: 700px) 92vw, (max-width: 1060px) 52vw, (max-width: 1300px) 46vw, 590px'
 density=(' srcset="'+', '.join(f'{url} {w}w' for w,url in sorted(variants))+'" sizes="'+sizes+'"') if len(variants)>1 else ''
 loading='fetchpriority="high" decoding="async"' if priority else 'loading="lazy" decoding="async" fetchpriority="low"'
 return f'<img src="{src}"{density} width="{width}" height="{height}" {loading} alt="{escape(alt)}">'

def hero_photo(key,lang):
 name=LEAD[key]
 return f'<figure class="sd-figure sd-figure--photo">{photo(name,lang,priority=True)}</figure>'

def facts(key,lang):
 if key not in ('about','fleet'):
  return ''
 ar=lang=='ar'
 label='الأسطول بالأرقام' if ar else 'Fleet at a glance'
 figures=(('2019','سنة التأسيس' if ar else 'Founded'),('75+','موظفًا' if ar else 'Employees'),('650+','مركبة' if ar else 'Vehicles'))
 return f'<aside class="p-facts" aria-label="{label}"><div class="wrap"><h2>{label}</h2><dl>' + ''.join(f'<div><dt>{word}</dt><dd dir="ltr">{value}</dd></div>' for value,word in figures if key=='about' or value=='650+')+ '</dl></div></aside>'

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

def editorial(key,lang,*,include_history=True):
 def block(card):
  name,title,desc,href,cta=card
  link=f'<a href="{escape(href)}">{escape(cta)}</a>' if href else ''
  return f'<article class="v-card v-card--{name}"><figure>{photo(name,lang)}</figure><div class="v-card__copy"><h3>{escape(title)}</h3><p>{escape(desc)}</p>{link}</div></article>'
 def group(data):
  ident,heading,intro,cards=data
  description=f'<p>{escape(intro)}</p>' if intro else ''
  return f'<section class="v-editorial" id="{ident}"><div class="wrap band"><header class="v-editorial__intro"><h2>{escape(heading)}</h2>{description}</header><div class="v-grid v-grid--{len(cards)}">{"".join(map(block,cards))}</div></div></section>'
 return facts(key,lang)+(history(lang) if key=='projects' and include_history else '')+''.join(map(group,GROUPS[lang].get(key,())))+(principles(lang) if key=='about' else '')
