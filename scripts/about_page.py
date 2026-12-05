"""Bilingual company story. The interactive layer only enhances static chapters."""
from html import escape
from visual_content import photo
from profile_sections import PRINCIPLES

WORDS={
'ar':dict(title='من نحن',headline='من تجهيز الموقع إلى تشغيله',intro='تأسست زند الهنا للتجارة في السعودية عام 2019. نخدم الجهات الحكومية والخاصة في المقاولات والإمداد وإدارة الأساطيل، ونقدّم التموين والضيافة.',hero='كيف نعمل',picture='ساحة العمليات اللوجستية',facts='زند الهنا بالأرقام',labels=('سنة التأسيس','موظفًا','مركبة'),nav='أقسام صفحة من نحن',navlabels=('نبذة الشركة','كيف نعمل','الرؤية والقيم','التواصل'),work='كيف نعمل',workcopy='يمكنك طلب خدمة واحدة أو الجمع بين أكثر من خدمة بحسب ما يحتاجه مشروعك.',contact='ما الذي يحتاجه مشروعك؟',contactcopy='اذكر الخدمة التي تحتاجها والمدينة والأعمال المطلوبة.',cta='تواصل معنا',projects='شاهد المرافق والأعمال السابقة'),
'en':dict(title='About ZNDCO',headline='Preparing sites and keeping them running',intro='ZND Alhana Trading Company was founded in Saudi Arabia in 2019. We work with public and private organisations on construction, logistics, fleet management, catering and hospitality.',hero='From preparation to operations',picture='Logistics operations yard',facts='ZNDCO at a glance',labels=('Founded','Employees','Vehicles'),nav='About page sections',navlabels=('Overview','How we work','Vision and values','Contact'),work='How we work',workcopy='You can request one service on its own or combine several to suit your project.',contact='What does your project need?',contactcopy='Tell us what service you need, where and what the work involves.',cta='Contact us',projects='Browse facilities and past work'),
}
CHAPTERS={
'ar':[
 ('prepare','التجهيز','نجهّز الموقع','ننفّذ أعمال المباني والتجديد والطرق وشبكات الخدمات، وننسّق المعدات والفرق التي يتطلبها الموقع.','building-site',(('construction.html','المقاولات والبنية التحتية'),)),
 ('supply','الإمداد','ننقل المواد ونجهّز المركبات','ننسّق توريد المواد وتخزينها ومناولتها ونقلها إلى الموقع. وفي الورش نجري الصيانة ونجهّز المركبات للعمل.','workshop-bays',(('logistics.html','الإمداد واللوجستيات'),('fleet.html#fleet-capability','المركبات والمعدات'))),
 ('operate','التشغيل','نجهّز الوجبات وندير منافذ الضيافة','نجهّز الوجبات الفردية ونورّد الوجبات بعقود إعاشة، ونقدّم الضيافة للفعاليات. وندير المقاهي والمطاعم ومنافذ التجزئة.','brochure-kitchen',(('catering.html','التموين والإعاشة'),('hospitality.html','الضيافة والتجزئة')))],
'en':[
 ('prepare','Preparation','We get sites ready','We handle building work, renovations, roads and utilities, and arrange the people and equipment the site needs.','building-site',(('construction.html','Construction and infrastructure'),)),
 ('supply','Logistics','We move goods and get vehicles ready','We arrange sourcing, storage, handling and transport. Our workshops service vehicles and get them ready for work.','workshop-bays',(('logistics.html','Supply and logistics'),('fleet.html#fleet-capability','Vehicles and equipment'))),
 ('operate','Operations','We prepare meals and run hospitality outlets','We prepare individual meals, deliver meals on contract and cater for events. We also operate cafés, restaurants and retail outlets.','brochure-kitchen',(('catering.html','Catering and meal supply'),('hospitality.html','Hospitality and retail')))],
}
def about_document(lang):
 w=WORDS[lang]; chapters=CHAPTERS[lang]; rtl=lang=='ar'
 home='الرئيسية' if rtl else 'Home'
 seal='<span class="ab-slashes" aria-hidden="true"><i></i><i></i><i></i></span>'
 nav=''.join(f'<a href="#{anchor}">{escape(label)}</a>' for anchor,label in zip(('overview','principles','catering-vision','contact'),w['navlabels'],strict=True))
 facts=''.join(f'<div><dt>{escape(label)}</dt><dd><bdi dir="ltr">{value}</bdi></dd></div>' for value,label in zip(('2019','75+','650+'),w['labels'],strict=True))
 chapters_html=[]; deck=[]
 for i,(ident,phase,heading,body,asset,links) in enumerate(chapters,1):
  figure=f'<figure class="ab-chapter__image" data-ab-reveal="image">{photo(asset,lang)}</figure>'
  deck.append(f'<div class="ab-deck__frame" data-ab-frame="{i}"{" data-ab-current" if i==1 else ""}>{photo(asset,lang)}<span class="ab-photo-id"><bdi dir="ltr">{i:02}</bdi> <span>{escape(phase)}</span></span></div>')
  buttons=''.join(f'<a href="{escape(href)}">{escape(label)} <span aria-hidden="true">↗</span></a>' for href,label in links)
  chapters_html.append(f'<article id="{ident}" class="ab-chapter" data-ab-chapter="{i}">{figure}<div class="ab-chapter__body" data-ab-reveal="body"><p class="ab-phase"><bdi dir="ltr">{i:02}</bdi><span>{escape(phase)}</span></p><h3>{escape(heading)}</h3><p>{escape(body)}</p><div class="ab-chapter__links">{buttons}</div></div></article>')
 vheading,values=PRINCIPLES[lang]
 value_html=''.join(f'<article class="ab-value" data-ab-reveal="body" style="--ab-delay:{i*75}ms"><bdi dir="ltr" aria-hidden="true">{i+1:02}</bdi><h3>{escape(t)}</h3><p>{escape(d)}</p></article>' for i,(t,d) in enumerate(values))
 return f'''<div class="ab">
<header id="overview" class="ab-lead">
 <nav class="wrap ab-breadcrumb" aria-label="{w['nav']}"><a href="index.html">{home}</a><span aria-hidden="true">/</span><span aria-current="page">{w['title']}</span></nav>
 <div class="wrap ab-hero"><div class="ab-hero__body"><h1>{w['title']}</h1><p class="ab-headline">{w['headline']}</p><p class="ab-intro">{w['intro']}</p><a class="ab-hero__cta" href="#principles">{w['hero']} <span aria-hidden="true">↓</span></a></div>
 <figure class="ab-cover">{photo('operations-yard',lang,priority=True)}</figure></div>
</header>
<div class="ab-local"><nav class="wrap ab-toc" aria-label="{w['nav']}">{nav}</nav><i aria-hidden="true"></i></div>
<section class="ab-facts" aria-labelledby="ab-facts-title"><div class="wrap"><h2 id="ab-facts-title">{w['facts']}</h2><dl>{facts}</dl></div></section>
<section class="ab-work" id="principles"><div class="wrap">
 <header class="ab-section-head" id="scope" data-ab-reveal="body"><h2>{w['work']}</h2><p>{w['workcopy']}</p></header>
 <div class="ab-work__grid">
  <div class="ab-story"><i aria-hidden="true"></i>{''.join(chapters_html)}</div>
  <aside class="ab-deck" aria-hidden="true"><div class="ab-deck__visual">{''.join(deck)}</div><div class="ab-deck__meter">{seal}<bdi dir="ltr" data-ab-index>01 / 03</bdi></div></aside>
 </div>
</div></section>
<section class="ab-values" id="catering-vision"><div class="wrap"><header class="ab-section-head" data-ab-reveal="body"><h2>{escape(vheading)}</h2></header><div class="ab-value-grid">{value_html}</div></div></section>
<section class="ab-contact" id="contact"><div class="wrap"><div><h2>{w['contact']}</h2><p>{w['contactcopy']}</p></div><div class="ab-contact__links"><a href="contact.html">{w['cta']}</a><a href="projects.html#past-performance">{w['projects']} <span aria-hidden="true">↗</span></a></div></div></section>
</div>'''
