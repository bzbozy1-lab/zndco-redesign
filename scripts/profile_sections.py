"""Public business copy drawn from the company capability statement and catering brochure."""
# Each group: anchor, heading, standfirst, cards. Cards may link to a related sector.
GROUPS={
'ar':{
'index':[
 ('operations','من التجهيز إلى التشغيل','تعرّف على ما يدعم تنفيذ الخدمات، من المطابخ التجارية إلى الورش وساحة العمليات.',(
 ('brochure-kitchen','مطابخ التموين','تجهيز الإفطار والغداء وتوريد الوجبات للجهات والفعاليات.','catering.html#food-operations','التموين والإعاشة'),
 ('workshop-bays','ورش صيانة المركبات','صيانة وقائية وإصلاحات لدعم جاهزية الأسطول.','fleet.html#workshop','الورش والصيانة'),
 ('operations-yard','ساحة العمليات','تخزين المعدات وتجهيز المركبات وتنسيق مناولتها ونقلها.','logistics.html#yard','ساحة العمليات')))],
'about':[
 ('principles','كيف نعمل','شركة سعودية تأسست عام 2019، وتخدم الجهات الحكومية والخاصة في المملكة.',(
 ('brochure-kitchen','الجودة وسلامة الغذاء','نركّز في التموين على جودة التحضير، وحفظ الأغذية أثناء النقل، والتسليم في الموعد المتفق عليه.','catering.html#food-operations','قدرات التموين'),
 ('facility-team','الفرق المتخصصة','نوفر كوادر فنية ومساندة وإدارية لخدمات المقاولات واللوجستيات وتشغيل المرافق.','logistics.html#site-support','دعم التشغيل'),
 ('operations-yard','الجاهزية التشغيلية','تساند ساحة العمليات والورش تجهيز المركبات والمعدات وصيانتها بحسب نطاق العمل.','projects.html#work-visuals','المرافق والتشغيل')))],
'construction':[
 ('site-delivery','من الإنشاء إلى دعم المرافق','تشمل خدمات المقاولات أعمال المباني والبنية التحتية ودعم المواقع أثناء التشغيل.',(
 ('building-site','إنشاء المباني وتجديدها','مقاولات عامة وأعمال مدنية للمباني القائمة والجديدة، بحسب طبيعة المشروع.',None,None),
 ('site-renovation','تطوير المواقع وشبكات الخدمات','أعمال الطرق وشبكات المياه والصرف والتمديدات الكهربائية، وتجهيز المواقع المرتبطة بها.',None,None),
 ('facility-team','كوادر ودعم للمرافق','كوادر فنية ومساندة وإدارية لأعمال الإنشاء والخدمات التشغيلية، مع إمكانية تنسيق المعدات المطلوبة.','fleet.html#machinery','عرض المعدات')))],
'logistics':[
 ('yard','ساحة اللوجستيات والعمليات','تساند الساحة أعمال التخزين وتجهيز الأسطول ودعم عمليات الصيانة والنقل.',(
 ('operations-yard','تجهيز المركبات والمعدات','تُستخدم الساحة لتخزين المعدات وتجهيز المركبات قبل توزيعها على المشاريع ودعم الصيانة.',None,None),
 ('warehouse-handling','التخزين ومناولة المواد','تنسيق التخزين وحركة المواد وربطها بمواعيد الاستلام والتسليم.',None,None))),
 ('site-support','دعم تشغيل المواقع','خدمات إضافية يوردها الملف التعريفي لتلبية احتياجات المشاريع والمرافق.',(
 ('facility-team','الكوادر الفنية والمساندة والإدارية','توفير الأيدي العاملة والفرق الإدارية بحسب المهارات المطلوبة ونطاق التشغيل.',None,None),
 ('workshop-bays','إسناد المرافق والمواقع','دعم تشغيل المرافق والمواقع، بما يشمل تنسيق المعدات والمركبات وخدمات الورش عند الحاجة.','fleet.html#workshop','خدمات الورش')))],
'fleet':[
 ('fleet-capability','فئات الأسطول','خيارات تأجير وإدارة أسطول تُحدد بحسب عدد الركاب أو نوع الحمولة ومدة الاستخدام.',(
 ('passenger-vans','فانات الركاب','خيار لنقل فرق العمل أو مجموعات الركاب ضمن احتياجات الجهة.',None,None),
 ('pickup-trucks','مركبات البيك أب','مركبات نقل خفيف مناسبة لمهام المواقع ونقل الأدوات والمواد.',None,None),
 ('shuttle-buses','الحافلات والمركبات الخدمية','حافلات لنقل المجموعات، ومركبات خدمية متخصصة بحسب طبيعة المهمة.',None,None))),
 ('machinery','تأجير المعدات','معدات للإنشاءات والخدمات اللوجستية ومهام مناولة المواد وتسوية المواقع.',(
 ('equipment-lineup','الرفع والمناولة','رافعات ومعدات مناولة، بما فيها الرافعات الشوكية لتحريك المواد.',None,None),
 ('earthmoving','الحفر والتحميل والتسوية','حفارات ولوادر بعجلات ولوادر انزلاقية ومعدات تسوية للأعمال الأرضية.',None,None))),
 ('workshop','الورش وجاهزية الأسطول','ورشة مجهّزة وفنيون مختصون لدعم خدمات الصيانة والإصلاح.',(
 ('workshop-equipment','الصيانة الوقائية والإصلاح','تشمل خدمات الورشة الفحص والصيانة الوقائية ومعالجة أعطال المركبات.',None,None),
 ('operations-yard','تجهيز الأسطول','تدعم ساحة العمليات تجهيز المركبات والمعدات وتخزينها.','logistics.html#yard','ساحة العمليات')))],
'catering':[
 ('food-operations','من تجهيز الوجبات إلى تسليمها','التموين للجهات والشركات والفنادق والاجتماعات والفعاليات، بعقود دورية أو حسب المناسبة.',(
 ('boxed-meals','إفطار وغداء بعبوات فردية','تجهيز وجبات الإفطار والغداء وتعبئتها فرديًا، بخيارات تتناسب مع عدد الوجبات ومواعيد التسليم.',None,None),
 ('brochure-kitchen','مطابخ مجهّزة','تجهيز الوجبات في مطابخ تجارية مجهّزة، مع التركيز على الجودة وسلامة الأغذية.',None,None),
 ('cold-chain','سلسلة التبريد والتوصيل','تشمل خدمة التوريد الحفظ والتبريد والنقل عند الحاجة، مع تنسيق التسليم في الموعد المتفق عليه.',None,None),
 ('brochure-buffet','بوفيهات ومخبوزات وحلويات','خيارات لضيافة الاجتماعات والمؤتمرات والفعاليات الرسمية والخاصة، بما فيها المخبوزات والحلويات.',None,None)))],
'hospitality':[
 ('oasis','الواحة والأنشطة التجارية','مجمّع الواحة مثال على تشغيل زند الهنا لمرافق الضيافة والتجزئة.',(
 ('oasis-frontage','مجمّع الواحة التجاري','يجمع المشروع منافذ للأطعمة والمشروبات وأنشطة البيع بالتجزئة ضمن مرفق تجاري واحد.',None,None),
 ('cafe-interior','المقاهي ومنافذ التجزئة','يشمل نطاق التشغيل المقاهي وخدمات المطاعم والهدايا والأنشطة التجارية المرتبطة بها.',None,None)))],
'projects':[
 ('work-visuals','المرافق والتشغيل','ثلاثة مرافق يبيّن فيها الملف كيف تدعم زند الهنا الإمداد والصيانة والضيافة.',(
 ('workshop-bays','ورشة صيانة المركبات','مرفق للصيانة الوقائية والإصلاح ودعم جاهزية الأسطول.','fleet.html#workshop','الورش والصيانة'),
 ('operations-yard','ساحة اللوجستيات والعمليات','مرفق لتخزين المعدات وتجهيز الأسطول ودعم الصيانة والعمليات اللوجستية.','logistics.html#yard','عن الساحة'),
 ('oasis-frontage','مجمّع الواحة التجاري','مثال على تشغيل منافذ الضيافة والأطعمة والمشروبات والتجزئة.','hospitality.html#oasis','عن المجمّع')))]
},
'en':{
'index':[
 ('operations','From preparation to operations','See what supports service delivery, from commercial kitchens to workshops and fleet staging.',(
 ('brochure-kitchen','Commercial catering kitchens','Breakfast and lunch preparation and meal delivery for organisations and events.','catering.html#food-operations','Explore catering'),
 ('workshop-bays','Vehicle maintenance workshop','Preventive maintenance and repairs to keep vehicles available.','fleet.html#workshop','Workshop services'),
 ('operations-yard','Operations yard','Equipment storage, fleet staging, handling and transport coordination.','logistics.html#yard','Explore the operations yard')))],
'about':[
 ('principles','How we work','Founded in 2019, ZNDCO is a Saudi company serving public and private organisations in the Kingdom.',(
 ('brochure-kitchen','Quality and food safety','Catering focuses on preparation quality, food preservation in transit and delivery at the agreed time.','catering.html#food-operations','Catering capabilities'),
 ('facility-team','Specialist teams','Technical, support and administrative staff for contracting, logistics and facilities operations.','logistics.html#site-support','Operations support'),
 ('operations-yard','Operational readiness','The yard and workshops support vehicle and equipment preparation and maintenance.','projects.html#work-visuals','Facilities and operations')))],
'construction':[
 ('site-delivery','From construction to facility support','Services span buildings, infrastructure and support for operating sites.',(
 ('building-site','Building construction and renovation','General contracting and civil works for existing and new buildings, depending on the project.',None,None),
 ('site-renovation','Site development and utilities','Roads, water and sewer networks, electrical installations and associated site work.',None,None),
 ('facility-team','Staffing and facility support','Technical, support and administrative staff for construction and operations, with equipment coordination as needed.','fleet.html#machinery','Browse equipment')))],
'logistics':[
 ('yard','Logistics and operations yard','The yard supports equipment storage, fleet staging, maintenance and logistics operations.',(
 ('operations-yard','Fleet and equipment staging','The yard holds equipment, stages vehicles before deployment to projects and supports maintenance.',None,None),
 ('warehouse-handling','Storage and material handling','Storage and material movements coordinated with collection and delivery schedules.',None,None))),
 ('site-support','Site operations support','Additional capabilities for projects and facilities described in the company profile.',(
 ('facility-team','Technical, support and administrative staffing','Staffing for projects and operations based on required skills and scope.',None,None),
 ('workshop-bays','Facility and site support','Operational support for sites and facilities, including coordination of vehicles, equipment and workshop services where needed.','fleet.html#workshop','Workshop services')))],
'fleet':[
 ('fleet-capability','Fleet categories','Leasing and fleet management options based on passenger capacity, payload and rental duration.',(
 ('passenger-vans','Passenger vans','Transport for work crews or groups of passengers.',None,None),
 ('pickup-trucks','Pickup trucks','Light trucks for site work and moving tools and materials.',None,None),
 ('shuttle-buses','Buses and utility vehicles','Buses for groups and specialised utility vehicles for specific assignments.',None,None))),
 ('machinery','Equipment rental','Equipment for construction, logistics, material handling and earthworks.',(
 ('equipment-lineup','Lifting and handling','Cranes and material handling equipment, including forklifts.',None,None),
 ('earthmoving','Excavation, loading and grading','Excavators, wheel loaders, skid steer loaders and motor graders for earthworks.',None,None))),
 ('workshop','Workshop and fleet readiness','An equipped workshop with technicians for vehicle maintenance and repair.',(
 ('workshop-equipment','Preventive maintenance and repairs','Workshop services cover inspections, preventive servicing and vehicle repairs.',None,None),
 ('operations-yard','Fleet staging','The operations yard supports vehicle and equipment preparation and storage.','logistics.html#yard','About the yard')))],
'catering':[
 ('food-operations','From preparation to delivery','Catering for companies, institutions, hotels, meetings and events on a recurring or event basis.',(
 ('boxed-meals','Individually packed breakfast and lunch','Breakfast and lunch prepared and packed in individual portions, based on volumes and delivery times.',None,None),
 ('brochure-kitchen','Equipped kitchens','Commercial kitchens support meal preparation with a focus on food quality and safety.',None,None),
 ('cold-chain','Cold chain and delivery','Chilled storage and transport where required, with delivery coordinated for the agreed time.',None,None),
 ('brochure-buffet','Buffets, bakery and desserts','Buffets, baked goods and desserts for meetings, conferences and public or private events.',None,None)))],
'hospitality':[
 ('oasis','Oasis Plaza and commercial operations','Oasis Plaza is an example of ZNDCO’s hospitality and retail operations.',(
 ('oasis-frontage','Oasis Plaza','A commercial facility that brings food and beverage outlets and retail activities together.',None,None),
 ('cafe-interior','Cafés and retail outlets','Operations span cafés, food service, gift shops and associated retail activities.',None,None)))],
'projects':[
 ('work-visuals','Facilities and operations','Three facilities show how ZNDCO supports logistics, maintenance and hospitality.',(
 ('workshop-bays','Vehicle maintenance workshop','A facility for preventive servicing, repairs and fleet readiness.','fleet.html#workshop','About the workshop'),
 ('operations-yard','Logistics and operations yard','A facility for equipment storage, fleet staging, maintenance support and logistics.','logistics.html#yard','About the yard'),
 ('oasis-frontage','Oasis Plaza','An example of hospitality, food and beverage, and retail outlet operations.','hospitality.html#oasis','About Oasis Plaza')))]
}}

