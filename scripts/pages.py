"""Public-facing bilingual copy for the static site. No private intake or client records."""
NAV={
'ar':dict(menu='القائمة',sectors='القطاعات',about='من نحن',projects='المشاريع',careers='التوظيف',contact='تواصل معنا',more='تفاصيل القطاع',all='جميع القطاعات',go='اطّلع على المجالات',enquire='ناقش احتياجك',status='نسخة تطويرية',areas='مجالات العمل',examples='أعمال الضيافة',talk='تواصل مع الشركة',career='استفسر عن التوظيف',project='اسأل عن خبرتنا',mail='البريد الإلكتروني',phone='الهاتف'),
'en':dict(menu='Menu',sectors='Sectors',about='About',projects='Projects',careers='Careers',contact='Contact',more='Sector details',all='All sectors',go='Explore the services',enquire='Discuss your needs',status='Development preview',areas='Areas of work',examples='Hospitality work',talk='Contact the company',career='Ask about careers',project='Ask about our experience',mail='Email',phone='Phone')
}
SECTORS=('catering','construction','logistics','hospitality')
def record(title,desc,section,intro,*rows):
 return dict(title=title,desc=desc,section=section,intro=intro,rows=rows)
AR={
'catering':record(('التموين','الغذائي والإعاشة'),'توريد الوجبات الفردية وعقود الإعاشة وخدمات الضيافة للشركات والجهات الحكومية والفعاليات.','خدمات التموين','نطاق الخدمة يتحدد حسب عدد الوجبات، ومكان التسليم، ومدة التوريد.',
 ('الوجبات الفردية','تجهيز وتوريد وجبات الإفطار والغداء بحسب احتياج الجهة.',None,None),
 ('عقود الإعاشة','توريد دوري للوجبات للشركات والمؤسسات والجهات الحكومية والخاصة.',None,None),
 ('ضيافة الاجتماعات والفعاليات','ترتيب خدمات الضيافة للاجتماعات والمؤتمرات والفعاليات بحسب الطلب.',None,None)),
'logistics':record(('الإمداد','واللوجستيات'),'التوريد والنقل والشحن وإدارة سلسلة الإمداد.','مجالات العمل','تواصل معنا لتوضيح نوع المواد وموقع الاستلام والتسليم.',
 ('التوريد والإمداد','تنسيق توريد المواد بحسب طبيعة الطلب.',None,None),
 ('النقل والشحن','خدمات النقل والشحن ضمن نطاق العمل المتفق عليه.',None,None),
 ('إدارة سلسلة الإمداد','تنسيق مراحل التوريد والنقل والتسليم.',None,None)),
'hospitality':record(('الضيافة','والتجزئة'),'المطاعم والمقاهي والبازارات، إلى جانب خدمات الضيافة للجهات والفعاليات.','أنشطة الضيافة والتجزئة','العلامات والأنشطة التجارية التي تعرضها زند الهنا.',
 ('مطعم الواحة','من أعمال الشركة في المطاعم، بجانب المقاهي والبازارات.',None,None,'alwaha'),
 ('هنا كافيه','علامة المقاهي ضمن أنشطة الشركة في الضيافة.',None,None,'hana'),
 ('البازارات والهدايا','بيع التحف والهدايا ضمن أنشطة التجزئة.',None,None,'bazaar'),
 ('التموين الغذائي','للوجبات المؤسسية وعقود الإعاشة والضيافة حسب الطلب.','catering.html','خدمات التموين')),
'about':record(('من نحن',),'شركة زند الهنا للتجارة تعمل في التموين الغذائي والإعاشة والمقاولات والإمداد والضيافة والتجزئة.','كيف نرتّب خدماتنا','يمكن للجهات التعرف على الخدمة المناسبة والتواصل بشأن نطاق العمل قبل طلب عرض.',
 ('التموين والضيافة','وجبات فردية وعقود إعاشة وضيافة اجتماعات وفعاليات.','catering.html','استكشف التموين'),
 ('المقاولات والإمداد','أعمال المقاولات والبنية التحتية، إلى جانب التوريد والنقل والشحن.','sectors.html','جميع القطاعات')),
'projects':record(('المشاريع',),'تعرّف على نماذج أعمال القطاعات، واستفسر عن الخبرات ذات الصلة بنطاق مشروعك.','أعمال ومجالات تنفيذ','نعرض الأعمال المسمّاة حيث تتوفر معلومات قابلة للنشر. وصف مجالات العمل أدناه لا يمثّل قائمة مشاريع منفذة.',
 ('مطعم الواحة','مثال منشور من أعمال الشركة في قطاع الضيافة.','hospitality.html#alwaha','عن مطعم الواحة'),
 ('المقاولات والبنية التحتية','مجالات عمل تشمل المباني والمرافق والطرق وشبكات الخدمات.','construction.html','مجالات المقاولات'),
 ('الإمداد والتموين الغذائي','خدمات التوريد والنقل والوجبات المؤسسية.','catering.html','مجالات التموين')),
'careers':record(('التوظيف',),'تواصل مع الشركة للاستفسار عن الفرص المتاحة.','الاستفسار عن الفرص','لا توجد شواغر منشورة في هذه النسخة.',
 ('للاستفسار عن وظيفة','اذكر التخصص والمدينة في رسالة إلى البريد العام للشركة. لا ترسل بيانات الهوية أو المستندات الحساسة دون طلب رسمي.',None,None)),
'contact':record(('تواصل معنا',),'اختر وسيلة التواصل المناسبة للاستفسار عن التموين أو المقاولات أو الإمداد أو الضيافة.','قبل التواصل','إذا كان استفسارك عن مشروع، اذكر نوع الخدمة والمدينة والنطاق المطلوب.',
 ('استفسارات التموين','حدّد عدد الوجبات، وتواريخ الخدمة، وطبيعة الطلب.',None,None),
 ('استفسارات المشاريع','اذكر موقع المشروع ووصفًا مختصرًا لنطاق العمل.',None,None))
}
EN={
'catering':record(('Food catering','& meal supply'),'Individual meals, recurring meal supply and event hospitality for organisations and public sector clients.','Catering services','Service depends on meal volumes, delivery location and contract duration.',
 ('Individual meals','Preparation and supply of individual breakfast and lunch meals according to client needs.',None,None),
 ('Recurring meal supply','Ongoing meal supply for companies, institutions and public and private organisations.',None,None),
 ('Meeting and event hospitality','Hospitality services for meetings, conferences and events by arrangement.',None,None)),
'logistics':record(('Supply','& logistics'),'Supply, transport, shipping and supply chain management.','Areas of work','Get in touch with the type of goods, collection point and delivery location.',
 ('Supply','Coordination of materials supply based on the request.',None,None),
 ('Transport and shipping','Transport and shipping within the agreed service scope.',None,None),
 ('Supply chain management','Coordination across supply, transport and delivery.',None,None)),
'hospitality':record(('Hospitality','& retail'),'Restaurants, cafés and bazaars, alongside hospitality services for organisations and events.','Hospitality and retail activities','The customer-facing names and activities presented by ZNDCO.',
 ('Al Waha Restaurant','Part of the company’s restaurant activities, alongside its cafés and bazaars.',None,None,'alwaha'),
 ('Hana Café','A café brand within the company’s hospitality activities.',None,None,'hana'),
 ('Bazaars and gifts','Gifts and decorative items within the retail activity.',None,None,'bazaar'),
 ('Food catering','For institutional meals, catering contracts and event hospitality.','catering.html','Catering services')),
'about':record(('About ZNDCO',),'ZND Alhana Trading Company works in catering and meal supply, construction, logistics, and hospitality and retail.','How our services are organised','Explore the relevant service and contact us about your scope before requesting a quote.',
 ('Catering and hospitality','Individual meals, recurring meal supply and event hospitality.','catering.html','Explore catering'),
 ('Construction and supply','General contracting and infrastructure, alongside supply, transport and shipping.','sectors.html','All sectors')),
'projects':record(('Projects',),'Explore examples and service areas, or ask about relevant experience for your project.','Work and service areas','Named work is listed where public information is available. Service areas below are not a list of completed projects.',
 ('Al Waha Restaurant','A publicly listed example of the company’s hospitality work.','hospitality.html#alwaha','About Al Waha'),
 ('Construction & infrastructure','Buildings, facilities, roads and utility networks.','construction.html','Construction services'),
 ('Supply and catering','Supply, logistics and institutional meal services.','catering.html','Catering services')),
'careers':record(('Careers',),'Contact the company to ask about available opportunities.','Career enquiries','No vacancies are listed in this preview.',
 ('Making an enquiry','Include your field and city when emailing the company’s general address. Do not send identity documents or sensitive records unless formally requested.',None,None)),
'contact':record(('Contact us',),'Contact us about catering, construction, supply and logistics, or hospitality.','Before getting in touch','For project enquiries, include the service, city and an outline of the work.',
 ('Catering enquiries','Include the estimated number of meals, service dates and type of request.',None,None),
 ('Project enquiries','Include the proposed location and a short description of the work.',None,None))
}
DATA={'ar':AR,'en':EN}
# Fleet services are described by capability, without client names, figures, or site details.
SECTORS=('catering','construction','logistics','fleet','hospitality')
AR['fleet']=record(('المركبات','والمعدات'),'تأجير المركبات وإدارة الأسطول وتأجير المعدات، مع دعم الصيانة والورش.','خدمات الأسطول والمعدات','يُحدَّد نوع المركبة أو المعدة وعددها ومدة التأجير حسب الطلب.',
 ('تأجير المركبات وإدارة الأسطول','خيارات تشمل الحافلات الصغيرة ومركبات النقل الخفيف والحافلات والمركبات الخدمية.',None,None),
 ('تأجير المعدات','معدات ثقيلة ومعدات مناولة المواد للعمل في الإنشاءات والخدمات اللوجستية.',None,None),
 ('الصيانة ودعم الأسطول','الصيانة الوقائية وإصلاح المركبات وخدمات الورش.',None,None))
