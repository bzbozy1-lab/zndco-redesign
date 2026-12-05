"""Projects separates the named example, past work, service scope and facilities."""
from html import escape
from profile_sections import HISTORY
from visual_content import editorial, photo

COPY={
'ar':dict(home='الرئيسية',title='المشاريع والأعمال',label='أعمال زند الهنا',lead='تعرّف على أعمالنا في مجمّع الواحة، أو تصفّح الأعمال السابقة حسب الخدمة التي تحتاجها.',featured='مشروع بارز',oasis='مجمّع الواحة التجاري',oasis_copy='ندير في مجمّع الواحة منافذ للطعام والمشروبات والضيافة والتجزئة.',oasis_cta='تعرّف على مجمّع الواحة',restaurant='عن مطعم الواحة',record='سجل الأعمال السابقة',sectors='مجالات التنفيذ',facilities='المرافق والتشغيل',request='هل لديك مشروع مشابه؟',request_copy='أخبرنا بالأعمال المطلوبة والمدينة والموعد المتوقع للبدء.',request_cta='جهّز طلب مشروع',filter='تصفية الأعمال حسب المجال',all='الكل',fleet='الأسطول والإمداد',hospitality='الضيافة والتجزئة',operations='المقاولات والتشغيل',audience='نوع الجهة',scope='نطاق العمل',service='عرض الخدمة ذات الصلة',count='عدد النماذج'),
'en':dict(home='Home',title='Projects & experience',label='ZNDCO portfolio',lead='See our work at Oasis Plaza, or browse past work by the service you need.',featured='Featured project',oasis='Oasis Plaza',oasis_copy='We operate food, drink, hospitality and retail outlets at Oasis Plaza.',oasis_cta='Explore Oasis Plaza',restaurant='About Al Waha Restaurant',record='Past performance',sectors='Service areas',facilities='Facilities and operations',request='Planning a similar project?',request_copy='Tell us what work you need, where it will take place and when you plan to start.',request_cta='Prepare a project request',filter='Filter examples by service area',all='All examples',fleet='Fleet & logistics',hospitality='Hospitality & retail',operations='Construction & operations',audience='Organisation type',scope='Scope of work',service='View related service',count='Examples shown')
}
SERVICES={
'ar':(
 ('construction','المقاولات والبنية التحتية','إنشاء المباني وتجديدها، وأعمال الطرق والشبكات.'),
 ('catering','التموين الغذائي والإعاشة','وجبات للجهات، وتوريد دوري، وضيافة للفعاليات.'),
 ('logistics','الإمداد واللوجستيات','ننسّق توريد المواد وتخزينها ونقلها.'),
 ('fleet','المركبات والمعدات','نؤجّر المركبات والمعدات، ونجهّز الأسطول ونتولّى صيانته.'),
 ('hospitality','الضيافة والتجزئة','تشغيل المقاهي والمطاعم ومنافذ التجزئة.')),
'en':(
 ('construction','Construction & infrastructure','Building and renovation work, roads and utilities.'),
 ('catering','Catering & meal supply','Meals for organisations, regular deliveries and event catering.'),
 ('logistics','Supply & logistics','We arrange sourcing, storage, handling and transport.'),
 ('fleet','Vehicles & equipment','We rent out vehicles and equipment and help prepare and maintain fleets.'),
 ('hospitality','Hospitality & retail','Operation of cafés, restaurants and retail outlets.'))
}
TAGS=('fleet','fleet operations','hospitality','operations fleet','operations fleet')
ARROW='<span class="proj-arrow" aria-hidden="true">→</span>'

