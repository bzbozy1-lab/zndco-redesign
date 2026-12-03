"""Bilingual marketing media. Source crops only, not complete company documents."""
from html import escape

MEDIA = {
 'building-site':(1200,800,True,'هيكل مبنى خرساني قيد الإنشاء ورافعة برجية','Concrete building frame under construction with a tower crane'),
 'warehouse-handling':(1200,800,True,'رافعة شوكية تنقل حمولة بين رفوف مستودع','Forklift handling a pallet in a warehouse aisle'),
 'cafe-interior':(1200,800,True,'تصميم داخلي توضيحي لمقهى بطابع دافئ','Illustrative café interior with warm finishes'),
 'equipment-lineup':(388,179,False,'رافعات ومعدات ثقيلة مصطفّة في ساحة','Cranes and heavy machinery lined up in a yard'),
 'workshop-bays':(450,173,False,'أجزاء من ورشة صيانة تضم رافعات للمركبات','Vehicle maintenance bays with workshop lifts'),
 'oasis-frontage':(644,127,False,'واجهة مجمّع الواحة التجاري','Frontage of Oasis Plaza'),
 'brochure-kitchen':(880,596,False,'تجهيز أطباق على طاولة عمل في مطبخ تجاري','Meals being plated on a commercial kitchen worktop'),
 'brochure-buffet':(753,1068,False,'مخبوزات وحلويات وأطباق مقدمة على طاولة بوفيه','Pastries, desserts and dishes on a buffet table'),
}
SMALL={'building-site','warehouse-handling','cafe-interior','brochure-kitchen'}
LEAD={'construction':'building-site','logistics':'warehouse-handling','fleet':'equipment-lineup','hospitality':'cafe-interior'}

def caption(name,lang):
 if MEDIA[name][2]:
  return 'صورة مولّدة للتوضيح، وليست من أعمال الشركة.' if lang=='ar' else 'AI-generated for illustration; not a photograph of company work.'
 return 'صورة من الملف التعريفي للشركة.' if lang=='ar' else 'Image from the company profile.'

def photo(name,lang,*,priority=False):
 width,height,_,ar,en=MEDIA[name]
 folder='assets/media' if lang=='ar' else '../assets/media'
 src=f'{folder}/{name}.webp'
 density=f' srcset="{folder}/{name}-640.webp 640w, {src} {width}w" sizes="(max-width: 820px) 92vw, 52vw"' if name in SMALL else ''
 loading='fetchpriority="high"' if priority else 'loading="lazy" decoding="async"'
 return f'<img src="{src}"{density} width="{width}" height="{height}" {loading} alt="{escape(ar if lang=="ar" else en)}">'

def hero_photo(key,lang):
 name=LEAD[key]
 return f'<figure class="sd-figure sd-figure--photo">{photo(name,lang,priority=True)}<figcaption>{caption(name,lang)}</figcaption></figure>'

