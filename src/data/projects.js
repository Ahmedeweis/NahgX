// مشاريع نهج — بتتعرض في سلايدر "أعمالنا تحكي قصّتنا" وفي صفحة تفاصيل المشروع (/portfolio/:slug)
// العنوان والوصف والصورة نفس صفحة سابقة الأعمال (src/views/portfolio.vue)
//
// كل مشروع = جهة اشتغلنا معاها (تعاقد) + الحاجات اللي سلّمناها لها (deliverables)
//   image: صورة المشروع (أو لوجو الجهة مع logo: true → بيتعرض كامل على أبيض من غير قص)
//   clientLogo: لوجو الجهة — بيظهر في نص صورة الواير فريم لحد ما تيجي الصورة الحقيقية (اختياري)
//   location: مكان التنفيذ (اختياري)
//   كل الحقول اللي بعد image اختيارية: الصفحة بتعرض اللي موجود بس
//
// ⚠️ مؤقت: المشاريع اللي مالهاش غلاف متصمم صورتها واير فريم (placeholder)،
//    لحد ما يتعمل لها غلاف بهويتها واللوجو زي مداد وشارة ورُقي
import namaaCover from '@/assets/imgs/portfolio/namaa-cover.webp' // غلاف متصمم بهوية الجهة + اللوجو
import midadCover from '@/assets/imgs/portfolio/midad-cover.webp' // غلاف متصمم بهوية الجهة + اللوجو
import sharahCover from '@/assets/imgs/portfolio/sharah-cover.webp' // غلاف متصمم بهوية الجهة + اللوجو
import ruqiCover from '@/assets/imgs/portfolio/ruqi-cover.webp' // غلاف متصمم بهوية الجهة + اللوجو
// صورة مؤقتة (واير فريم) لحد ما تيجي صور المشاريع الحقيقية
import placeholder from '@/assets/imgs/portfolio/placeholder.webp'
// لوجوهات الجهات (من فولدر الشركاء) — مؤقتًا بتظهر في نص الواير فريم عشان يبان المشروع لأنهي جمعية
import nahjEduLogo from '@/assets/imgs/companies/company5.webp'
import sawaedLogo from '@/assets/imgs/companies/company3.webp'
import housingLogo from '@/assets/imgs/companies/company11.webp'
import cvGroupLogo from '@/assets/imgs/companies/company14.jpg'
import ajyalunaLogo from '@/assets/imgs/companies/company20.jpg'
import sultanLogo from '@/assets/imgs/companies/company21.jpg'
import villagesLogo from '@/assets/imgs/companies/company24.jpg'

