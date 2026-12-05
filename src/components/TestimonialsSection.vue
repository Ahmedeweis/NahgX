<template>
    <section id="testimonials" class="py-16 md:py-24 bg-[#f0f0f0] overflow-hidden" aria-labelledby="testimonials-heading">
        <div class="max-w-[1500px] mx-auto px-4 sm:px-6 lg:px-10 xl:px-24">

            <!-- العنوان (الهيدر الموحّد) -->
            <SectionTitle id="testimonials-heading" title="آراء عملائنا" highlight="عملائنا" />

            <!-- السلايدر: الأسهم على الجناب في الكمبيوتر، وتحت الكروت في الموبايل -->
            <div class="t-slider mt-12 md:mt-16">
                <button type="button" class="t-arrow t-arrow--prev" :disabled="atStart" aria-label="الرأي السابق"
                    @click="go(-1)">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"
                        stroke-linejoin="round" aria-hidden="true">
                        <path d="M9 6l6 6-6 6" />
                    </svg>
                </button>

                <div ref="track" class="t-track" tabindex="0" aria-label="آراء العملاء" @scroll.passive="update">
                    <article v-for="(t, i) in testimonials" :key="i" class="t-card">
                        <div class="t-card__inner">
                            <!-- علامة الاقتباس -->
                            <svg class="t-card__quote" viewBox="0 0 48 36" fill="currentColor" aria-hidden="true">
                                <path
                                    d="M0 36V22.2C0 9.6 6 2.2 18 0l2 5.4C13.4 7.4 10.2 11.6 10 18h9v18H0Zm27 0V22.2C27 9.6 33 2.2 45 0l2 5.4c-6.6 2-9.8 6.2-10 12.6h9v18H27Z" />
                            </svg>

                            <!-- شعار الجمعية (أو أول حرف من الاسم لو مفيش شعار) -->
                            <img v-if="t.logo" :src="t.logo" :alt="t.org" class="t-card__avatar t-card__avatar--logo"
                                loading="lazy" />
                            <span v-else class="t-card__avatar t-card__avatar--initial">{{ t.name.charAt(0) }}</span>

                            <h3 class="t-card__name">{{ t.name }}</h3>
                            <p class="t-card__role">{{ t.role }}، {{ t.org }}</p>
                            <blockquote class="t-card__text">{{ t.quote }}</blockquote>
                        </div>
                    </article>
                </div>

                <button type="button" class="t-arrow t-arrow--next" :disabled="atEnd" aria-label="الرأي التالي"
                    @click="go(1)">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"
                        stroke-linejoin="round" aria-hidden="true">
                        <path d="M15 6l-6 6 6 6" />
                    </svg>
                </button>
            </div>

        </div>
    </section>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'
import SectionTitle from './SectionTitle.vue'

// شعارات الجمعيات (نفس لوجوهات سكشن الجهات): src/assets/imgs/companies/companyN
const logos = import.meta.glob('@/assets/imgs/companies/*.{webp,png,jpg,jpeg}', { eager: true, import: 'default' })
const logo = (n) => logos[Object.keys(logos).find((p) => p.split('/').pop().split('.')[0] === `company${n}`)] || ''

// ⚠️ بيانات مؤقتة (أسماء وآراء تجريبية): استبدلها بآراء حقيقية بموافقة أصحابها قبل النشر.
// logo: رقم اللوجو من فولدر companies، أو سيبه فاضي يظهر أول حرف من الاسم.
const testimonials = [
    {
        name: 'أ. عبدالله الشهري',
        role: 'رئيس مجلس الإدارة',
        org: 'جمعية البر الخيرية',
        quote: 'نقلتنا نهج من اجتهادات متفرقة إلى خطة استراتيجية واضحة بمؤشرات نقيسها كل ربع سنة، وصار مجلس الإدارة يتخذ قراراته بثقة.',
        logo: logo(1)
    },
    {
        name: 'أ. نورة القحطاني',
        role: 'المديرة التنفيذية',
        org: 'جمعية رعاية الأسرة',
        quote: 'أكثر ما ميّز الفريق هو الفهم العميق لبيئة القطاع غير الربحي. أنهينا متطلبات الحوكمة في وقت قياسي وبدون تعطيل لأعمالنا.',
        logo: logo(2)
    },
    {
        name: 'أ. فهد العتيبي',
        role: 'مدير تنمية الموارد',
        org: 'جمعية تحفيظ القرآن الكريم',
        quote: 'ساعدونا في بناء ملف منح احترافي، وكانت النتيجة شراكات جديدة مع جهات مانحة لم نكن نصل إليها من قبل.',
        logo: logo(3)
    },
    {
        name: 'أ. سارة الدوسري',
        role: 'مديرة البرامج والمشاريع',
        org: 'جمعية التنمية الأهلية',
        quote: 'منهجية قياس الأثر اللي بنوها معنا غيّرت طريقة كتابة تقاريرنا تمامًا، وصار عندنا أرقام حقيقية نعرضها على الداعمين.',
        logo: logo(4)
    },
    {
        name: 'أ. خالد الغامدي',
        role: 'أمين الصندوق',
        org: 'جمعية الإسكان الخيري',
        quote: 'من أول جلسة تشخيص عرفنا وين الخلل بالضبط. التزام بالمواعيد ومتابعة مستمرة حتى بعد انتهاء المشروع.',
        logo: logo(5)
    },
    {
        name: 'أ. ريم الحربي',
        role: 'مديرة الموارد البشرية',
        org: 'جمعية أصدقاء المرضى',
        quote: 'بنوا معنا الهيكل التنظيمي والأدلة الإجرائية من الصفر، وصار كل موظف يعرف دوره ومسؤولياته بوضوح.',
        logo: logo(6)
    }
]

