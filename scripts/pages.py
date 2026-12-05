"""Public-facing bilingual copy for the static site. No private intake or client records."""
NAV={
'ar':dict(menu='القائمة',sectors='القطاعات',about='من نحن',projects='المشاريع',careers='التوظيف',contact='تواصل معنا',more='تفاصيل القطاع',all='جميع القطاعات',go='اطّلع على المجالات',enquire='ناقش احتياجك',areas='مجالات العمل',examples='أعمال الضيافة',talk='تواصل مع الشركة',career='استفسر عن التوظيف',project='اسأل عن خبرتنا',mail='البريد الإلكتروني',phone='الهاتف'),
'en':dict(menu='Menu',sectors='Sectors',about='About',projects='Projects',careers='Careers',contact='Contact',more='Sector details',all='All sectors',go='Explore the services',enquire='Discuss your needs',areas='Areas of work',examples='Hospitality work',talk='Contact the company',career='Ask about careers',project='Ask about our experience',mail='Email',phone='Phone')
}
SECTORS=('catering','construction','logistics','hospitality')
def record(title,desc,section,intro,*rows):
 return dict(title=title,desc=desc,section=section,intro=intro,rows=rows)
AR={
'catering':record(('التموين','الغذائي والإعاشة'),'نجهّز الوجبات للجهات الحكومية والشركات، من الطلبات الفردية وعقود الإعاشة إلى ضيافة الفعاليات.','خدمات التموين','نطاق الخدمة يتحدد حسب عدد الوجبات، ومكان التسليم، ومدة التوريد.',
 ('الوجبات الفردية','تجهيز وتوريد وجبات الإفطار والغداء بحسب احتياج الجهة.',None,None),
 ('عقود الإعاشة','توريد دوري للوجبات للشركات والمؤسسات والجهات الحكومية والخاصة.',None,None),
 ('ضيافة الاجتماعات والفعاليات','ترتيب خدمات الضيافة للاجتماعات والمؤتمرات والفعاليات بحسب الطلب.',None,None)),
'logistics':record(('الإمداد','واللوجستيات'),'نتولى توريد المواد وتخزينها ونقلها، وننسّق معكم مواعيد الاستلام والتسليم.','مجالات العمل','أخبرنا بنوع المواد وأين نستلمها وأين نسلّمها.',
 ('التوريد والإمداد','تنسيق توريد المواد بحسب طبيعة الطلب.',None,None),
 ('النقل والشحن','خدمات النقل والشحن ضمن نطاق العمل المتفق عليه.',None,None),
 ('إدارة سلسلة الإمداد','تنسيق مراحل التوريد والنقل والتسليم.',None,None)),
'hospitality':record(('الضيافة','والتجزئة'),'ندير مطاعم ومقاهي ومنافذ بيع، ونقدّم خدمات ضيافة للجهات والفعاليات.','أنشطة الضيافة والتجزئة','من مطعم الواحة وهنا كافيه إلى منافذ الهدايا والتجزئة.',
 ('مطعم الواحة','أحد المطاعم التي تديرها زند الهنا.',None,None,'alwaha'),
 ('هنا كافيه','علامة المقاهي التابعة لزند الهنا.',None,None,'hana'),
 ('البازارات والهدايا','منافذ لبيع التحف والهدايا.',None,None,'bazaar'),
 ('التموين الغذائي','نجهّز الوجبات للجهات ونوفّر الإعاشة الدورية وضيافة الفعاليات حسب الطلب.','catering.html','خدمات التموين')),
'about':record(('من نحن',),'شركة زند الهنا للتجارة تعمل في التموين الغذائي والإعاشة والمقاولات والإمداد والضيافة والتجزئة.','كيف نرتّب خدماتنا','يمكن للجهات التعرف على الخدمة المناسبة والتواصل بشأن نطاق العمل قبل طلب عرض.',
 ('التموين والضيافة','وجبات فردية وعقود إعاشة وضيافة اجتماعات وفعاليات.','catering.html','استكشف التموين'),
 ('المقاولات والإمداد','أعمال المقاولات والبنية التحتية، إلى جانب التوريد والنقل والشحن.','sectors.html','جميع القطاعات')),
'projects':record(('المشاريع',),'تصفّح أعمال زند الهنا السابقة حسب الخدمة، واطّلع على المرافق التي تدعم تنفيذها.','أعمال ومجالات تنفيذ','نعرض الأعمال المسمّاة حيث تتوفر معلومات قابلة للنشر. وصف مجالات العمل أدناه لا يمثّل قائمة مشاريع منفذة.',
 ('مطعم الواحة','من أعمال الشركة في قطاع الضيافة.','hospitality.html#alwaha','عن مطعم الواحة'),
 ('المقاولات والبنية التحتية','مجالات عمل تشمل المباني والمرافق والطرق وشبكات الخدمات.','construction.html','مجالات المقاولات'),
 ('الإمداد والتموين الغذائي','خدمات التوريد والنقل والوجبات المؤسسية.','catering.html','مجالات التموين')),
'careers':record(('التوظيف',),'أرسل مسمّاك الوظيفي وخبرتك وسيرتك الذاتية للاستفسار عن فرص العمل.','الاستفسار عن الفرص','استفسر عن الفرص المتاحة.',
 ('للاستفسار عن وظيفة','اذكر التخصص والمدينة في رسالة إلى البريد العام للشركة. لا ترسل بيانات الهوية أو المستندات الحساسة دون طلب رسمي.',None,None)),
'contact':record(('تواصل معنا',),'اختر وسيلة التواصل المناسبة للاستفسار عن التموين أو المقاولات أو الإمداد أو الضيافة.','قبل التواصل','إذا كان استفسارك عن مشروع، اذكر نوع الخدمة والمدينة والنطاق المطلوب.',
 ('استفسارات التموين','حدّد عدد الوجبات، وتواريخ الخدمة، وطبيعة الطلب.',None,None),
 ('استفسارات المشاريع','اذكر موقع المشروع ووصفًا مختصرًا لنطاق العمل.',None,None))
}
EN={
'catering':record(('Food catering','& meal supply'),'We prepare individual meals, supply meals on a regular basis and cater for events for companies and public sector organisations.','Catering services','Service depends on meal volumes, delivery location and contract duration.',
 ('Individual meals','Preparation and supply of individual breakfast and lunch meals according to client needs.',None,None),
 ('Recurring meal supply','Ongoing meal supply for companies, institutions and public and private organisations.',None,None),
 ('Meeting and event hospitality','Hospitality services for meetings, conferences and events by arrangement.',None,None)),
'logistics':record(('Supply','& logistics'),'We source, store and transport goods, and agree collection and delivery times with you.','Areas of work','Tell us what you’re moving, where to collect it and where it needs to go.',
 ('Supply','Coordination of materials supply based on the request.',None,None),
 ('Transport and shipping','Transport and shipping within the agreed service scope.',None,None),
 ('Supply chain management','Coordination across supply, transport and delivery.',None,None)),
'hospitality':record(('Hospitality','& retail'),'We run restaurants, cafés and retail outlets, and provide hospitality for organisations and events.','Hospitality and retail activities','From Al Waha Restaurant and Hana Café to gift and retail outlets.',
 ('Al Waha Restaurant','A restaurant operated by ZNDCO.',None,None,'alwaha'),
 ('Hana Café','The ZNDCO café brand.',None,None,'hana'),
 ('Bazaars and gifts','Retail outlets for gifts and decorative items.',None,None,'bazaar'),
 ('Food catering','We prepare meals for organisations, supply meals under contract and cater for events.','catering.html','Catering services')),
'about':record(('About ZNDCO',),'ZND Alhana Trading Company works in catering and meal supply, construction, logistics, and hospitality and retail.','How our services are organised','Explore the relevant service and contact us about your scope before requesting a quote.',
 ('Catering and hospitality','Individual meals, recurring meal supply and event hospitality.','catering.html','Explore catering'),
 ('Construction and supply','General contracting and infrastructure, alongside supply, transport and shipping.','sectors.html','All sectors')),
'projects':record(('Projects',),'Browse ZNDCO’s past work by service and see the facilities that support it.','Work and service areas','Browse hospitality, contracting, catering and fleet services.',
 ('Al Waha Restaurant','Part of the company’s hospitality operations.','hospitality.html#alwaha','About Al Waha'),
 ('Construction & infrastructure','Buildings, facilities, roads and utility networks.','construction.html','Construction services'),
 ('Supply and catering','Supply, logistics and institutional meal services.','catering.html','Catering services')),
'careers':record(('Careers',),'Tell us which role you’re looking for and share your experience and CV.','Career enquiries','Ask about available opportunities.',
 ('Making an enquiry','Include your field and city when emailing the company’s general address. Do not send identity documents or sensitive records unless formally requested.',None,None)),
'contact':record(('Contact us',),'Contact us about catering, construction, supply and logistics, or hospitality.','Before getting in touch','For project enquiries, include the service, city and an outline of the work.',
 ('Catering enquiries','Include the estimated number of meals, service dates and type of request.',None,None),
 ('Project enquiries','Include the proposed location and a short description of the work.',None,None))
}
DATA={'ar':AR,'en':EN}
# Fleet services are described by capability, without client names, figures, or site details.
SECTORS=('catering','construction','logistics','fleet','hospitality')
AR['fleet']=record(('المركبات','والمعدات'),'نؤجّر المركبات والمعدات، وندير الأساطيل ونتولى صيانتها في الورش.','خدمات الأسطول والمعدات','حدّد الفئة والعدد والمدة لنناقش خيارات التأجير.',
 ('تأجير المركبات وإدارة الأسطول','خيارات تشمل الحافلات الصغيرة ومركبات النقل الخفيف والحافلات والمركبات الخدمية.',None,None),
 ('تأجير المعدات','معدات ثقيلة ومعدات مناولة المواد للعمل في الإنشاءات والخدمات اللوجستية.',None,None),
 ('الصيانة ودعم الأسطول','الصيانة الوقائية وإصلاح المركبات وخدمات الورش.',None,None))