HISTORY={
'ar':('سجل الأعمال السابقة','نماذج للخبرات الواردة في الملف التعريفي، مرتبة بحسب نوع الجهة ونطاق الخدمة.',(
 ('جهات مؤسسية','تأجير المركبات ودعم النقل','توفير فانات ومركبات بيك أب ومركبات خدمية ومعدات دعم لوجستي.','fleet.html#fleet-capability'),
 ('مقاولو التشغيل','مساندة الأساطيل والورش','تأجير مركبات ودعم تشغيل الأسطول والصيانة والإمداد لمقاولي التشغيل.','fleet.html#workshop'),
 ('المرافق التجارية','تشغيل الضيافة والتجزئة','إدارة مرافق تجارية تشمل مقاهي ومنافذ تجزئة وهدايا.','hospitality.html#oasis'),
 ('الجهات الحكومية والتعليمية','المشاريع والخدمات المساندة','أعمال تنفيذ وخدمات دعم لجهات حكومية وتعليمية في المملكة.','logistics.html#site-support'),
 ('القطاع الخاص','المقاولات والإمداد والتشغيل','مقاولات وصيانة ولوجستيات ونقل ودعم تشغيل لقطاعات متنوعة في المملكة.','construction.html#site-delivery'))),
'en':('Past performance','Examples from the company profile, organised by customer type and scope of work.',(
 ('Institutions','Vehicle leasing and transport support','Passenger vans, pickup trucks, utility vehicles and logistics support equipment.','fleet.html#fleet-capability'),
 ('Operations contractors','Fleet and workshop support','Vehicle leasing, fleet support, maintenance and logistics for operations contractors.','fleet.html#workshop'),
 ('Commercial facilities','Hospitality and retail operations','Management of commercial facilities with cafés, retail outlets and gift shops.','hospitality.html#oasis'),
 ('Government and education','Projects and support services','Project execution and support services for government and educational organisations in Saudi Arabia.','logistics.html#site-support'),
 ('Private sector','Contracting, logistics and operations','Construction, maintenance, logistics, transport and operations support across industries in Saudi Arabia.','construction.html#site-delivery')))
}

PRINCIPLES={
'ar':('رؤيتنا ورسالتنا في التموين',(
 ('الرؤية','أن تكون زند الهنا الخيار الأول في التموين والإعاشة والضيافة من خلال خدمات مبتكرة وعالية الجودة.'),
 ('الرسالة','تقديم أغذية آمنة وخدمات تموين تلبّي احتياجات العملاء، من تجهيز الوجبات إلى التوصيل والضيافة.'),
 ('قيم العمل','الجودة وسلامة الغذاء والابتكار، والعمل بفريق متخصص.'))),
'en':('Our catering vision and mission',(
 ('Vision','To be the preferred choice for catering, meal supply and hospitality through innovative, high-quality services.'),
 ('Mission','To deliver safe food and catering that meet client needs, from meal preparation to delivery and hospitality.'),
 ('Values','Quality, food safety, innovation and a professional team.')))
}