// ===== السلايدر =====
const track = ref(null)
const atStart = ref(true)
const atEnd = ref(false)

// الصفحة عربي (RTL): scrollLeft بيبقى سالب، فبنشتغل بالقيمة المطلقة
const update = () => {
    const el = track.value
    if (!el) return
    const pos = Math.abs(el.scrollLeft)
    atStart.value = pos <= 2
    atEnd.value = pos >= el.scrollWidth - el.clientWidth - 2
}

// dir = 1 للتالي (يعني ناحية الشمال في RTL)، -1 للسابق
const go = (dir) => {
    const el = track.value
    if (!el) return
    const card = el.querySelector('.t-card')
    const gap = parseFloat(getComputedStyle(el).columnGap) || 0
    const step = card ? card.offsetWidth + gap : el.clientWidth
    el.scrollBy({ left: -dir * step, behavior: 'smooth' })
}

// بنحدّث حالة الأسهم كل ما مقاس السلايدر يتغير (تغيير حجم الشاشة أو تحميل الصور)
let ro
onMounted(() => {
    update()
    ro = new ResizeObserver(update)
    ro.observe(track.value)
})
onBeforeUnmount(() => ro?.disconnect())
</script>

<style scoped>
/* ===== السلايدر ===== */
.t-slider {
    position: relative;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 12px;
}

.t-track {
    order: 0;
    width: 100%;
    display: flex;
    gap: 20px;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    scrollbar-width: none;
    /* مساحة للظل عشان مايتقصّش */
    padding: 8px 4px 32px;
    margin: -8px -4px -20px;
    outline: none;
}

.t-track::-webkit-scrollbar {
    display: none;
}

.t-track:focus-visible {
    outline: 2px solid #4ACCAE;
    outline-offset: 4px;
    border-radius: 24px;
}

.t-track>.t-card {
    flex: 0 0 88%;
    scroll-snap-align: start;
}

@media (min-width: 768px) {
    .t-track {
        gap: 24px;
    }

    .t-track>.t-card {
        flex-basis: calc((100% - 24px) / 2);
    }
}

@media (min-width: 1024px) {
    .t-track>.t-card {
        flex-basis: calc((100% - 48px) / 3);
    }
}

/* الأسهم */
.t-arrow {
    order: 1;
    cursor: pointer;
    width: 52px;
    height: 52px;
    display: grid;
    place-items: center;
    border-radius: 9999px;
    background: #fff;
    color: #013035;
    box-shadow: 0 8px 24px -8px rgb(0 0 0 / 18%), inset 0 0 0 1px rgb(0 0 0 / 6%);
    transition: background-color 0.2s, color 0.2s, transform 0.2s, opacity 0.2s;
    z-index: 2;
}

.t-arrow svg {
    width: 22px;
    height: 22px;
}

.t-arrow:hover:not(:disabled) {
    background: #013035;
    color: #4ACCAE;
    transform: scale(1.06);
}

.t-arrow:focus-visible {
    outline: 2px solid #4ACCAE;
    outline-offset: 3px;
}

/* مفيش كروت تانية في الاتجاه ده: السهم بيبهت والماوس بيبقى ممنوع */
.t-arrow:disabled {
    opacity: 0.35;
    cursor: not-allowed;
    box-shadow: inset 0 0 0 1px rgb(0 0 0 / 6%);
}

/* في الكمبيوتر: الأسهم على جناب الكروت */
@media (min-width: 1280px) {
    .t-arrow {
        position: absolute;
        top: calc(50% - 26px);
    }

    .t-arrow--prev {
        right: -72px;
    }

    .t-arrow--next {
        left: -72px;
    }
}

/* ===== الكارت: حلقة فاتحة برا + جوا أبيض ===== */
.t-card {
    background: #F7F7F7;
    padding: 8px;
    border-radius: 22px;
    box-shadow: 0 18px 40px -12px rgb(0 0 0 / 10%), 0 2px 6px rgb(0 0 0 / 4%);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.t-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 24px 48px -12px rgb(0 0 0 / 14%), 0 2px 6px rgb(0 0 0 / 4%);
}

.t-card__inner {
    position: relative;
    height: 100%;
    background: #fff;
    border-radius: 16px;
    padding: 24px 24px 28px;
}

.t-card__quote {
    position: absolute;
    top: 26px;
    left: 24px;
    width: 46px;
    color: #E6E6E6;
}

.t-card__avatar {
    width: 64px;
    height: 64px;
    border-radius: 9999px;
    object-fit: cover;
    display: block;
}

.t-card__name {
    margin-top: 24px;
    font-size: 20px;
    font-weight: 600;
    color: #111;
}

.t-card__role {
    margin-top: 6px;
    font-size: 15px;
    font-weight: 500;
    color: #A3A3A3;
}

.t-card__text {
    margin-top: 18px;
    max-width: 92%;
    font-size: 17px;
    line-height: 1.65;
    color: #555;
}

@media (min-width: 768px) {
    .t-card__text {
        font-size: 18px;
    }
}

/* شعار الجمعية: دايرة بيضا والشعار جواها كامل (زي دواير سكشن الجهات) */
.t-card__avatar--logo {
    background: #fff;
    object-fit: contain;
    padding: 8px;
    box-shadow: inset 0 0 0 1px rgb(0 0 0 / 8%), 0 4px 12px -4px rgb(0 0 0 / 10%);
}

.t-card__avatar--initial {
    display: grid;
    place-items: center;
    background: #013035;
    color: #4ACCAE;
    font-size: 1.6rem;
    font-weight: 700;
}
</style>
