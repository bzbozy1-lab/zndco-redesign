"""Public business copy drawn from the company capability statement and catering brochure."""
# Each group: anchor, heading, standfirst, cards. Cards may link to a related sector.
GROUPS={
'ar':{
'index':[
 ('operations','من التجهيز إلى التشغيل','نجهّز الوجبات في المطابخ، ونصون المركبات في الورش، وننسّق تجهيز المعدات ونقلها من ساحة العمليات.',(
 ('brochure-kitchen','مطابخ التموين','نُعدّ الإفطار والغداء ونورّد الوجبات للجهات والفعاليات.','catering.html#food-operations','التموين والإعاشة'),
 ('workshop-bays','ورش صيانة المركبات','نفحص المركبات ونجري الصيانة ونصلح الأعطال في الورش.','fleet.html#workshop','الورش والصيانة'),
 ('operations-yard','ساحة العمليات','نخزّن المعدات ونجهّز المركبات ونرتّب مناولتها ونقلها.','logistics.html#yard','ساحة العمليات')))],
'about':[
 ('principles','كيف نعمل','',(
 ('brochure-kitchen','الجودة وسلامة الغذاء','نركّز في التموين على جودة التحضير، وحفظ الأغذية أثناء النقل، والتسليم في الموعد المتفق عليه.','catering.html#food-operations','قدرات التموين'),
 ('facility-team','الفرق المتخصصة','نوفر كوادر فنية ومساندة وإدارية لخدمات المقاولات واللوجستيات وتشغيل المرافق.','logistics.html#site-support','دعم التشغيل'),
 ('operations-yard','الجاهزية التشغيلية','تساند ساحة العمليات والورش تجهيز المركبات والمعدات وصيانتها بحسب نطاق العمل.','projects.html#work-visuals','المرافق والتشغيل')))],
'construction':[
 ('site-delivery','من الإنشاء إلى دعم المرافق','نعمل على المباني والبنية التحتية، ونساعد في تشغيل المواقع بعد تجهيزها.',(
 ('building-site','إنشاء المباني وتجديدها','ننفّذ أعمال المقاولات والأعمال المدنية في المباني الجديدة والقائمة.',None,None),
 ('site-renovation','تطوير المواقع وشبكات الخدمات','ننفّذ الطرق وشبكات المياه والصرف والتمديدات الكهربائية، ونجهّز المواقع المرتبطة بها.',None,None),
 ('facility-team','كوادر ودعم للمرافق','نوفر فرقًا فنية ومساندة وإدارية للإنشاء والتشغيل، وننسّق المعدات عند الحاجة.','fleet.html#machinery','عرض المعدات')))],
'logistics':[
 ('yard','ساحة اللوجستيات والعمليات','نستخدم الساحة للتخزين وتجهيز المركبات، ولتنسيق أعمال الصيانة والنقل.',(
 ('operations-yard','تجهيز المركبات والمعدات','نخزّن المعدات في الساحة، ونجهّز المركبات فيها قبل إرسالها إلى المشاريع أو للصيانة.',None,None),
 ('warehouse-handling','التخزين ومناولة المواد','نرتّب تخزين المواد ومناولتها بحسب مواعيد الاستلام والتسليم.',None,None))),
 ('site-support','دعم تشغيل المواقع','',(
 ('facility-team','فرق العمل للمواقع','نوفر العاملين والفريق الإداري بحسب المهارات التي يحتاجها الموقع.',None,None),
 ('workshop-bays','إسناد المرافق والمواقع','نساعد في تشغيل المرافق وننسّق المعدات والمركبات وخدمات الورش عند الحاجة.','fleet.html#workshop','خدمات الورش')))],
'fleet':[
 ('fleet-capability','فئات الأسطول','يعتمد اختيار المركبة على عدد الركاب أو نوع الحمولة، وعلى مدة الاستخدام.',(
 ('passenger-vans','فانات الركاب','لنقل فرق العمل أو مجموعات الركاب.',None,None),
 ('pickup-trucks','مركبات البيك أب','لنقل الأدوات والمواد الخفيفة بين المواقع.',None,None),
 ('shuttle-buses','الحافلات والمركبات الخدمية','حافلات للمجموعات، ومركبات خدمية للمهام المتخصصة.',None,None))),
 ('machinery','تأجير المعدات','نوفر معدات للمواقع الإنشائية وأعمال الرفع والمناولة وتسوية الأرض.',(
 ('equipment-lineup','الرفع والمناولة','رافعات للرفع، ورافعات شوكية ومعدات لمناولة المواد.',None,None),
 ('earthmoving','الحفر والتحميل والتسوية','حفارات ولوادر بعجلات أو انزلاقية، ومعدات لتسوية الأرض.',None,None))),
 ('workshop','الورش وجاهزية الأسطول','لدينا ورشة مجهّزة وفنيون لصيانة المركبات وإصلاحها.',(
 ('workshop-equipment','الصيانة الوقائية والإصلاح','يفحص الفنيون المركبات، ويُجرون الصيانة الوقائية ويصلحون الأعطال.',None,None),
 ('operations-yard','تجهيز الأسطول','نجهّز المركبات والمعدات في الساحة، ونخزّنها فيها قبل الاستخدام.','logistics.html#yard','ساحة العمليات')))],
'catering':[
 ('food-operations','من تجهيز الوجبات إلى تسليمها','يمكن للشركات والفنادق والجهات طلب توريد منتظم، أو ترتيب الضيافة لاجتماع أو فعالية.',(
 ('boxed-meals','إفطار وغداء بعبوات فردية','نعبّئ الإفطار والغداء في حصص فردية، ونرتّب العدد وموعد التسليم معكم.',None,None),
 ('brochure-kitchen','مطابخ مجهّزة','نُعدّ الوجبات في مطابخ تجارية مجهّزة، ونراعي جودة التحضير وسلامة الغذاء.',None,None),
 ('cold-chain','سلسلة التبريد والتوصيل','نحفظ الوجبات ونبرّدها أثناء النقل عند الحاجة، ونسلّمها في الموعد المتفق عليه.',None,None),
 ('brochure-buffet','بوفيهات ومخبوزات وحلويات','نجهّز البوفيهات للاجتماعات والمؤتمرات والفعاليات الرسمية والخاصة، مع خيارات للمخبوزات والحلويات.',None,None)))],
'hospitality':[
 ('oasis','الواحة والأنشطة التجارية','ندير في مجمّع الواحة أنشطة للأطعمة والمشروبات والتجزئة.',(
 ('oasis-frontage','مجمّع الواحة التجاري','يضمّ المجمّع منافذ للأطعمة والمشروبات ومتاجر للتجزئة في مكان واحد.',None,None),
 ('cafe-interior','المقاهي ومنافذ التجزئة','ندير المقاهي ومنافذ الطعام ومتاجر الهدايا، إلى جانب الأنشطة التجارية المرتبطة بها.',None,None)))],
'projects':[
 ('work-visuals','المرافق والتشغيل','نعتمد على الورشة في صيانة المركبات، وعلى ساحة العمليات في تجهيز الأسطول والمعدات.',(
 ('workshop-bays','ورشة صيانة المركبات','نفحص المركبات ونجري الصيانة والإصلاح لتبقى جاهزة للعمل.','fleet.html#workshop','الورش والصيانة'),
 ('operations-yard','ساحة اللوجستيات والعمليات','نستخدم الساحة لتخزين المعدات وتجهيز المركبات ودعم أعمال الصيانة والنقل.','logistics.html#yard','عن الساحة')))]
},
'en':{
'index':[
 ('operations','From preparation to operations','We prepare meals in the kitchens, service vehicles in the workshops, and get equipment ready to move from the operations yard.',(
 ('brochure-kitchen','Commercial catering kitchens','We prepare breakfast and lunch and deliver meals for organisations and events.','catering.html#food-operations','Explore catering'),
 ('workshop-bays','Vehicle maintenance workshop','The workshops inspect, service and repair vehicles.','fleet.html#workshop','Workshop services'),
 ('operations-yard','Operations yard','We store equipment, get vehicles ready and coordinate handling and transport.','logistics.html#yard','Explore the operations yard')))],
'about':[
 ('principles','How we work','',(
 ('brochure-kitchen','Quality and food safety','Catering focuses on preparation quality, food preservation in transit and delivery at the agreed time.','catering.html#food-operations','Catering capabilities'),
 ('facility-team','Specialist teams','Technical, support and administrative staff for contracting, logistics and facilities operations.','logistics.html#site-support','Operations support'),
 ('operations-yard','Operational readiness','The yard and workshops support vehicle and equipment preparation and maintenance.','projects.html#work-visuals','Facilities and operations')))],
'construction':[
 ('site-delivery','From construction to facility support','We work on buildings and infrastructure and support sites in operation.',(
 ('building-site','Building construction and renovation','We carry out general contracting and civil works for both new and existing buildings.',None,None),
 ('site-renovation','Site development and utilities','We work on roads, water and sewer networks, electrical installations and the sites they serve.',None,None),
 ('facility-team','Staffing and facility support','We provide technical, support and administrative staff and help arrange equipment when needed.','fleet.html#machinery','Browse equipment')))],
'logistics':[
 ('yard','Logistics and operations yard','We use the yard to store equipment, prepare the fleet and support maintenance and transport.',(
 ('operations-yard','Fleet and equipment staging','We store equipment and prepare vehicles in the yard before they head to projects. The yard also supports maintenance.',None,None),
 ('warehouse-handling','Storage and material handling','We plan storage and handling around collection and delivery times.',None,None))),
 ('site-support','Site operations support','',(
 ('facility-team','Site teams','We provide site and office staff based on the skills the work calls for.',None,None),
 ('workshop-bays','Facility and site support','We help run facilities and arrange vehicles, equipment or workshop services when needed.','fleet.html#workshop','Workshop services')))],
'fleet':[
 ('fleet-capability','Fleet categories','Choose a vehicle by passenger capacity or load, and by how long you need it.',(
 ('passenger-vans','Passenger vans','For moving work crews or groups of passengers.',None,None),
 ('pickup-trucks','Pickup trucks','For site work and moving tools and light materials.',None,None),
 ('shuttle-buses','Buses and utility vehicles','Choose a bus for groups or a specialist vehicle for the job.',None,None))),
 ('machinery','Equipment rental','Hire equipment for construction, logistics, handling and earthworks.',(
 ('equipment-lineup','Lifting and handling','Cranes for lifting, plus forklifts and other handling equipment.',None,None),
 ('earthmoving','Excavation, loading and grading','For earthworks, we offer excavators, wheel loaders, skid steers and motor graders.',None,None))),
 ('workshop','Workshop and fleet readiness','Our workshop is equipped for servicing and repairs, with technicians on hand.',(
 ('workshop-equipment','Preventive maintenance and repairs','Our technicians inspect vehicles, carry out preventive servicing and repair faults.',None,None),
 ('operations-yard','Fleet staging','We prepare and store vehicles and equipment in the yard.','logistics.html#yard','About the yard')))],
'catering':[
 ('food-operations','From preparation to delivery','Companies, institutions and hotels can arrange regular meal deliveries or book catering for a meeting or event.',(
 ('boxed-meals','Individually packed breakfast and lunch','We pack breakfast and lunch in individual portions and agree the quantities and delivery times with you.',None,None),
 ('brochure-kitchen','Equipped kitchens','We prepare meals in equipped commercial kitchens, with attention to food quality and safety.',None,None),
 ('cold-chain','Cold chain and delivery','We arrange chilled storage and transport when needed and deliver at the agreed time.',None,None),
 ('brochure-buffet','Buffets, bakery and desserts','We arrange buffets for meetings, conferences and public or private events, with baked goods and desserts available.',None,None)))],
'hospitality':[
 ('oasis','Oasis Plaza and commercial operations','Oasis Plaza is home to food, beverage and retail operations run by ZNDCO.',(
 ('oasis-frontage','Oasis Plaza','The plaza brings food and drink outlets and retail shops together in one place.',None,None),
 ('cafe-interior','Cafés and retail outlets','We operate cafés, food service outlets, gift shops and related retail businesses.',None,None)))],
'projects':[
 ('work-visuals','Facilities and operations','We service vehicles in the workshop and prepare the fleet and equipment in the operations yard.',(
 ('workshop-bays','Vehicle maintenance workshop','We inspect, service and repair vehicles to keep the fleet ready for work.','fleet.html#workshop','About the workshop'),
 ('operations-yard','Logistics and operations yard','We use the yard to store equipment, get vehicles ready and support maintenance and logistics.','logistics.html#yard','About the yard')))]
}}