EN['fleet']=record(('Vehicles','& equipment'),'We rent out vehicles and equipment, manage fleets and provide workshop servicing.','Fleet and equipment services','Tell us what you need, how many and for how long, so we can discuss the rental options.',
 ('Vehicle leasing and fleet management','Options include passenger vans, pickups, buses and utility vehicles.',None,None),
 ('Equipment rental','Heavy equipment and material handling machinery for construction and logistics work.',None,None),
 ('Fleet maintenance and support','Preventive maintenance, vehicle repairs and workshop support.',None,None))
AR['logistics']['rows']+= (('التخزين ومناولة المواد','خدمات المستودعات ومناولة المواد ضمن نطاق الخدمات اللوجستية.',None,None),)
EN['logistics']['rows']+= (('Warehousing and material handling','Warehousing and material handling within the logistics service scope.',None,None),)
AR['about']['desc']='شركة زند الهنا للتجارة تعمل في التموين والإعاشة والمقاولات والخدمات اللوجستية وتأجير المركبات والمعدات والضيافة والتجزئة.'
EN['about']['desc']='ZND Alhana Trading Company works in catering, construction, logistics, vehicle and equipment leasing, and hospitality and retail.'

# Expanded from the two company profiles; no client names, sensitive sites or dated counts.
AR['about']['desc']='تأسست شركة زند الهنا للتجارة عام 2019 في المملكة العربية السعودية. تشمل أعمالها التموين والإعاشة والمقاولات والخدمات اللوجستية وتأجير المركبات والمعدات والضيافة والتجزئة.'
EN['about']['desc']='Founded in 2019 in Saudi Arabia, ZND Alhana Trading Company works in catering, construction, logistics, fleet and equipment rental, and hospitality and retail.'
AR['about']['rows'] += (
 ('المركبات والمعدات','تأجير مركبات ومعدات ودعم للصيانة والتشغيل.','fleet.html','استكشف خدمات الأسطول'),
 ('الضيافة والتجزئة','تشغيل منافذ الضيافة والأنشطة التجارية.','hospitality.html','استكشف أنشطة الضيافة'))