EN['fleet']=record(('Vehicles','& equipment'),'Vehicle leasing, fleet management, equipment rental and workshop support.','Fleet and equipment services','Vehicle and equipment types, quantities and rental periods depend on the request.',
 ('Vehicle leasing and fleet management','Options include passenger vans, pickups, buses and utility vehicles.',None,None),
 ('Equipment rental','Heavy equipment and material handling machinery for construction and logistics work.',None,None),
 ('Fleet maintenance and support','Preventive maintenance, vehicle repairs and workshop support.',None,None))
AR['logistics']['rows']+= (('التخزين ومناولة المواد','خدمات المستودعات ومناولة المواد ضمن نطاق الخدمات اللوجستية.',None,None),)
EN['logistics']['rows']+= (('Warehousing and material handling','Warehousing and material handling within the logistics service scope.',None,None),)
AR['about']['desc']='شركة زند الهنا للتجارة تعمل في التموين والإعاشة والمقاولات والخدمات اللوجستية وتأجير المركبات والمعدات والضيافة والتجزئة.'
EN['about']['desc']='ZND Alhana Trading Company works in catering, construction, logistics, vehicle and equipment leasing, and hospitality and retail.'

# Expanded from the two company profiles; no client names, sensitive sites or dated counts.
AR['about']['desc']='تأسست شركة زند الهنا للتجارة عام 2019، ومقرها الرياض. تشمل أعمالها التموين والإعاشة والمقاولات والخدمات اللوجستية وتأجير المركبات والمعدات والضيافة والتجزئة.'
EN['about']['desc']='Founded in 2019 and based in Riyadh, ZND Alhana Trading Company works in catering, construction, logistics, fleet and equipment rental, and hospitality and retail.'
AR['about']['rows'] += (
 ('المركبات والمعدات','تأجير مركبات ومعدات ودعم للصيانة والتشغيل.','fleet.html','استكشف خدمات الأسطول'),
 ('الضيافة والتجزئة','تشغيل منافذ الضيافة والأنشطة التجارية.','hospitality.html','استكشف أنشطة الضيافة'))
