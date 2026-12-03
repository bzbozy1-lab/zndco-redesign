"""Institutional catering landing page. No new services or client claims."""
from html import escape
from visual_content import editorial

WORDS={
'ar':{
 'home':'الرئيسية','sectors':'القطاعات','title':'التموين الغذائي والإعاشة','desc':'وجبات فردية وعقود إعاشة دورية، وضيافة للاجتماعات والفعاليات. نحدد نطاق الخدمة معكم حسب الكمية وموعد ومكان التسليم.','cta':'ناقش طلب التموين','more':'خيارات التموين','alt':'صواني وجبات فردية مقسّمة إلى خانات','photo':'صورة مولّدة للتوضيح، وليست من أعمال الشركة.',
 'heading':'خيارات تناسب طبيعة طلبك','use':'اختر الخدمة الأقرب إلى احتياجك، ثم ناقش معنا تفاصيل الطلب.',
 'types':('وجبات بحسب العدد','توريد دوري','ضيافة حسب المناسبة','مخبوزات وحلويات'),
 'prep':'جهّز تفاصيل طلبك','prepcopy':'أرسل لنا ما تعرفه من هذه التفاصيل حتى نناقش نطاق التوريد المناسب.',
 'needs':(('الكمية','عدد الوجبات التقديري'),('الجدول','المواعيد وعدد أيام التوريد'),('الموقع','المدينة ونقطة التسليم')),
 'email':'راسلنا عن التموين','call':'اتصل بنا','back':'العودة إلى القطاعات','subject':'Catering%20enquiry'},
'en':{
 'home':'Home','sectors':'Sectors','title':'Food catering & meal supply','desc':'Individual meals, recurring meal supply and hospitality for meetings and events. The service scope depends on quantities, timing and delivery location.','cta':'Discuss your catering needs','more':'Catering options','alt':'Individual meal trays divided into compartments','photo':'AI-generated illustration, not a photograph of company work.',
 'heading':'Catering options by request type','use':'Find the service closest to your needs, then discuss the order details with us.',
 'types':('Individual portions','Recurring supply','Event hospitality','Bakery and desserts'),
 'prep':'What to include in your enquiry','prepcopy':'Share what you know about the following so we can discuss the appropriate service scope.',
 'needs':(('Quantity','Estimated meal count'),('Schedule','Service dates and number of days'),('Location','City and delivery point')),
 'email':'Email us about catering','call':'Call us','back':'Back to all sectors','subject':'Catering%20enquiry'}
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
<figure class="ct-photo"><picture><source media="(max-width:640px)" srcset="{asset}/catering-meals-small.webp"><img src="{asset}/catering-meals.webp" width="1200" height="900" fetchpriority="high" alt="{q['alt']}"></picture><figcaption>{q['photo']}</figcaption></figure>
</section></div>
<div class="wrap ct-service-area">
<section id="scope" class="ct-service"><h2>{q['heading']}</h2><p>{q['use']}</p><ul class="ct-options">{rows}</ul></section>
<aside id="contact" class="ct-request"><h2>{q['prep']}</h2><p>{q['prepcopy']}</p><dl>{needs}</dl>
<div class="ct-actions"><a class="ct-button" href="mailto:info@zndco.com?subject={q['subject']}">{q['email']}</a><a class="ct-link" href="tel:+966534000400">{q['call']}</a></div></aside>
</div>
{editorial("catering",lang)}
<div class="wrap ct-return"><a href="sectors.html">{q['back']}</a></div>
</div>'''