EN['about']['rows'] += (
 ('Fleet and equipment','Vehicle and equipment rental, maintenance and operational support.','fleet.html','Explore fleet services'),
 ('Hospitality and retail','Operations for hospitality outlets and commercial activities.','hospitality.html','Explore hospitality'))
AR['logistics']['rows']=(
 ('التوريد والإمداد','ننسّق توريد المواد بالكميات والمواصفات المطلوبة.',None,None),
 ('النقل والشحن','نرتّب استلام الشحنة ونقلها وتسليمها وفق المسار والموعد المتفق عليهما.',None,None),
 ('إدارة سلسلة الإمداد','ننسّق التوريد والتخزين والمناولة والنقل ضمن طلب واحد.',None,None),
 ('التخزين ومناولة المواد','نساعد في تخزين المواد ومناولتها، ونرتّب النقل عند الحاجة.',None,None))
EN['logistics']['rows']=(
 ('Supply','We arrange supplies to the quantities and specifications you need.',None,None),
 ('Transport and shipping','We collect, transport and deliver goods to the agreed schedule and route.',None,None),
 ('Supply chain management','We coordinate sourcing, storage, handling and transport as one service.',None,None),
 ('Warehousing and material handling','We help with storage and handling and arrange transport when needed.',None,None))
AR['fleet']['rows']=(
 ('تأجير المركبات وإدارة الأسطول','نوفر فانات وحافلات لنقل الركاب، ومركبات بيك أب ومركبات خدمية. ويمكننا دعم إدارة الأسطول أيضًا.',None,None),
 ('تأجير المعدات','اختر من معدات الرفع والمناولة والحفر والتسوية، مثل الرافعات الشوكية والحفارات واللوادر.',None,None),
 ('الصيانة ودعم الأسطول','نفحص المركبات وننفّذ الصيانة الوقائية والإصلاحات في الورش.',None,None))