EN['about']['rows'] += (
 ('Fleet and equipment','Vehicle and equipment rental, maintenance and operational support.','fleet.html','Explore fleet services'),
 ('Hospitality and retail','Operations for hospitality outlets and commercial activities.','hospitality.html','Explore hospitality'))
AR['logistics']['rows']=(
 ('التوريد والإمداد','تنسيق توريد المواد بحسب مواصفاتها وكمياتها ونطاق الطلب.',None,None),
 ('النقل والشحن','تنسيق النقل والاستلام والتسليم ضمن المسار والجدول المتفق عليهما.',None,None),
 ('إدارة سلسلة الإمداد','ربط التوريد والتخزين والمناولة والنقل ضمن نطاق عمل واحد.',None,None),
 ('التخزين ومناولة المواد','دعم المستودعات ومناولة المواد، مع ربط التخزين بترتيبات النقل عند الحاجة.',None,None))
EN['logistics']['rows']=(
 ('Supply','Materials supply coordination based on specifications, quantities and the scope of the request.',None,None),
 ('Transport and shipping','Transport, collection and delivery coordinated within the agreed route and schedule.',None,None),
 ('Supply chain management','Coordination across procurement, storage, handling and transport.',None,None),
 ('Warehousing and material handling','Warehouse and material handling support, coordinated with transport where required.',None,None))