def projects_document(lang, art):
 q=COPY[lang];_,_,cases=HISTORY[lang]
 filters=''.join(f'<button type="button" aria-pressed="{str(k=="all").lower()}" data-proj-filter="{k}">{q[k]}</button>' for k in ('all','fleet','hospitality','operations'))
 cards=[]
 for idx,((org,title,scope,href),tag) in enumerate(zip(cases,TAGS,strict=True),1):
  cards.append(f'''<li class="proj-case" data-proj-case="{tag}">
  <div class="proj-case__top"><span class="proj-type">{q['audience']} · {escape(org)}</span><bdi aria-hidden="true">{idx:02}</bdi></div>
  <h3>{escape(title)}</h3><dl><dt>{q['scope']}</dt><dd>{escape(scope)}</dd></dl>
  <a href="{href}" aria-label="{q['service']}: {escape(title)}">{q['service']} {ARROW}</a></li>''')
 services=[]
 for key,title,detail in SERVICES[lang]:
  first,second=art[key]
  svg=f'<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path fill-rule="evenodd" d="{first}"/><path class="proj-icon-accent" d="{second}"/></svg>'
  services.append(f'<li><a href="{key}.html">{svg}<span><strong>{escape(title)}</strong><span>{escape(detail)}</span></span>{ARROW}</a></li>')
 return f'''<div class="proj">
 <div class="proj-lead">
 <nav class="wrap breadcrumb proj-crumb" aria-label="{q['label']}"><a href="index.html">{q['home']}</a><span aria-hidden="true">/</span><span aria-current="page">{q['title']}</span></nav>
 <section class="wrap hero proj-hero"><div><p class="proj-kicker">{q['label']}</p><h1>{q['title']}</h1><p class="proj-intro">{q['lead']}</p>
 <div class="actions"><a class="button" href="#past-performance">{q['record']} {ARROW}</a><a class="text-link" href="contact.html#scope">{q['request_cta']}</a></div></div>
 <nav class="proj-jump" aria-label="{q['title']}"><ol>
 <li><a href="#featured-project"><bdi aria-hidden="true">01</bdi>{q['featured']} {ARROW}</a></li>
 <li><a href="#past-performance"><bdi aria-hidden="true">02</bdi>{q['record']} {ARROW}</a></li>
 <li><a href="#scope"><bdi aria-hidden="true">03</bdi>{q['sectors']} {ARROW}</a></li>
 <li><a href="#work-visuals"><bdi aria-hidden="true">04</bdi>{q['facilities']} {ARROW}</a></li>
 </ol></nav></section></div>
 <section class="wrap proj-section" id="featured-project" aria-labelledby="proj-oasis-title">
 <div class="proj-feature"><div class="proj-feature__body"><p class="proj-kicker">{q['featured']} · {q['hospitality']}</p>
 <h2 id="proj-oasis-title">{q['oasis']}</h2><p>{q['oasis_copy']}</p>
 <div class="proj-feature__links"><a href="hospitality.html#oasis">{q['oasis_cta']} {ARROW}</a><a href="hospitality.html#alwaha">{q['restaurant']}</a></div></div>
 <figure>{photo('oasis-frontage',lang,priority=True)}</figure></div></section>
 <section class="proj-record" id="past-performance"><div class="wrap proj-section"><header class="proj-heading">
 <h2>{q['record']}</h2></header>
 <div class="proj-controls" data-proj-controls hidden><div class="proj-filters" role="group" aria-label="{q['filter']}">{filters}</div>
 <p class="proj-count" role="status" aria-live="polite">{q['count']}: <bdi data-proj-count>{len(cases)}</bdi></p></div>
 <ul class="proj-grid" data-proj-results>{''.join(cards)}</ul></div></section>
 <section class="wrap proj-section" id="scope"><header class="proj-heading"><h2>{q['sectors']}</h2></header><ul class="proj-services">{''.join(services)}</ul></section>
 {editorial('projects',lang,include_history=False)}
 <section class="proj-request" id="contact"><div class="wrap proj-request__inner"><div><h2>{q['request']}</h2><p>{q['request_copy']}</p></div>
 <a class="button" href="contact.html#scope">{q['request_cta']} {ARROW}</a></div></section></div>'''