EN['fleet']['rows']=(
 ('Vehicle leasing and fleet management','Hire passenger vans, pickups, buses or specialist utility vehicles. Fleet management support is also available.',None,None),
 ('Equipment rental','Available categories include cranes, forklifts, excavators, loaders, graders and handling equipment.',None,None),
 ('Fleet maintenance and support','Our workshops carry out preventive servicing and vehicle repairs.',None,None))
AR['catering']['rows']=(
 ('الوجبات الفردية','نجهّز الإفطار والغداء في عبوات فردية، ونورّدهما بالكميات وفي المواعيد المتفق عليها.',None,None),
 ('عقود الإعاشة','نورّد الوجبات بانتظام للشركات والمؤسسات والجهات الحكومية والخاصة، بعقود شهرية أو سنوية.',None,None),
 ('ضيافة الاجتماعات والفعاليات','نقدّم الضيافة للاجتماعات والمؤتمرات والفعاليات، ونجهّز البوفيه عند الطلب.',None,None),
 ('المخبوزات والحلويات','يمكن إضافة المخبوزات والحلويات إلى طلب الضيافة أو البوفيه.',None,None))
EN['catering']['rows']=(
 ('Individual meals','We pack breakfast and lunch in individual portions and deliver the agreed quantities on schedule.',None,None),
 ('Recurring meal supply','Companies, institutions and public or private organisations can arrange regular meal deliveries under monthly or annual contracts.',None,None),
 ('Meeting and event hospitality','We cater for meetings, conferences and events, and can arrange a buffet.',None,None),
 ('Bakery and desserts','Add baked goods and desserts to a hospitality or buffet order.',None,None))
AR['projects']['intro']='اختر مجال العمل الذي تريد استكشافه، أو انتقل إلى سجل الأعمال والمرافق أدناه.'
EN['projects']['intro']='Explore a service area, or go to past performance and operating facilities below.'
AR['projects']['rows'] += (('المركبات والورش','تأجير المركبات وإدارة الأسطول وخدمات الصيانة الوقائية والإصلاح.','fleet.html#workshop','دعم الأسطول'),)
EN['projects']['rows'] += (('Fleet and workshops','Vehicle leasing, fleet management, scheduled servicing and repairs.','fleet.html#workshop','Fleet support'),)
AR['contact']['desc']='حدّد الخدمة التي تحتاجها، ثم جهّز تفاصيل مشروعك للتواصل مع زند الهنا.'
EN['contact']['desc']='Choose the service you need and put together your project enquiry for ZNDCO.'
AR['contact']['rows'] += (('استفسارات المركبات والمعدات','اذكر نوع المركبة أو المعدة، والعدد، والمدينة، ومدة التأجير المطلوبة.',None,None),)
EN['contact']['rows'] += (('Fleet and equipment enquiries','Include the vehicle or equipment type, quantity, city and requested rental period.',None,None),)