AR['fleet']['rows']=(
 ('تأجير المركبات وإدارة الأسطول','فانات ركاب، ومركبات بيك أب، وحافلات، ومركبات خدمية متخصصة، مع خيارات لدعم إدارة الأسطول.',None,None),
 ('تأجير المعدات','رافعات ورافعات شوكية وحفارات ولوادر ومعدات تسوية ومناولة مواد.',None,None),
 ('الصيانة ودعم الأسطول','صيانة وقائية وإصلاح مركبات وخدمات ورش لدعم تشغيل الأسطول.',None,None))
EN['fleet']['rows']=(
 ('Vehicle leasing and fleet management','Passenger vans, pickup trucks, buses and specialised utility vehicles, with fleet management support options.',None,None),
 ('Equipment rental','Cranes, forklifts, excavators, loaders, graders and material handling machinery.',None,None),
 ('Fleet maintenance and support','Preventive servicing, repairs and workshop support for fleet operations.',None,None))
AR['catering']['rows']=(
 ('الوجبات الفردية','تجهيز وتوريد وجبات الإفطار والغداء حسب الكمية ومواعيد التسليم.',None,None),
 ('عقود الإعاشة','توريد دوري شهري أو سنوي للشركات والمؤسسات والجهات الحكومية والخاصة بحسب نطاق العقد.',None,None),
 ('ضيافة الاجتماعات والفعاليات','ضيافة الاجتماعات والمؤتمرات والفعاليات، بما فيها خيارات البوفيه حسب الطلب.',None,None),
 ('المخبوزات والحلويات','خيارات من المخبوزات والحلويات ضمن تجهيزات الضيافة والبوفيه.',None,None))
EN['catering']['rows']=(
 ('Individual meals','Preparation and supply of breakfast and lunch meals based on volumes and delivery schedules.',None,None),
 ('Recurring meal supply','Monthly or annual meal supply for companies, institutions and public and private organisations, depending on contract scope.',None,None),
 ('Meeting and event hospitality','Hospitality for meetings, conferences and events, with buffet service by arrangement.',None,None),
 ('Bakery and desserts','Bakery and dessert options as part of hospitality and buffet orders.',None,None))
AR['projects']['intro']='يعرض الملف التعريفي خبرات في تشغيل الضيافة وصيانة المركبات والمقاولات والإمداد. نفرّق هنا بين أمثلة التشغيل ونطاق الخدمات الممكنة.'
EN['projects']['intro']='The company profile describes experience in hospitality operations, fleet maintenance, construction and logistics. This page distinguishes operating examples from service categories.'
AR['projects']['rows'] += (('المركبات والورش','تأجير المركبات وإدارة الأسطول وخدمات الصيانة الوقائية والإصلاح.','fleet.html#workshop','دعم الأسطول'),)
EN['projects']['rows'] += (('Fleet and workshops','Vehicle leasing, fleet management, scheduled servicing and repairs.','fleet.html#workshop','Fleet support'),)
AR['contact']['desc']='يقع مقر زند الهنا للتجارة في الرياض. تواصل معنا بشأن التموين، المقاولات، الإمداد، تأجير المركبات والمعدات، أو الضيافة.'
EN['contact']['desc']='ZND Alhana Trading is based in Riyadh. Contact us about catering, construction, logistics, vehicle and equipment rentals, or hospitality.'
AR['contact']['rows'] += (('استفسارات المركبات والمعدات','اذكر نوع المركبة أو المعدة، والعدد، والمدينة، ومدة التأجير المطلوبة.',None,None),)
EN['contact']['rows'] += (('Fleet and equipment enquiries','Include the vehicle or equipment type, quantity, city and requested rental period.',None,None),)
