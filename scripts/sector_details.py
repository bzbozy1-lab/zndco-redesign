"""Sector-only editorial layouts. The homepage and directory use their own components."""
from html import escape
from json import loads
from catering_page import catering_document
from visual_content import editorial, hero_photo

ART=loads("{\"construction\":{\"ar\":\"المقاولات والبنية التحتية\",\"en\":\"Construction & infrastructure\",\"ink\":\"#d4edf0\",\"accent\":\"#79d6d8\",\"panel\":\"#14323d\",\"paper\":\"#eef3f1\",\"scene\":\"<path class=\\\"guide\\\" d=\\\"M72 271h418M108 245V99m340 146V99M107 101h342M153 288h250\\\"/><path class=\\\"plane\\\" d=\\\"M102 246 369 246 462 200 196 200Z\\\"/><path class=\\\"solid\\\" d=\\\"M122 245v-99l76-43v107l-15 8v-87l-44 25v88zm93-45V93l74-43v107l-16 10V80l-42 24v87zm91-43V50l78 38v108l-16-8V98l-46-22v87zm93 46V96l53 26v108l-16-8v-90l-21-11v89z\\\"/><path class=\\\"accent\\\" d=\\\"M116 142l174-98 165 81-15 11-150-74-162 92zM122 198l168-95 158 77-12 9-146-70-159 91z\\\"/><path class=\\\"line\\\" d=\\\"m196 200 19 9m74-52 17 8m65 35 25 12m-109-51v82m0 0 110-56\\\"/>\"},\"catering\":{\"ar\":\"التموين الغذائي والإعاشة\",\"en\":\"Catering & meal supply\",\"ink\":\"#174942\",\"accent\":\"#8b5a3b\",\"panel\":\"#e8d9be\",\"paper\":\"#f5eee4\",\"scene\":\"<path class=\\\"guide\\\" d=\\\"M70 252h428M113 84h334M116 281h324\\\"/><path class=\\\"plane\\\" d=\\\"M123 157 368 157 453 198 210 198ZM135 230l82 38h205l-83-38z\\\"/><path class=\\\"solid\\\" fill-rule=\\\"evenodd\\\" d=\\\"M109 108h265l86 50v45l-18 18H205l-96-60Zm21 13v32l79 51h226l9-10v-26l-74-47Z\\\"/><path class=\\\"accent\\\" d=\\\"M132 181l72 39h232l-20 24H213l-81-41zM223 101h62l11 8h-84z\\\"/><path class=\\\"line\\\" d=\\\"M171 139h105l44 28H215Zm116 0h70l49 29h-76zm-58 48h141M286 139l-35 19\\\"/>\"},\"logistics\":{\"ar\":\"الإمداد واللوجستيات\",\"en\":\"Supply & logistics\",\"ink\":\"#cbeced\",\"accent\":\"#57d9d2\",\"panel\":\"#112d34\",\"paper\":\"#e6f0eb\",\"scene\":\"<path class=\\\"guide\\\" d=\\\"M95 101h373M95 174h373M95 245h373M144 72v205m110-205v205m112-205v205\\\"/><path class=\\\"plane\\\" d=\\\"M83 233 138 200l54 30-56 33Zm249-109 58-35 58 35-58 32Z\\\"/><path class=\\\"line\\\" d=\\\"M137 223v-69h124v-51h129m0 45v80H246m0 0v27H187\\\"/><path class=\\\"accent\\\" d=\\\"M124 153a13 13 0 1 0 26 0 13 13 0 1 0-26 0zm124 0a13 13 0 1 0 26 0 13 13 0 1 0-26 0zm129 76a13 13 0 1 0 26 0 13 13 0 1 0-26 0z\\\"/><path class=\\\"solid\\\" d=\\\"m110 213 26-15 29 15-29 15zm3 9 23 13 25-13v22l-25 14-23-14zm249-100 27-15 29 15-29 15zm3 9 24 14 25-14v22l-25 14-24-14z\\\"/>\"},\"fleet\":{\"ar\":\"المركبات والمعدات\",\"en\":\"Fleet & equipment\",\"ink\":\"#153f50\",\"accent\":\"#0d7e80\",\"panel\":\"#d6e5ec\",\"paper\":\"#eaf1f5\",\"scene\":\"<path class=\\\"guide\\\" d=\\\"M65 251h438M101 278v-14m349 14v-14M101 270h349M89 117h358\\\"/><path class=\\\"plane\\\" d=\\\"m83 240 91 22h251l58-22-64-24H141Z\\\"/><path class=\\\"solid\\\" fill-rule=\\\"evenodd\\\" d=\\\"M101 128h204q22 0 42 18l43 35h45l18 13v43h-41a33 33 0 0 0-66 0H203a34 34 0 0 0-68 0h-35v-91zM116 147v29h144v-29zM276 147v29h83l-29-24-20-5z\\\"/><path class=\\\"accent\\\" d=\\\"M105 208h30q11-19 34-19t34 19h143q11-19 33-19t33 19h37v10h-28q-15-16-42-16t-39 16H210q-14-16-41-16t-40 16h-24z\\\"/><path class=\\\"solid\\\" fill-rule=\\\"evenodd\\\" d=\\\"M195 237a26 26 0 1 0-52 0 26 26 0 1 0 52 0m-14 0a12 12 0 1 0-24 0 12 12 0 1 0 24 0zm224 0a26 26 0 1 0-52 0 26 26 0 1 0 52 0m-14 0a12 12 0 1 0-24 0 12 12 0 1 0 24 0z\\\"/><path class=\\\"line\\\" d=\\\"M273 184v17m116-13h31m-70 77h63m-271 0h58\\\"/>\"},\"hospitality\":{\"ar\":\"الضيافة والتجزئة\",\"en\":\"Hospitality & retail\",\"ink\":\"#e8d8bd\",\"accent\":\"#f2b587\",\"panel\":\"#48342e\",\"paper\":\"#f5eee7\",\"scene\":\"<path class=\\\"guide\\\" d=\\\"M73 261h413M105 105h350m-302 179h254\\\"/><path class=\\\"plane\\\" d=\\\"M106 246h340l-52 28H153zm25-109h292l-38-40H171z\\\"/><path class=\\\"solid\\\" fill-rule=\\\"evenodd\\\" d=\\\"M129 152h295v96h-59v-46c0-28-16-46-42-46s-42 18-42 46v46h-34v-46c0-28-16-46-42-46s-42 18-42 46v46h-34zm247 21v52h29v-52z\\\"/><path class=\\\"accent\\\" d=\\\"M121 141h311l-12 9H133Zm37 95h106v9H158Zm119 0h95v9h-95zM165 112h41l-9 16h-44zm85 0h40v16h-40zm85 0h43l13 16h-47z\\\"/><path class=\\\"line\\\" d=\\\"M178 229v-36c0-18 10-28 27-28s27 10 27 28v36m64 0v-36c0-18 10-28 27-28s27 10 27 28v36\\\"/>\"}}")
# Copy for enquiry context, not promises or invented case studies.
DETAILS={
'ar':{
 'construction':('نطاق المقاولات','ما الأعمال التي تريد تنفيذها؟','اذكر نوع العمل وموقع المشروع والموعد الذي ترغب في البدء فيه.','ناقش مشروع مقاولات','رسم توضيحي لهيكل إنشائي'),
 'catering':('خيارات التموين','ما احتياج جهتك من الوجبات؟','اذكر عدد الوجبات، مدة التوريد، ومكان التسليم.','استفسار تموين وإعاشة','رسم توضيحي لتجهيز الوجبات'),
 'logistics':('خدمات سلسلة الإمداد','ما الذي تحتاج إلى توريده أو نقله؟','أخبرنا بنوع المواد وكميتها ومكان الاستلام ووجهة التسليم.','استفسار توريد أو شحن','مخطط توضيحي لمسارات الإمداد'),
 'fleet':('فئات الخدمة','ما المركبة أو المعدة التي تحتاجها؟','حدّد الفئة والعدد والمدينة ومدة التأجير.','استفسار مركبات ومعدات','رسم توضيحي لمركبة أسطول'),
 'hospitality':('أنشطة وعلامات الضيافة','كيف نساعدك في الضيافة؟','اذكر الخدمة والمدينة، ونوع المناسبة إن كان الطلب لفعالية.','استفسار ضيافة وتجزئة','رسم توضيحي لواجهة ضيافة'),
},
'en':{
 'construction':('Construction scope','What work do you need done?','Tell us what work you need, where it will take place and when you’d like to start.','Construction enquiry','Illustration of a structural frame'),
 'catering':('Catering options','What meals does your organisation need?','Share the meal count, service period and delivery location.','Food and catering enquiry','Illustration of prepared meal trays'),
 'logistics':('Supply chain services','What do you need to source or move?','Tell us what the materials are, how much there is, and where to pick them up and deliver them.','Supply or shipping enquiry','Illustrative supply route diagram'),
 'fleet':('Service categories','Which vehicle or equipment do you need?','Include the type, how many you need, the city and the rental period.','Vehicles and equipment enquiry','Illustration of a fleet vehicle'),
 'hospitality':('Hospitality brands and activities','How can we help with hospitality?','Tell us the service and city. If it’s for an event, tell us what kind.','Hospitality and retail enquiry','Illustration of a hospitality frontage'),
}}
LANE={
'ar':{
 'construction':('المباني','الطرق والشبكات','المعدات','المرافق','تطوير المواقع'),
 'catering':('حسب عدد الوجبات','توريد دوري','حسب المناسبة'),
 'logistics':('التوريد','النقل والتسليم','التنسيق','التخزين'),
 'fleet':('مركبات','معدات','ورش'),
 'hospitality':('مطعم','مقهى','تجزئة','تموين'),
},
'en':{
 'construction':('Buildings','Roads & networks','Equipment','Facilities','Site development'),
 'catering':('By meal count','Recurring supply','By occasion'),
 'logistics':('Supply','Transport','Coordination','Warehousing'),
 'fleet':('Vehicles','Equipment','Workshop'),
 'hospitality':('Restaurant','Café','Retail','Catering'),
}}
META={
'ar':dict(home='الرئيسية',sectors='القطاعات',explore='استكشف الخدمات',email='جهّز طلب مشروع',call='اتصل بنا',back='جميع القطاعات',service='نطاق الخدمة'),
'en':dict(home='Home',sectors='Sectors',explore='Explore the services',email='Prepare a project request',call='Call us',back='All sectors',service='Service scope'),
}

