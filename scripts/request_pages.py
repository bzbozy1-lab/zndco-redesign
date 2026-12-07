"""Project brief and career enquiry. All submitted data stays in the visitor's browser."""
from html import escape as e
from json import dumps

COPY={
'ar':{
 'contact':('طلبات المشاريع','أخبرنا عن مشروعك','اختر الخدمة، ثم أضف الموقع والموعد والكمية المتوقعة. ستجهّز المسودة للمراجعة قبل إرسالها من بريدك.'),
 'careers':('التوظيف','ما الوظيفة التي تبحث عنها؟','اذكر الوظيفة التي تبحث عنها ومؤهلك وخبرتك، وأرفق سيرتك الذاتية. يمكنك إرسال طلب عام حتى لو لم تُعلن وظيفة محددة.'),
 'steps':('نطاق المشروع','المواعيد والكميات','بيانات التواصل','الوظيفة المطلوبة','المؤهل والخبرة','بياناتك والسيرة الذاتية'),
 'fields':{'service':'نوع الخدمة','service_kind':'الخدمة المطلوبة','city':'المدينة','venue':'الموقع أو الحي','timing':'موعد البدء','start':'تاريخ البدء','quantity':'الكمية التقديرية','unit':'الوحدة','frequency':'تكرار الخدمة','duration':'مدة التنفيذ أو التوريد','budget':'الميزانية التقديرية بالريال','details':'وصف الطلب','name':'الاسم الكامل','organisation':'اسم الجهة','email':'البريد الإلكتروني','phone':'رقم الجوال','role':'المسمى الوظيفي المطلوب','degree':'المؤهل العلمي','specialty':'التخصص','experience':'الخبرة العملية','availability':'متى يمكنك البدء؟','note':'نبذة مهنية قصيرة','cv':'السيرة الذاتية'},
 'select':'اختر من القائمة','optional':'اختياري','mandatory':'أكمل الحقول التي بجانبها نجمة (*).',
 'service_opt':{'catering':'التموين الغذائي والإعاشة','construction':'المقاولات والبنية التحتية','logistics':'الإمداد واللوجستيات','fleet':'المركبات والمعدات','hospitality':'الضيافة والتجزئة','other':'أخرى أو أكثر من خدمة'},
 'tail':[
  (['وجبات فردية','عقد إعاشة','بوفيه أو ضيافة فعالية'],['وجبة لكل يوم','وجبة إجمالًا','ضيف'],'مثال: عدد وجبات الإفطار والغداء، وتوقيت التسليم.'),
  (['مبانٍ أو تجديد','طرق أو شبكات خدمات','تجهيز موقع'],['م²','متر طولي','موقع'],'مثال: نطاق الأعمال، وما إذا كان الموقع جاهزًا للبدء.'),
  (['توريد مواد','شحن أو نقل','تخزين ومناولة'],['شحنة','منصة تحميل','طن'],'مثال: نوع المواد ونقطتا الاستلام والتسليم.'),
  (['تأجير مركبات','تأجير معدات','صيانة ودعم أسطول'],['مركبة','معدة'],'مثال: الفئة المطلوبة، وعدد الوحدات ومدة التأجير.'),
  (['تشغيل مرفق','ضيافة فعالية','مقهى أو تجزئة'],['ضيف','فعالية','مرفق'],'مثال: عدد الحضور أو نوع المرفق والخدمات المطلوبة.'),
  (['استفسار متعدد الخدمات','خدمة أخرى'],['وحدة','موقع','طلب'],'اذكر الخدمات المطلوبة وأي تفاصيل تساعدنا على فهم الطلب.')
 ],
 'timings':('خلال أسبوع','خلال شهر','خلال ثلاثة أشهر','تاريخ محدد','مرن أو غير محدد'),'freq':('مرة واحدة','يومي','أسبوعي','شهري','حسب الاتفاق'),
 'degrees':('ثانوي أو ما يعادله','دبلوم','بكالوريوس','ماجستير','دكتوراه','أخرى'),'years':('حديث التخرج أو بدون خبرة','أقل من سنة','سنة إلى ٣ سنوات','٤ إلى ٦ سنوات','٧ سنوات فأكثر'),'avail':('فورًا','خلال شهر','أكثر من شهر','حسب الاتفاق'),
 'file':'أرفق سيرتك بصيغة PDF أو Word ‏(DOC أو DOCX). الحد الأقصى 5 ميغابايت. لا تُرفق الهوية أو أي مستندات حساسة أخرى.',
 'file_error':'اختر ملف PDF أو DOC أو DOCX غير فارغ، بحجم 5 ميغابايت أو أقل.',
 'local':'تبقى بياناتك وأي ملف على جهازك أثناء تجهيز المسودة. إذا أردت إرسالها، أرسلها من بريدك.',
 'review':'جهّز المسودة للمراجعة','ready':'مسودتك جاهزة. لم تُرسل بعد.','emailbtn':'افتح مسودة البريد','manual':'افتح البريد وأرفق السيرة يدويًا','download':'نزّل المسودة مع السيرة الذاتية','copy':'انسخ النص','copied':'نُسخ نص المسودة.','copyfail':'حدّد نص المسودة وانسخه يدويًا.',
 'mailhelp':'راجع المسودة، ثم افتحها في بريدك أو انسخ النص إلى رسالة جديدة.',
 'cvhelp':'نزّل المسودة وافتحها في تطبيق بريد يدعم ملفات EML. إذا لم يفتحها تطبيقك، استخدم زر «افتح البريد وأرفق السيرة يدويًا».',
 'processing':'جارٍ تجهيز المرفق…','saved':'المسودة جاهزة للتنزيل. أرسلها من بريدك.','readfail':'لم نتمكن من تجهيز المرفق. اختر الملف مرة أخرى أو أرفقه من بريدك.',
 'direct':'راسلنا بالبريد','alternate':('استفسار عن التوظيف','عندي طلب مشروع'),'help':'تواصل معنا مباشرة','available':'بيانات التواصل',
 'subjects':('طلب مشروع | زند الهنا','طلب توظيف | زند الهنا'),
 'cities':('الرياض','الخرج','جدة','مكة المكرمة','المدينة المنورة','الدمام','الخبر','أبها','تبوك','بريدة','حائل','جازان','نجران')
},
'en':{
 'contact':('Project requests','Tell us about your project','Choose a service and tell us where, when and how much you need. You’ll review a draft before sending it from your email.'),
 'careers':('Careers','What role are you looking for?','Tell us which role you’re interested in, add your qualifications and experience, and attach your CV. You can send a general application even if no specific vacancy is listed.'),
 'steps':('Project scope','Timing and quantities','Contact details','Role and location','Qualifications and experience','Your details and CV'),
 'fields':{'service':'Service','service_kind':'Type of work','city':'City','venue':'Site or district','timing':'Target start','start':'Start date','quantity':'Estimated quantity','unit':'Unit','frequency':'How often?','duration':'Delivery or project duration','budget':'Estimated budget (SAR)','details':'Project brief','name':'Full name','organisation':'Organisation','email':'Email address','phone':'Phone number','role':'Desired job title','degree':'Highest qualification','specialty':'Field of study','experience':'Work experience','availability':'When can you start?','note':'Short professional summary','cv':'CV'},
 'select':'Select an option','optional':'Optional','mandatory':'Complete the fields marked with an asterisk (*).',
 'service_opt':{'catering':'Food catering and meal supply','construction':'Construction and infrastructure','logistics':'Supply and logistics','fleet':'Vehicles and equipment','hospitality':'Hospitality and retail','other':'Other or multiple services'},
 'tail':[
  (['Individual meals','Meal supply contract','Buffet or event catering'],['meals per day','total meals','guests'],'E.g. breakfast and lunch quantities, and delivery times.'),
  (['Building or refurbishment','Roads or utilities','Site preparation'],['m²','linear metres','sites'],'E.g. scope of work and whether the site is ready.'),
  (['Material supply','Shipping or transport','Storage and handling'],['shipments','pallets','tonnes'],'E.g. the materials, and the pickup and delivery points.'),
  (['Vehicle hire','Equipment hire','Fleet servicing'],['vehicles','machines'],'E.g. the vehicle or equipment category, quantity and hire period.'),
  (['Facility operation','Event hospitality','Café or retail'],['guests','events','venues'],'E.g. the number of guests or the venue and services needed.'),
  (['Multiple services','Other service'],['units','sites','requests'],'Tell us which services you need and any details we should know.')
 ],
 'timings':('Within a week','Within a month','Within three months','Specific date','Flexible or undecided'),'freq':('One-off','Daily','Weekly','Monthly','To be agreed'),
 'degrees':('High school or equivalent','Diploma','Bachelor’s degree','Master’s degree','Doctorate','Other'),'years':('New graduate or no experience','Less than a year','1 to 3 years','4 to 6 years','7 years or more'),'avail':('Immediately','Within a month','More than a month','To be agreed'),
 'file':'Attach your CV as a PDF or Word file (DOC or DOCX), up to 5 MB. Don’t include ID or other sensitive documents.',
 'file_error':'Choose a PDF, DOC or DOCX file that isn’t empty and is 5 MB or less.',
 'local':'Your details and any attachment stay on your device while you prepare the draft. To send it, use your own email.',
 'review':'Prepare draft for review','ready':'Your draft is ready. It hasn’t been sent.','emailbtn':'Open email draft','manual':'Open email and attach your CV','download':'Download draft with CV attached','copy':'Copy draft text','copied':'Draft text copied.','copyfail':'Select and copy the draft text manually.',
 'mailhelp':'Check the draft, then open it in your email app or copy the text into a new message.',
 'cvhelp':'Download the draft and open it in an email app that supports EML files. If your app can’t open it, use ‘Open email and attach your CV’ instead.',
 'processing':'Preparing the attachment…','saved':'Your draft is ready to download. Send it from your own email.','readfail':'We couldn’t prepare the attachment. Select the file again or attach it from your email.',
 'direct':'Email us','alternate':('Career enquiries','I have a project request'),'help':'Contact us directly','available':'Contact details',
 'subjects':('ZNDCO project request','ZNDCO job application'),
 'cities':('Riyadh','Al Kharj','Jeddah','Makkah','Madinah','Dammam','Al Khobar','Abha','Tabuk','Buraydah','Hail','Jazan','Najran')
}
}