HISTORY={
'ar':('سجل الأعمال السابقة','نماذج أعمال بحسب نوع الجهة ونطاق الخدمة.',(
 ('جهات مؤسسية','تأجير المركبات ودعم النقل','وفرنا فانات ومركبات بيك أب ومركبات خدمية ومعدات لأعمال الإمداد.','fleet.html#fleet-capability'),
 ('مقاولو التشغيل','مساندة الأساطيل والورش','أجّرنا المركبات لمقاولي التشغيل، وساعدنا في تشغيل الأسطول وصيانته وتلبية احتياجات الإمداد.','fleet.html#workshop'),
 ('المرافق التجارية','تشغيل الضيافة والتجزئة','أدرنا مرافق تجارية تضم مقاهي ومتاجر للتجزئة والهدايا.','hospitality.html#oasis'),
 ('الجهات الحكومية والتعليمية','المشاريع والخدمات المساندة','نفّذنا أعمالًا وقدّمنا خدمات مساندة لجهات حكومية وتعليمية في المملكة.','logistics.html#site-support'),
 ('القطاع الخاص','المقاولات والإمداد والتشغيل','نفّذنا أعمال المقاولات والصيانة، وقدّمنا خدمات الإمداد والنقل ودعم التشغيل لشركات في قطاعات مختلفة بالمملكة.','construction.html#site-delivery'))),
'en':('Past performance','Work examples by customer type and scope.',(
 ('Institutions','Vehicle leasing and transport support','We supplied vans, pickups, utility vehicles and equipment for logistics work.','fleet.html#fleet-capability'),
 ('Operations contractors','Fleet and workshop support','We rented vehicles to operations contractors and supported fleet operations, maintenance and logistics.','fleet.html#workshop'),
 ('Commercial facilities','Hospitality and retail operations','We managed commercial facilities with cafés, retail outlets and gift shops.','hospitality.html#oasis'),
 ('Government and education','Projects and support services','We carried out works and provided support for government and education organisations in Saudi Arabia.','logistics.html#site-support'),
 ('Private sector','Contracting, logistics and operations','We carried out construction and maintenance and provided logistics, transport and operations support to businesses across Saudi Arabia.','construction.html#site-delivery')))
}

PRINCIPLES={
'ar':('رؤيتنا ورسالتنا في التموين',(
 ('الرؤية','نطمح أن يختارنا العملاء أولًا للتموين والإعاشة والضيافة، بفضل جودة الخدمة وتطويرها باستمرار.'),
 ('الرسالة','نقدّم وجبات آمنة، ونرتّب التحضير والتوصيل والضيافة بما يناسب احتياج كل جهة.'),
 ('قيم العمل','نعتني بجودة الوجبات وسلامتها، ونطوّر طريقة عملنا مع فريق متخصص.'))),
'en':('Our catering vision and mission',(
 ('Vision','We aim to be clients’ first choice for catering, meal supply and hospitality by delivering good service and finding better ways to provide it.'),
 ('Mission','We prepare food safely and arrange delivery and hospitality around each client’s needs.'),
 ('Values','We focus on food quality and safety, and work with a specialist team to improve how we deliver.')))
}