def scope_rows(key,lang,rows):
 result=[]
 for i,(title,detail,href,cta,*slug) in enumerate(rows):
  label=LANE[lang][key][i]
  ident=f' id="{escape(slug[0])}"' if slug else ''
  link=f'<a class="sd-detail-link" href="{escape(href)}">{escape(cta)}</a>' if href else ''
  result.append(f'<li{ident} class="sd-item"><span class="sd-item__tag">{escape(label)}</span><div><h3>{escape(title)}</h3><p>{escape(detail)}</p>{link}</div></li>')
 return ''.join(result)

def sector_document(key,lang,record,pictogram):
 if key=='catering':
  return catering_document(lang,record,pictogram)
 item=ART[key]
 m=META[lang]
 section,intent,request,cta,caption=DETAILS[lang][key]
 name=' '.join(record['title'])
 p1,p2=pictogram
 art=f'<svg aria-hidden="true" viewBox="0 0 560 318" focusable="false">{item["scene"]}</svg>'
 seal=f'<svg aria-hidden="true" viewBox="0 0 64 64" focusable="false"><path fill-rule="evenodd" d="{p1}"/><path class="sd-seal-accent" d="{p2}"/></svg>'
 crumbs=f'<nav class="wrap sd-crumb" aria-label="{m["sectors"]}"><a href="index.html">{m["home"]}</a><span aria-hidden="true">/</span><a href="sectors.html">{m["sectors"]}</a><span aria-hidden="true">/</span><span aria-current="page">{escape(name)}</span></nav>'
 hero=f'''<div class="sd-mast">
 {crumbs}
 <section class="wrap sd-hero">
  <div class="sd-head"><span class="sd-seal">{seal}</span><h1>{escape(name)}</h1>
   <p>{escape(record['desc'])}</p>
   <div class="sd-actions"><a class="sd-button" href="#contact">{escape(cta)}</a><a class="sd-text-link" href="#scope">{m['explore']}</a></div>
  </div>
  {hero_photo(key,lang)}
 </section>
</div>'''
 detail=f'''<section id="scope" class="wrap sd-scope">
 <header class="sd-scope__intro"><h2>{escape(section)}</h2><p>{escape(record['intro'])}</p></header>
 <ul class="sd-list">{scope_rows(key,lang,record['rows'])}</ul>
</section>'''
 contact=f'''<section id="contact" class="sd-contact">
<div class="wrap sd-contact__box"><div><h2>{escape(intent)}</h2><p>{escape(request)}</p></div>
<div class="sd-actions"><a class="sd-button" href="contact.html?service={key}#scope">{m['email']}</a><a class="sd-text-link" href="tel:+966534000400">{m['call']}</a></div></div></section>
<div class="wrap sd-return"><a href="sectors.html">{m['back']}</a></div>'''
 return '<div class="sector-detail sd-'+key+'" data-sector="'+key+'">'+hero+detail+editorial(key,lang)+contact+'</div>'
