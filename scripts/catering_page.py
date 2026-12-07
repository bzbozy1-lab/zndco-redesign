"""Institutional catering landing page. No new services or client claims."""
from html import escape
from visual_content import editorial

WORDS={
'ar':{
 'home':'الرئيسية','sectors':'القطاعات','title':'التموين الغذائي والإعاشة','desc':'نجهّز وجبات فردية، ونورّد الوجبات بعقود إعاشة، ونقدّم الضيافة للاجتماعات والفعاليات. نتفق معكم على العدد ومكان التسليم وموعده.','cta':'استفسر عن التموين','more':'خيارات التموين','alt':'صواني وجبات فردية مقسّمة إلى خانات',
 'heading':'خدمات التموين والإعاشة','use':'اطّلع على خيارات الوجبات والتوريد والضيافة قبل إعداد طلبك.',
 'types':('وجبات بحسب العدد','توريد دوري','ضيافة حسب المناسبة','مخبوزات وحلويات'),
 'prep':'ما الذي نحتاجه لتجهيز الطلب؟','prepcopy':'اذكر التفاصيل المتوفرة لديك لنناقش معك ترتيبات التوريد.',
 'needs':(('الكمية','عدد الوجبات التقديري'),('الجدول','المواعيد وعدد أيام التوريد'),('الموقع','المدينة ونقطة التسليم')),
 'email':'جهّز طلب تموين','call':'اتصل بنا','back':'عرض جميع القطاعات','subject':'Catering%20enquiry'},
'en':{
 'home':'Home','sectors':'Sectors','title':'Food catering & meal supply','desc':'We prepare individual meals, supply meals on a regular basis and cater for meetings and events. We’ll agree the quantities, delivery point and timing with you.','cta':'Ask about catering','more':'Catering options','alt':'Individual meal trays divided into compartments',
 'heading':'Catering and meal supply services','use':'See the meal, delivery and event options before preparing your enquiry.',
 'types':('Individual portions','Recurring supply','Event hospitality','Bakery and desserts'),
 'prep':'What to include in your enquiry','prepcopy':'Share the details you have so we can discuss delivery.',
 'needs':(('Quantity','Estimated meal count'),('Schedule','Service dates and number of days'),('Location','City and delivery point')),
 'email':'Prepare a catering request','call':'Call us','back':'View all sectors','subject':'Catering%20enquiry'}
}

def catering_document(lang,record,pictogram):
 q=WORDS[lang]
 asset='assets' if lang=='ar' else '../assets'
 primary,accent=pictogram
 title_main,title_tail=(('التموين الغذائي','والإعاشة') if lang=='ar' else ('Food catering','& meal supply'))
 seal=f'<span class="ct-seal" aria-hidden="true"><svg viewBox="0 0 64 64" focusable="false"><path fill-rule="evenodd" d="{primary}"/><path class="ct-seal__accent" d="{accent}"/></svg></span>'
 rows=''.join(f'<li class="ct-option"><span class="ct-option__type">{escape(q["types"][i])}</span><div><h3>{escape(row[0])}</h3><p>{escape(row[1])}</p></div></li>' for i,row in enumerate(record['rows']))
 needs=''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(detail)}</dd></div>' for title,detail in q['needs'])
 brandnav=f'<nav class="wrap ct-breadcrumb" aria-label="{q["sectors"]}"><a href="index.html">{q["home"]}</a><span aria-hidden="true">/</span><a href="sectors.html">{q["sectors"]}</a></nav>'
 return f'''<div class="catering-page" data-sector="catering">
<div class="ct-opening">{brandnav}<section class="wrap ct-hero">
<div class="ct-copy">{seal}<h1><span>{title_main}</span> <span class="ct-title-tail">{title_tail}</span></h1><p>{q['desc']}</p>
<div class="ct-actions"><a class="ct-button" href="#contact">{q['cta']}</a><a class="ct-link" href="#scope">{q['more']}</a></div></div>
<figure class="ct-photo"><img src="{asset}/catering-meals.webp?v=3" srcset="{asset}/catering-meals-480.webp 480w, {asset}/catering-meals-small.webp?v=3 720w, {asset}/catering-meals.webp?v=3 1200w" sizes="(max-width: 760px) 92vw, (max-width: 1300px) 52vw, 665px" width="1200" height="900" fetchpriority="high" decoding="async" alt="{q['alt']}"></figure>
</section></div>
<div class="wrap ct-service-area">
<section id="scope" class="ct-service"><h2>{q['heading']}</h2><p>{q['use']}</p><ul class="ct-options">{rows}</ul></section>
<aside id="contact" class="ct-request"><h2>{q['prep']}</h2><p>{q['prepcopy']}</p><dl>{needs}</dl>
<div class="ct-actions"><a class="ct-button" href="contact.html?service=catering#scope">{q['email']}</a><a class="ct-link" href="tel:+966534000400">{q['call']}</a></div></aside>
</div>
{editorial("catering",lang)}
<div class="wrap ct-return"><a href="sectors.html">{q['back']}</a></div>
</div>'''
