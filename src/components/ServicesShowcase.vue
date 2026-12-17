<!--
  سكشن الخدمات "كل ما تحتاجه جمعيتك في مكان واحد"
  (الاقتراح 1 "قائمة جانبية" من الوايرفريم: _wireframe/نهج/كل ما تحتاجه/services-section-variations.html#v1)
  - يمين: قائمة الخدمات (ثابتة وانت بتسكرول في الكمبيوتر). في الموبايل بتبقى اسكرول بالعرض فوق
  - شمال: كارت تفاصيل الخدمة المختارة: الصورة والوصف و"محاور العمل"
  - الصور: صورتين لكل خدمة في src/assets/imgs/services/ — الأولى بالرقم (1 لحد 5) والتانية بالرقم + "-2" (1-2 لحد 5-2)
    (الصور التانية مؤقتة من Unsplash) — لو صورة ناقصة بيظهر مكانها بلوك غامق فيه أيقونة الخدمة
-->
<template>
    <!-- overflow-x-clip مش overflow-hidden: عشان القائمة الـ sticky تفضل شغالة -->
    <section id="services" class="py-16 md:py-24 overflow-x-clip" aria-labelledby="services-heading">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <!-- العنوان (الهيدر الموحّد) — بيطلع مع الصفحة عادي -->
            <SectionTitle id="services-heading" title="كل ما تحتاجه جمعيتك في مكان واحد" highlight="في مكان واحد" />
            <div class="mt-10 md:mt-14 grid lg:grid-cols-12 gap-5 lg:gap-8 items-start">
                <!-- القائمة (يمين) -->
                <ul ref="tabsEl" role="tablist" aria-label="الخدمات" aria-orientation="vertical"
                    class="svc-list relative lg:col-span-5 lg:sticky lg:top-24 flex lg:flex-col gap-3 overflow-x-auto lg:overflow-visible -mx-4 px-4 lg:mx-0 lg:px-0 -my-4 py-4 lg:my-0 lg:py-0"
                    @keydown="onKeydown">
                    <li v-for="(s, i) in services" :key="s.key" role="presentation"
                        class="shrink-0 w-[220px] sm:w-[260px] lg:w-auto">
                        <button :ref="(el) => (tabRefs[i] = el)" type="button" role="tab" :id="`svc-tab-${i}`"
                            aria-controls="svc-panel" :aria-selected="i === active" :tabindex="i === active ? 0 : -1"
                            class="svc-item" @click="select(i, true)">
                            <span class="svc-item__badge" v-html="icons[s.icon]"></span>
                            <span class="min-w-0">
                                <span class="block font-bold text-[15px] leading-6 text-nahg-dark">{{ s.title }}</span>
                                <span class="hidden lg:block text-sm text-nahg-dark-2 truncate">{{ s.short }}</span>
                            </span>
                        </button>
                    </li>
                </ul>
                <!-- كارت التفاصيل (شمال) -->
                <div id="svc-panel" role="tabpanel" :aria-labelledby="`svc-tab-${active}`"
                    class="lg:col-span-7 border border-nahg-aqua-4 bg-nahg-aqua-5 p-5 sm:p-8">
                    <!-- :key بيعيد رسم المحتوى مع كل اختيار فيشتغل أنيميشن الدخول -->
                    <div :key="active" class="svc-swap">
                        <!-- الهيدر: العنوان يمين والبادج (أيقونة + التاج) شمال -->
                        <div class="flex items-center justify-between gap-4">
                            <h3 class="min-w-0 text-xl sm:text-2xl font-bold leading-snug text-nahg-dark">{{ current.title }}</h3>
                            <span class="svc-badge">
                                <span v-html="icons[current.icon]"></span>
                                {{ current.tag }}
                            </span>
                        </div>
                        <div class="mt-5 h-px bg-nahg-aqua-4"></div>
                        <!-- صورتين جنب بعض -->
                        <div class="mt-5 grid grid-cols-2 gap-3">
                            <template v-for="(src, k) in current.imgs" :key="k">
                                <img v-if="src" :src="src" alt="" loading="lazy" class="svc-photo object-cover" />
                                <div v-else class="svc-photo svc-photo--empty" aria-hidden="true" v-html="icons[current.icon]"></div>
                            </template>
                        </div>
                        <p class="mt-5 text-[15px] sm:text-base leading-8 text-black">{{ current.desc }}</p>
                        <div class="mt-6 h-px bg-nahg-aqua-4"></div>
                        <h4 class="mt-6 text-sm font-bold text-nahg-dark">محاور العمل</h4>
                        <ol class="mt-3 bg-white shadow-[0_2px_15px_rgb(0_0_0/10%)] divide-y divide-nahg-dark-5">
                            <li v-for="(p, k) in current.pillars" :key="p.t" class="svc-row flex items-center gap-4 px-4 sm:px-5 py-4"
                                :style="{ '--i': k }">
                                <span class="svc-num">{{ pad(k + 1) }}</span>
                                <div class="min-w-0">
                                    <p class="font-bold text-nahg-dark">{{ p.t }}</p>
                                    <p class="text-sm text-nahg-dark-2 mt-0.5">{{ p.n }}</p>
                                </div>
                            </li>
                        </ol>
                        <div class="mt-7 flex items-center justify-between gap-4">
                            <router-link to="/services" class="svc-btn">
                                تفاصيل الخدمة <span aria-hidden="true">←</span>
                            </router-link>
                            <!-- السابق / التالي (في RTL: السهم اليمين = السابق) -->
                            <div class="flex items-center gap-2">
                                <button type="button" class="svc-step" aria-label="الخدمة السابقة"
                                    @click="select(active - 1, true)" v-html="icons.chevronRight"></button>
                                <button type="button" class="svc-step" aria-label="الخدمة التالية"
                                    @click="select(active + 1, true)" v-html="icons.chevronLeft"></button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <!-- زرار كل الخدمات (بستايل زرار الهيرو) -->
            <div class="text-center mt-14">
                <OffsetButton to="/services">كل الخدمات</OffsetButton>
            </div>
        </div>
    </section>
</template>
<script setup>
import { computed, onMounted, ref } from 'vue'
import SectionTitle from './SectionTitle.vue'
import OffsetButton from './OffsetButton.vue'
// الصور بالأرقام في src/assets/imgs/services/ (1 = أول خدمة ... 5 = آخر خدمة، و1-2 ... 5-2 = الصورة التانية)
const images = import.meta.glob('@/assets/imgs/services/*.{webp,png,jpg,jpeg}', { eager: true, import: 'default' })
const imgFor = (name) => {
    const path = Object.keys(images).find((p) => p.split('/').pop().split('.')[0] === name)
    return path ? images[path] : null
}
const services = [
    {
        key: 'strategy', icon: 'target', tag: 'تخطيط', imgs: [imgFor('1'), imgFor('1-2')],
        title: 'التخطيط الاستراتيجي والتشغيلي',
        short: 'من الرؤية إلى مؤشرات الأداء',
        desc: 'نبني لجمعيتك خطة واضحة تبدأ من الرؤية وتنتهي بمؤشرات أداء قابلة للقياس، وخطة تشغيلية تحوّل الأهداف إلى مبادرات ومهام يومية.',
        pillars: [
            { t: 'الرؤية والرسالة', n: 'نصيغ توجّه الجمعية ورسالتها بلغة واضحة.' },
            { t: 'الأهداف الاستراتيجية', n: 'نحوّل الرؤية إلى أهداف محددة على مدى سنوات الخطة.' },
            { t: 'الخطة التشغيلية', n: 'مبادرات ومهام ومسؤوليات وفق جدول زمني.' },
            { t: 'مؤشرات الأداء', n: 'مؤشرات قابلة للقياس لمتابعة التقدّم.' },
        ],
    },
    {
        key: 'governance', icon: 'shieldCheck', tag: 'حوكمة', imgs: [imgFor('2'), imgFor('2-2')],
        title: 'الحوكمة واللوائح التنظيمية',
        short: 'سياسات ولوائح متوافقة مع الأنظمة',
        desc: 'نصيغ السياسات واللوائح الداخلية المتوافقة مع الأنظمة واشتراطات الجهات المشرفة.',
        pillars: [
            { t: 'صياغة اللوائح الأساسية', n: 'لائحة أساسية متوافقة مع اشتراطات الجهات المشرفة.' },
            { t: 'بناء مصفوفة الصلاحيات', n: 'توضّح من يقرّر، ومن يعتمد، ومن ينفّذ.' },
            { t: 'السياسات والإجراءات الداخلية', n: 'سياسات مكتوبة تنظّم العمل اليومي.' },
            { t: 'الامتثال ومعايير الحوكمة', n: 'نهيّئ الجمعية لمعايير الحوكمة والتقييم.' },
        ],
    },
    {
        key: 'accounting', icon: 'calculator', tag: 'مالية', imgs: [imgFor('3'), imgFor('3-2')],
        title: 'الخدمات المحاسبية',
        short: 'دفاتر وقوائم مالية وامتثال زكوي',
        desc: 'نتولّى مسك الدفاتر وإعداد القوائم المالية، ونضمن امتثال الجمعية الزكوي والضريبي.',
        pillars: [
            { t: 'مسك الدفاتر اليومية', n: 'تسجيل القيود المحاسبية أولًا بأول.' },
            { t: 'إعداد القوائم المالية', n: 'قوائم دورية وسنوية جاهزة للاعتماد.' },
            { t: 'الإقرارات الزكوية والضريبية', n: 'إعداد الإقرارات ومتابعة مواعيد تقديمها.' },
            { t: 'التدقيق المالي', n: 'مراجعة داخلية تسبق المراجع الخارجي.' },
        ],
    },
    {
        key: 'projects', icon: 'chartLine', tag: 'مشاريع', imgs: [imgFor('4'), imgFor('4-2')],
        title: 'تصميم المشاريع وتقارير الأثر',
        short: 'مشاريع تنموية وتقارير أثر للمانحين',
        desc: 'نبني مشاريعكم التنموية ونتابع تنفيذها، ونصيغ تقارير الأثر والإنجاز للمانحين.',
        pillars: [
            { t: 'تصميم المبادرات التنموية', n: 'مشاريع مبنية على احتياج حقيقي وأهداف واضحة.' },
            { t: 'إدارة ومتابعة التنفيذ', n: 'متابعة الجدول الزمني والميزانية والمخرجات.' },
            { t: 'قياس الأثر الاجتماعي', n: 'أدوات لقياس التغيير الذي يُحدثه المشروع.' },
            { t: 'تقارير المانحين', n: 'تقارير إنجاز وأثر بصياغة احترافية.' },
        ],
    },
    {
        key: 'digital', icon: 'monitorSmartphone', tag: 'رقمي', imgs: [imgFor('5'), imgFor('5-2')],
        title: 'الحضور الرقمي والتسويق',
        short: 'هوية وموقع وحضور على المنصات',
        desc: 'هوية بصرية تعبّر عن رسالتكم، وموقع إلكتروني احترافي، وحضور مؤثر على منصات التواصل، وحملات تسويقية تستقطب المانحين والشركاء.',
        pillars: [
            { t: 'بناء الهوية البصرية', n: 'شعار وألوان وهوية تعبّر عن رسالتكم.' },
            { t: 'تطوير المواقع الإلكترونية', n: 'موقع احترافي سهل التصفح والتحديث.' },
            { t: 'إدارة منصات التواصل', n: 'محتوى منتظم وإدارة للحسابات وفق خطة شهرية.' },
            { t: 'الحملات الإعلانية والتعريفية', n: 'حملات تُوصل رسالتكم إلى جمهوركم والمانحين.' },
        ],
    },
]
const active = ref(0)
const current = computed(() => services[active.value])
const pad = (n) => String(n).padStart(2, '0')
const tabsEl = ref(null)
const tabRefs = []
// بيختار خدمة (ولو الرقم عدّى الآخر بيلف من الأول)
const select = (i, fromUser = false) => {
    const n = services.length
    active.value = (i + n) % n
    if (fromUser) revealTab(active.value)
}
// في الموبايل القائمة بتسكرول بالعرض: نخلي الخدمة المختارة في النص
const revealTab = (i) => {
    const box = tabsEl.value
    const tab = tabRefs[i]?.parentElement // الـ <li> (هو اللي ليه offsetLeft جوه القائمة)
    if (!box || !tab || window.matchMedia('(min-width: 1024px)').matches) return
    box.scrollTo({ left: tab.offsetLeft - (box.clientWidth - tab.clientWidth) / 2, behavior: 'smooth' })
}
// الكيبورد: في RTL السهم الشمال = اللي بعده
const onKeydown = (e) => {
    const step = { ArrowLeft: 1, ArrowDown: 1, ArrowRight: -1, ArrowUp: -1 }[e.key]
    let next
    if (step !== undefined) next = active.value + step
    else if (e.key === 'Home') next = 0
    else if (e.key === 'End') next = services.length - 1
    else return
    e.preventDefault()
    select(next, true)
    tabRefs[active.value]?.focus()
}
// نحمّل الصور كلها بدري عشان التبديل يبقى من غير ما الصورة تفضى لحظة
onMounted(() => {
    services.forEach((s) => {
        s.imgs.forEach((src) => {
            if (src) new Image().src = src
        })
    })
})
// أيقونات Lucide (خطية)
const svg = (paths) =>
    `<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths}</svg>`
const icons = {
    target: svg('<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>'),
    shieldCheck: svg('<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>'),
    calculator: svg('<rect width="16" height="20" x="4" y="2" rx="2"/><line x1="8" x2="16" y1="6" y2="6"/><line x1="16" x2="16" y1="14" y2="18"/><path d="M16 10h.01"/><path d="M12 10h.01"/><path d="M8 10h.01"/><path d="M12 14h.01"/><path d="M8 14h.01"/><path d="M12 18h.01"/><path d="M8 18h.01"/>'),
    chartLine: svg('<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="m19 9-5 5-4-4-3 3"/>'),
    monitorSmartphone: svg('<path d="M10 14v4"/><path d="M18 5a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h7"/><path d="M7 18h4"/><rect x="15" y="9" width="7" height="12" rx="2"/>'),
    chevronLeft: svg('<path d="m15 18-6-6 6-6"/>'),
    chevronRight: svg('<path d="m9 18 6-6-6-6"/>'),
}
</script>
<style scoped>
/* ===== القائمة ===== */
.svc-list {
    scrollbar-width: none;
}
.svc-list::-webkit-scrollbar {
    display: none;
}
.svc-item {
    position: relative;
    display: flex;
    align-items: center;
    gap: 14px;
    width: 100%;
    padding: 14px 16px;
    border-radius: 0;
    /* من غير حدود: خلفية بيضا وشادو ناعم (زي كروت Articles في Template Three) */
    background: #fff;
    box-shadow: 0 2px 15px rgb(0 0 0 / 10%);
    text-align: start;
    cursor: pointer;
    isolation: isolate; /* عشان خلفية الهوفر (::after) تبقى ورا الكلام والأيقونة */
    transition: box-shadow 0.3s ease;
}
.svc-item:hover {
    box-shadow: 0 2px 15px rgb(0 0 0 / 20%);
}
/* هوفر (فكرة How It Works في Template Three): خلفية بتكبر من نص البوكس لحد ما تملاه */
.svc-item::after {
    content: '';
    position: absolute;
    left: 50%;
    top: 50%;
    z-index: -1;
    width: 0;
    height: 0;
    border-radius: inherit;
    background: #E6F4F5;
    transform: translate(-50%, -50%);
    transition: width 0.4s ease, height 0.4s ease;
}
/* الأكتف بيفضل مليان دايمًا (نفس شكل الهوفر) */
.svc-item:hover::after,
.svc-item[aria-selected="true"]::after {
    width: 100%;
    height: 100%;
}
.svc-item__badge {
    flex-shrink: 0;
    display: grid;
    place-items: center;
    width: 46px;
    height: 46px;
    border-radius: 14px;
    /* كل الأيقونات غامقة (مش المختارة بس) — المختارة بتبان بالشادو الأغمق والشريط الجانبي */
    background: #163F45;
    color: #fff;
}
.svc-item[aria-selected="true"] {
    box-shadow: 0 2px 15px rgb(0 0 0 / 20%);
}
/* شريط صغير على جنب العنصر المختار */
.svc-item::before {
    content: '';
    position: absolute;
    inset-block: 0;
    inset-inline-start: 0;
    width: 4px;
    border-radius: 0;
    background: #79CDCF;
    opacity: 0;
    transition: opacity 0.2s ease;
}
.svc-item[aria-selected="true"]::before {
    opacity: 1;
}
/* ===== كارت التفاصيل ===== */
/* البادج اللي جنب العنوان (أيقونة الخدمة + التاج) */
.svc-badge {
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
    color: #163F45;
    background: #DDF1F2;
}
.svc-badge :deep(svg) {
    width: 16px;
    height: 16px;
}
/* الصورتين */
.svc-photo {
    width: 100%;
    height: 120px;
    border-radius: 12px;
    background: #DDF1F2;
}
@media (min-width: 640px) {
    .svc-photo {
        height: 170px;
    }
}
.svc-photo--empty {
    display: grid;
    place-items: center;
    background: #163F45;
    color: #79CDCF;
}
.svc-photo--empty :deep(svg) {
    width: 40px;
    height: 40px;
}
.svc-num {
    flex-shrink: 0;
    display: grid;
    place-items: center;
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: #DDF1F2;
    color: #163F45;
    font-weight: 800;
    font-size: 13px;
    font-variant-numeric: tabular-nums;
}
.svc-btn {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    height: 46px;
    padding-inline: 22px;
    border-radius: 12px;
    background: #163F45;
    color: #fff;
    font-weight: 700;
    font-size: 15px;
    transition: background-color 0.2s ease, gap 0.2s ease;
}
.svc-btn:hover {
    background: #0f3035;
    gap: 14px;
}
.svc-step {
    display: grid;
    place-items: center;
    width: 42px;
    height: 42px;
    border-radius: 12px;
    border: 1px solid #C6CFD1;
    background: #fff;
    color: #163F45;
    cursor: pointer;
    transition: border-color 0.2s ease;
}
.svc-step:hover {
    border-color: #163F45;
}
.svc-item:focus-visible,
.svc-step:focus-visible,
.svc-btn:focus-visible {
    outline: 2px solid #79CDCF;
    outline-offset: 3px;
}
/* ===== الأنيميشن وقت التبديل ===== */
.svc-swap {
    animation: svc-in 0.38s cubic-bezier(0.2, 0.7, 0.2, 1) backwards;
}
.svc-row {
    animation: svc-in 0.42s cubic-bezier(0.2, 0.7, 0.2, 1) backwards;
    animation-delay: calc(var(--i, 0) * 60ms);
}
@keyframes svc-in {
    from {
        opacity: 0;
        transform: translateY(8px);
    }
    to {
        opacity: 1;
        transform: none;
    }
}
@media (prefers-reduced-motion: reduce) {
    .svc-swap,
    .svc-row {
        animation: none;
    }
    .svc-item,
    .svc-item::before,
    .svc-item::after,
    .svc-btn {
        transition: none;
    }
}
</style>