export const projects = [
    {
        slug: 'namaa',
        tag: 'تنمية القطاع غير الربحي',
        title: 'جمعية نماء لتنمية القطاع غير الربحي',
        description: 'تعاقد متكامل مع جمعية نماء شمل الموقع الإلكتروني ومنصة كفاءة وملفات الحوكمة.',
        image: namaaCover,
        client: 'جمعية نماء',
        // TODO: جملة عن كل حاجة + سكرين شوت (image) + لينك (link) لو موجود
        deliverables: [
            { title: 'الموقع الإلكتروني' },
            { title: 'منصة كفاءة' },
            { title: 'ملفات الحوكمة' },
            { title: 'ملتقى عسير للمانحين', text: 'تنفيذ الملتقى بالقاعات والمحتوى والمتحدثين والتسويق، خلال أكتوبر ونوفمبر 2025.' },
        ],
    },
    {
        slug: 'midad',
        tag: 'تمكين الشباب',
        title: 'جمعية مداد لتمكين الشباب',
        description: 'تعاقد مع جمعية مداد شمل الموقع الإلكتروني ومنصة لإدارة المهام والأقسام والموظفين.',
        image: midadCover,
        client: 'جمعية مداد',
        deliverables: [
            { title: 'الموقع الإلكتروني' },
            { title: 'منصة إدارة المهام' },
        ],
    },
    {
        slug: 'sharah',
        tag: 'الأوقاف',
        title: 'مؤسسة شارة الوقفية',
        description: 'الموقع الرسمي لمؤسسة شارة الوقفية مع لوحة تحكم كاملة لإدارة المحتوى.',
        image: sharahCover,
        client: 'مؤسسة شارة الوقفية',
        deliverables: [
            { title: 'الموقع الإلكتروني' },
            { title: 'لوحة تحكم المحتوى' },
        ],
    },
    {
        slug: 'ruqi',
        tag: 'تمكين رأس المال البشري',
        title: 'جمعية رُقي لتمكين رأس المال البشري',
        description: 'الموقع الإلكتروني لجمعية رُقي مع لوحة تحكم لإدارة المحتوى.',
        image: ruqiCover,
        client: 'جمعية رُقي',
        deliverables: [
            { title: 'الموقع الإلكتروني' },
            { title: 'لوحة تحكم المحتوى' },
        ],
    },
    {
        slug: 'nahj-educational',
        tag: 'التعليم',
        title: 'جمعية نهج التعليمية',
        description: 'مشروعان تعليميان مع جمعية نهج التعليمية: توفير أجهزة تعليمية للطلاب، وبرنامج المتفوق ثون.',
        image: placeholder,
        clientLogo: nahjEduLogo,
        client: 'جمعية نهج التعليمية',
        deliverables: [
            { title: 'الأجهزة التعليمية', text: 'توفير وتوزيع 50 جهاز آيباد، لمدة شهر بدءًا من أكتوبر 2025.' },
            { title: 'المتفوق ثون', text: 'برنامج للطلاب يضم دورات وأنشطة قيمية وحياتية ورياضية ورحلات، لمدة 7 أشهر.' },
        ],
    },
    {
        slug: 'sultan-development',
        tag: 'تنمية المجتمع',
        title: 'جمعية التنمية الأهلية بحي الموظفين ومدينة سلطان',
        description: 'مشروع تنمية المواهب والهوايات: ورش ورحلات وندوات وتكريم وتوثيق.',
        image: placeholder,
        clientLogo: sultanLogo,
        client: 'جمعية التنمية الأهلية بحي الموظفين ومدينة سلطان',
        duration: '7 أشهر (من ديسمبر 2025)',
        deliverables: [
            { title: 'تنمية المواهب والهوايات', text: 'ورش ورحلات وندوات وتكريم وتوثيق، لمدة 7 أشهر بدءًا من ديسمبر 2025.' },
        ],
    },
    {
        slug: 'developmental-housing',
        tag: 'الإسكان والتوعية',
        title: 'جمعية الإسكان التنموي',
        description: 'مشروع سكن مستدام ومجتمع واعي: محتوى توعوي واستشارات بناء وفعاليات وورش.',
        image: placeholder,
        clientLogo: housingLogo,
        client: 'جمعية الإسكان التنموي',
        deliverables: [
            { title: 'سكن مستدام ومجتمع واعي', text: 'محتوى توعوي (فيديوهات ومنشورات)، واستشارات بناء، وفعاليات وورش.' },
        ],
    },
    {
        slug: 'ajyaluna',
        tag: 'التدريب وبناء القدرات',
        title: 'جمعية أجيالنا',
        description: 'أكاديمية إعداد المربين: حقائب تدريبية وأدلة رقمية واعتمادات وشراكات وقياس أثر.',
        image: placeholder,
        clientLogo: ajyalunaLogo,
        client: 'جمعية أجيالنا',
        duration: '4 أشهر (من ديسمبر 2025)',
        deliverables: [
            { title: 'أكاديمية إعداد المربين', text: 'حقائب تدريبية وأدلة رقمية واعتمادات وشراكات وقياس أثر، لمدة 4 أشهر بدءًا من ديسمبر 2025.' },
        ],
    },
    {
        slug: 'villages-development',
        tag: 'التمكين الاقتصادي',
        title: 'جمعية تنمية القرى',
        description: 'مشروع قرية منتجة: تأهيل 100 أسرة منتجة، ومعارض متنقلة، وتطوير المنتجات وتسويقها.',
        image: placeholder,
        clientLogo: villagesLogo,
        client: 'جمعية تنمية القرى',
        duration: 'من نوفمبر 2026 إلى أغسطس 2027',
        deliverables: [
            { title: 'قرية منتجة', text: 'تأهيل 100 أسرة منتجة، ومعارض متنقلة، وتطوير المنتجات وتسويقها.' },
        ],
    },
    {
        slug: 'sawaed',
        tag: 'التعليم',
        title: 'جمعية سواعد',
        description: 'مشروع أفق التمكين للتعليم: تصميم المشروع وجلب تمويله وتنفيذه وإغلاقه.',
        image: placeholder,
        clientLogo: sawaedLogo,
        client: 'جمعية سواعد',
        duration: 'حتى مارس 2027',
        location: 'الدمام',
        deliverables: [
            { title: 'أفق التمكين للتعليم', text: 'تصميم المشروع وجلب تمويله وتنفيذه وإغلاقه.' },
        ],
    },
    {
        slug: 'athar-youth',
        tag: 'التقنية والابتكار',
        title: 'جمعية أثر الشبابية',
        description: 'مشروع عبقري: مشروع تعليمي يصمّم فيه الطلاب روبوتات بمساعدة الذكاء الاصطناعي.',
        image: placeholder,
        client: 'جمعية أثر الشبابية',
        duration: 'حتى مايو 2027',
        location: 'جازان',
        deliverables: [
            { title: 'عبقري', text: 'مشروع تعليمي يصمّم فيه الطلاب روبوتات بمساعدة الذكاء الاصطناعي.' },
        ],
    },
    {
        slug: 'raed',
        tag: 'التطوع',
        title: 'جمعية رائد',
        description: 'مشروع تطوع المحترفين: التقديم على منحة صندوق دعم الجمعيات وتنفيذ المشروع.',
        image: placeholder,
        client: 'جمعية رائد',
        duration: 'حتى نهاية ديسمبر 2026',
        deliverables: [
            { title: 'تطوع المحترفين', text: 'التقديم على منحة صندوق دعم الجمعيات وتنفيذ المشروع.' },
        ],
    },
    {
        slug: 'cv-group',
        tag: 'المنح والبرامج',
        title: 'جماعة السيرة الذاتية',
        description: 'برنامج جماعة السيرة الذاتية: التقديم على منحة البرامج والمشاريع وتنفيذها.',
        image: placeholder,
        clientLogo: cvGroupLogo,
        client: 'جماعة السيرة الذاتية',
        duration: 'حتى مايو 2027',
        location: 'الرياض',
        deliverables: [
            { title: 'برنامج جماعة السيرة الذاتية', text: 'التقديم على منحة البرامج والمشاريع وتنفيذها.' },
        ],
    },
    {
        slug: 'almuather-development',
        tag: 'إدارة المنح',
        title: 'جمعية التنمية الأهلية بالمعذر',
        description: 'إغلاق المنح التشغيلية، ومنحتي «مهارات المستقبل» و«صلة الأسرة».',
        image: placeholder,
        client: 'جمعية التنمية الأهلية بالمعذر',
        deliverables: [
            { title: 'إغلاق المنح', text: 'إغلاق المنح التشغيلية، ومنحتي «مهارات المستقبل» و«صلة الأسرة».' },
        ],
    },
]

export const findProject = (slug) => projects.find((p) => p.slug === slug)