# Structured editorial cards, each tied to its service and source type.
FIELDS={
 'ar':{
  'index':('من التجهيز إلى التشغيل','لمحة عن الخدمات والمرافق التي يعرضها الملف التعريفي.',(
   ('brochure-kitchen','التموين المؤسسي','تجهيز الوجبات وتنسيق التوريد وفق الكمية والجدول ونقطة التسليم.','catering.html','استكشف التموين'),
   ('workshop-bays','دعم الأسطول','الصيانة الوقائية والإصلاح ودعم الورش للمركبات.','fleet.html#workshop','استكشف دعم الأسطول'),
   ('oasis-frontage','تشغيل الضيافة والتجزئة','مقاهٍ ومطاعم وهدايا ضمن أنشطة الضيافة والتجزئة.','hospitality.html#oasis','استكشف الضيافة'))),
  'catering':('التجهيز والتقديم','تجمع خدمات التموين بين تجهيز الوجبات الفردية وتنسيق تقديمها بحسب نوع الطلب.',(
   ('brochure-kitchen','المطابخ وسلسلة التبريد','يشمل التجهيز العمل في مطابخ مجهّزة، مع حفظ الأغذية ونقلها ضمن سلسلة تبريد عند الحاجة، وتنسيق مواعيد التسليم.',None,None),
   ('brochure-buffet','البوفيهات والمخبوزات','تشمل الخيارات بوفيهات المناسبات، والمخبوزات والحلويات، إلى جانب ضيافة الاجتماعات والمؤتمرات.',None,None))),
  'fleet':('المعدات وخدمات الورش','يُحدد الاختيار بحسب المهمة ومدة الاستخدام ومتطلبات الموقع.',(
   ('equipment-lineup','أنواع المعدات','تشمل الرافعات والرافعات الشوكية والحفارات واللوادر ومعدات التسوية ومناولة المواد.',None,None),
   ('workshop-bays','دعم الصيانة','خدمات الصيانة الوقائية وإصلاح المركبات وتشغيل الورش لدعم جاهزية الأسطول.',None,None))),
  'hospitality':('الواحة والأنشطة التجارية','تعرّف على مثال يورده الملف التعريفي لعمليات الضيافة والتجزئة.',(
   ('oasis-frontage','مجمّع الواحة التجاري','يورد الملف التعريفي مجمّع الواحة مثالًا على تشغيل المرافق التجارية التي تضم منافذ للضيافة والتجزئة.',None,None),)),
  'projects':('أمثلة من الملف التعريفي','المجمّع مثال على التشغيل التجاري. الورشة مرفق دعم وليست مشروعًا منفذًا لصالح عميل.',(
   ('oasis-frontage','مجمّع الواحة التجاري','مثال على تشغيل مرافق الضيافة والتجزئة.','hospitality.html#oasis','عن المجمّع'),
   ('workshop-bays','ورشة صيانة المركبات','مرفق يدعم صيانة المركبات وتشغيل الأسطول.','fleet.html#workshop','عن دعم الأسطول'))),
 },
 'en':{
  'index':('From preparation to operations','A look at services and facilities presented in the company profile.',(
   ('brochure-kitchen','Institutional catering','Meal preparation and supply organised around volumes, schedules and delivery points.','catering.html','Explore catering'),
   ('workshop-bays','Fleet support','Preventive maintenance, repairs and vehicle workshop support.','fleet.html#workshop','Explore fleet support'),
   ('oasis-frontage','Hospitality and retail operations','Cafés, restaurants and gifts across the hospitality and retail activities.','hospitality.html#oasis','Explore hospitality'))),
  'catering':('Preparation and service','Food services combine individual meal preparation with service arrangements for each order.',(
   ('brochure-kitchen','Kitchens and cold chain','Meal preparation in equipped kitchens, with cold-chain handling where required and delivery schedules agreed for each order.',None,None),
   ('brochure-buffet','Buffets, bakery and desserts','Options include event buffets, bakery and desserts alongside hospitality for meetings and conferences.',None,None))),
  'fleet':('Equipment and workshop support','The choice depends on the task, rental period and site requirements.',(
   ('equipment-lineup','Machinery categories','Cranes, forklifts, excavators, loaders, graders and material handling equipment.',None,None),
   ('workshop-bays','Maintenance support','Preventive servicing, vehicle repairs and workshop operations that support fleet availability.',None,None))),
  'hospitality':('Oasis Plaza and commercial operations','An example of hospitality and retail operations from the company profile.',(
   ('oasis-frontage','Oasis Plaza','The company profile presents Oasis Plaza as an example of commercial facility operations covering hospitality and retail.',None,None),)),
  'projects':('Examples from the company profile','The plaza is a commercial operation. The workshop is a support facility, not a completed client project.',(
   ('oasis-frontage','Oasis Plaza','An example of hospitality and retail facility operations.','hospitality.html#oasis','About Oasis Plaza'),
   ('workshop-bays','Vehicle maintenance workshop','A facility supporting vehicle maintenance and fleet operations.','fleet.html#workshop','About fleet support'))),
 }
}
IDS={'index':'operations','catering':'food-operations','fleet':'workshop','hospitality':'oasis','projects':'work-visuals'}

def editorial(key,lang):
 if key not in IDS:return ''
 label,title='من الملف التعريفي' if lang=='ar' else 'From the company profile', FIELDS[lang][key]
 heading,intro,cards=title
 def block(c):
  name,title,desc,href,cta=c
  link=f'<a href="{escape(href)}">{escape(cta)}</a>' if href else ''
  return f'<article class="v-card v-card--{name}"><figure>{photo(name,lang)}<figcaption>{caption(name,lang)}</figcaption></figure><div class="v-card__copy"><h3>{escape(title)}</h3><p>{escape(desc)}</p>{link}</div></article>'
 return f'<section class="v-editorial" id="{IDS[key]}"><div class="wrap band"><header class="v-editorial__intro"><span>{label}</span><h2>{escape(heading)}</h2><p>{escape(intro)}</p></header><div class="v-grid v-grid--{len(cards)}">{"".join(map(block,cards))}</div></div></section>'