def request_document(key,lang,record):
 c=COPY[lang]; job=key=='careers'; labels=c['fields']
 title,tag,intro=c[key]
 def opts(items):
  return ''.join(f'<option value="{e(str(k))}">{e(str(v))}</option>' for k,v in items)
 def select(name,values,req=False,**kw):
  values=values.items() if isinstance(values,dict) else ((i,v) for i,v in enumerate(values))
  return field(name,f'<select NAME{" required" if req else ""}><option value="">{c["select"] if req else "—"}</option>{opts(values)}</select>',req,**kw)
 def field(name,markup,req=False,wide=False,hidden=False,help=''):
  tag='label'
  hint=f'<small id="hint-{name}"{" data-detail-hint" if name=="details" else ""}>{e(help)}</small>' if help or name=='details' else ''
  marker='<span aria-hidden="true"> *</span>' if req else f'<small> ({c["optional"]})</small>'
  markup=markup.replace('NAME',f'id="rq-{name}" name="{name}"'+(f' aria-describedby="hint-{name}"' if hint else ''))
  return f'<div class="rq-field{" rq-wide" if wide else ""}" data-field="{name}"{" hidden" if hidden else ""}><{tag} for="rq-{name}" data-label="{e(labels[name])}">{e(labels[name])}{marker}</{tag}>{markup}{hint}</div>'
 def inp(name,typ='text',req=False,extra='',**kw):
  return field(name,f'<input NAME type="{typ}"{" required" if req else ""} {extra}>',req,**kw)
 def area(name,length,req=False):
  return field(name,f'<textarea NAME rows="4" maxlength="{length}"{" required" if req else ""}></textarea>',req,wide=True)
 def group(idx,heading,content):
  return f'<fieldset><legend><bdi dir="ltr">{idx:02}</bdi>{e(heading)}</legend><div class="rq-grid">{content}</div></fieldset>'
 city=lambda:inp('city',req=True,extra='list="rq-cities" maxlength="70" autocomplete="address-level2"')
 name=inp('name',req=True,extra='autocomplete="name" maxlength="90"')
 mail=inp('email','email',True,'autocomplete="email" maxlength="160" dir="ltr"')
 phone=inp('phone','tel',False,'autocomplete="tel" maxlength="35" dir="ltr"')
 if job:
  groups=(
   inp('role',req=True,extra='maxlength="100"')+city()+select('availability',c['avail']),
   select('degree',c['degrees'],True)+select('experience',c['years'],True)+inp('specialty',extra='maxlength="100"')+area('note',480),
   name+mail+phone+inp('cv','file',True,'accept=".pdf,.doc,.docx"',wide=True,help=c['file']))
 else:
  groups=(
   select('service',c['service_opt'],True,wide=True)+select('service_kind',[],True,wide=True,hidden=True)+city()+inp('venue',extra='maxlength="120"'),
   select('timing',c['timings'],True)+inp('start','date',True,'disabled',hidden=True)+inp('quantity','number',False,'min="0.01" max="1000000000" step="any" inputmode="decimal" disabled',hidden=True)+select('unit',[],False,hidden=True)+select('frequency',c['freq'])+inp('duration',extra='maxlength="80"')+inp('budget','number',False,'min="0" max="1000000000000" step="any" inputmode="decimal"')+area('details',550),
   name+inp('organisation',extra='autocomplete="organization" maxlength="100"')+mail+phone)
 group_html=''.join(group(i,c['steps'][i-1+(3 if job else 0)],g) for i,g in enumerate(groups,1))
 config=e(dumps({k:c[k] for k in ('tail','select','subjects','file_error','copied','copyfail','processing','saved','readfail')},ensure_ascii=False),quote=True)
 alternate=('contact.html' if job else 'careers.html')+'#scope'
 cities=''.join(f'<option value="{e(s)}"></option>' for s in c['cities'])
 extra=f'<button type="button" class="rq-primary" data-draft-download>{c["download"]}</button>' if job else ''
 return f'''<div class="rq" data-rq-mode="{key}" data-rq-config="{config}">
 <header class="rq-head"><div class="wrap rq-hero"><div>
  <h1>{e(title)}</h1><p class="rq-title">{e(tag)}</p><p>{e(intro)}</p>
 </div><aside><span aria-hidden="true">01 / 03</span><a href="#scope">{e("ابدأ الطلب" if lang=="ar" else "Start request")}</a><a href="{alternate}">{e(c["alternate"][1 if job else 0])}</a>{f'<a href="#find-us">{("الموقع والقنوات" if lang == "ar" else "Location and channels")}</a>' if not job else ""}</aside></div></header>
 <section class="wrap rq-layout" id="scope" aria-label="{e(title)}">
  <div><form id="rq-form" hidden aria-label="{e(title)}"><p class="rq-mandatory">{e(c["mandatory"])}</p>{group_html}<datalist id="rq-cities">{cities}</datalist>
  <div class="rq-actions"><button class="rq-primary" type="submit">{e(c["review"])}</button></div></form>
  <section class="rq-review" data-draft hidden aria-labelledby="rq-review-title"><h2 id="rq-review-title" tabindex="-1">{e(c["ready"])}</h2><p>{e(c["cvhelp" if job else "mailhelp"])}</p><pre data-draft-body dir="auto"></pre>
  <div class="rq-actions">{extra}<a data-draft-email class="{'rq-secondary' if job else 'rq-primary'}" href="mailto:info@zndco.com">{e(c["manual" if job else "emailbtn"])}</a><button type="button" class="rq-secondary" data-draft-copy>{e(c["copy"])}</button></div>
  <p role="status" data-draft-status></p></section></div>
  <aside class="rq-guide" id="contact"><h2>{e(c["help"])}</h2><p>{e(c["local"])}</p><a href="mailto:info@zndco.com"><span>{e(c["direct"])}</span><bdi>info@zndco.com</bdi></a><a href="tel:+966534000400"><bdi dir="ltr">+966 53 400 0400</bdi></a></aside>
 </section></div>'''
