<!--
  سكشن الخدمات في الرئيسية: الهيدر الموحّد "كل ما تحتاجه جمعيتك في مكان واحد" + 4 كروت خدمات
  تصميم الكروت منقول من src/components/trash/ProgramCards.vue ("الأكثر طلبًا — استكشف أبرز برامجنا")
  (الوايرفريم اللي كان هنا: ServicesWireframe.vue)

  - كل كارت: صورة طويلة + اسم الخدمة + نقط (علامات صح) باللي بيدخل فيها + تحت: النجوم يمين والسعر (ر.س) شمال
  - 3 كروت في الصف (2 في التابلت)، والصف الأخير بيبدأ من اليمين
  - الموبايل: سلايدر بالعرض (الكارت في النص) وتحته صف بالعرض: سهم يمين ← النقط ← سهم شمال — والسحب شغال برضه
  - ⚠️ الأسعار والتقييمات مؤقتة — محتاجة الأرقام الحقيقية
  - كل الكروت عليها إطار ملوّن وظل ثابتين؛ الهوفر: الكارت بيطلع لفوق والإطار يغمق والصورة تكبر سنة
  - البيانات: src/data/services.js — والكارت بيودّي على صفحة الخدمة /services/:slug (ServiceDetails.vue)
  - الصور من غير وشوش (قاعدة صور الموقع): src/assets/imgs/trash/arc-*.webp
-->
<template>
    <!-- overflow-hidden: خطوط الديكور بتاعة الهيدر بتوصل لحافة الشاشة -->
    <section id="services" class="py-16 md:py-24 overflow-hidden" aria-labelledby="services-heading">
        <div class="max-w-6xl mx-auto px-4 sm:px-6">
            <SectionTitle v-if="showTitle" id="services-heading" title="كل ما تحتاجه جمعيتك في مكان واحد" />

            <div ref="track" class="pg-grid" :class="{ 'pg-grid--flush': !showTitle }" @scroll.passive="onScroll">
                <router-link v-for="s in services" :key="s.slug" :to="`/services/${s.slug}`" class="pg-card">
                    <div class="pg-card__media">
                        <img :src="s.img" alt="" loading="lazy" />
                    </div>

                    <h3 class="pg-card__title">{{ s.title }}</h3>

                    <ul class="pg-card__points">
                        <li v-for="p in s.points" :key="p.title">
                            <!-- علامة صح خارجة من دايرة مفتوحة (outline) -->
                            <svg class="pg-check" viewBox="0 0 24 24" width="21" height="21" fill="none"
                                stroke="currentColor" stroke-width="2.2" stroke-linecap="round"
                                stroke-linejoin="round" aria-hidden="true">
                                <path d="M21.8 10A10 10 0 1 1 17 3.34" />
                                <path d="m8.5 11 3.5 3.5L22 4.5" />
                            </svg>
                            {{ p.title }}
                        </li>
                    </ul>

                    <!-- النجوم يمين والسعر شمال -->
                    <div class="pg-card__meta">
                        <!-- الرقم ← نجمة ← التقدير (ممتاز / جيد جدًا / جيد) -->
                        <span class="pg-card__rating">
                            <bdi dir="ltr">{{ s.rating.toFixed(1) }}</bdi>
                            <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
                                <path fill="#F5A623"
                                    d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z" />
                            </svg>
                            <span class="pg-card__grade">{{ gradeOf(s.rating) }}</span>
                        </span>
                        <span class="pg-card__price">
                            <small>يبدأ من</small>
                            <bdi dir="ltr">{{ s.price }}</bdi> ر.س
                        </span>
                    </div>
                </router-link>
            </div>

            <!-- الموبايل بس: أسهم يمين وشمال + نقط (في RTL: السهم اليمين = اللي قبله، الشمال = اللي بعده) -->
            <div class="pg-nav" aria-label="التنقل بين الخدمات">
                <button type="button" class="pg-arrow" :disabled="active === 0" aria-label="الخدمة السابقة"
                    @click="go(active - 1)">
                    <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor"
                        stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                        <path d="m9 6 6 6-6 6" />
                    </svg>
                </button>
                <div class="pg-dots">
                    <button v-for="(s, i) in services" :key="s.slug" type="button" class="pg-dot"
                        :class="{ 'pg-dot--active': i === active }" :aria-label="`الخدمة ${i + 1}`"
                        :aria-current="i === active" @click="go(i)"></button>
                </div>
                <button type="button" class="pg-arrow" :disabled="active === services.length - 1"
                    aria-label="الخدمة التالية" @click="go(active + 1)">
                    <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor"
                        stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                        <path d="m15 6-6 6 6 6" />
                    </svg>
                </button>
            </div>

            <div v-if="moreTo" class="pg-more">
                <div class="pb-2 pe-2">
                    <OffsetButton :to="moreTo">المزيد</OffsetButton>
                </div>
            </div>
        </div>
    </section>
</template>

<script setup>
import { ref, computed } from 'vue'
import SectionTitle from './SectionTitle.vue'
import OffsetButton from './OffsetButton.vue'
import { services as allServices, gradeOf } from '@/data/services'

// الرئيسية: أول 6 كروت + زرار المزيد. صفحة الخدمات: limit=0 يعني الكل وبدون العنوان
const props = defineProps({
    limit: { type: Number, default: 6 },
    start: { type: Number, default: 0 },
    // لينك زرار "المزيد" تحت الكروت (فاضي = من غير زرار)
    moreTo: { type: String, default: '' },
    showTitle: { type: Boolean, default: true },
})
const services = computed(() => allServices.slice(props.start, props.limit ? props.start + props.limit : undefined))

// سلايدر الموبايل: الكروت جنب بعض بالعرض والأسهم بتحرّك كارت كارت
const track = ref(null)
const active = ref(0)

// المسافة بين بداية كارت والكارت اللي بعده
const stepOf = (el) => {
    const cards = el.children
    return cards.length > 1 ? Math.abs(cards[1].offsetLeft - cards[0].offsetLeft) : el.clientWidth
}

const go = (i) => {
    const el = track.value
    if (!el) return
    const idx = Math.max(0, Math.min(services.value.length - 1, i))
    // في RTL الـ scrollLeft بيبقى بالسالب: الكارت اللي بعده على الشمال
    el.scrollTo({ left: -idx * stepOf(el), behavior: 'smooth' })
    active.value = idx
}

const onScroll = () => {
    const el = track.value
    if (!el) return
    active.value = Math.min(services.value.length - 1, Math.round(Math.abs(el.scrollLeft) / stepOf(el)))
}
</script>

<style scoped>
/* 3 في الصف، والصف الأخير بيبدأ من اليمين (أول السطر في RTL) */
.pg-grid {
    --gap: 32px;
    --cols: 3;
    margin-top: 48px;
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-start;
    gap: var(--gap);
}

.pg-grid > * {
    width: calc((100% - (var(--cols) - 1) * var(--gap)) / var(--cols));
}

@media (max-width: 1023px) {
    .pg-grid {
        --cols: 2;
    }
}

/* الأسهم والنقط: مخفية غير في الموبايل */
.pg-nav {
    display: none;
}

/* الموبايل: سلايدر بالعرض — الكارت في النص وحتة من اللي قبله واللي بعده، وتحته صف الأسهم والنقط */
@media (max-width: 639px) {
    /* السلايدر بيوصل لحافة الشاشة (بيلغي الـ px-4 بتاع الكونتينر)،
       والكارت في النص: 32px من كل ناحية، يبان منها 20px من الكارت اللي قبله واللي بعده */
    .pg-grid {
        --gap: 12px;
        flex-wrap: nowrap;
        overflow-x: auto;
        scroll-snap-type: x mandatory;
        scrollbar-width: none;
        /* فوق وتحت: مساحة للظل والإطار عشان مايتقصّوش */
        padding: 8px 32px 28px;
        scroll-padding-inline: 32px;
        margin: 40px -16px -20px;
    }

    .pg-grid::-webkit-scrollbar {
        display: none;
    }

    .pg-grid > * {
        flex: 0 0 100%;
        width: auto;
        scroll-snap-align: center;
    }

    /* مفيش طلوع لفوق في اللمس (كان بيتقص جوه السلايدر) */
    .pg-card:hover,
    .pg-card:focus-visible {
        transform: none;
    }

    /* صف واحد بعرض السكشن (نفس عرض الكارت): السهمين على الأطراف والنقط في النص */
    .pg-nav {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-inline: 16px;
        /* بعيد عن الكروت وظلها (كان لازق في خلفية الكروت) */
        margin-top: 32px;
    }
}

.pg-arrow {
    display: grid;
    place-items: center;
    width: 46px;
    height: 46px;
    border-radius: 50%;
    border: 2px solid #163F45;
    color: #163F45;
    background: #fff;
    transition: background 0.2s ease, color 0.2s ease, opacity 0.2s ease;
}

.pg-arrow:not(:disabled):active {
    background: #163F45;
    color: #fff;
}

.pg-arrow:disabled {
    opacity: 0.3;
}

.pg-dots {
    display: flex;
    gap: 8px;
}

.pg-dot {
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: #C9E3E4;
    transition: width 0.25s ease, background 0.25s ease;
}

.pg-dot--active {
    width: 24px;
    background: #163F45;
}

/* الكارت: فيه padding عشان الإطار الملوّن يبقى حوالين الصورة والكلام */
.pg-card {
    display: flex;
    flex-direction: column;
    padding: 16px 16px 22px;
    border-radius: 22px;
    /* الإطار والظل ثابتين على كل الكروت */
    border: 3px solid #79CDCF;
    background: #fff;
    box-shadow: 0 24px 50px -24px rgba(22, 63, 69, 0.35);
    transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
}

/* الهوفر: الكارت بيطلع لفوق، الإطار بيغمق للون اللوجو، والظل بيكبر */
.pg-card:hover,
.pg-card:focus-visible {
    transform: translateY(-8px);
    border-color: #163F45;
    box-shadow: 0 32px 60px -24px rgba(22, 63, 69, 0.5);
}

.pg-card:focus-visible {
    outline: none;
}

.pg-card__media {
    aspect-ratio: 350 / 380;
    border-radius: 18px;
    overflow: hidden;
    background: #DDF1F2;
}

.pg-card__media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

/* والصورة بتكبر سنة جوه الإطار */
.pg-card:hover .pg-card__media img,
.pg-card:focus-visible .pg-card__media img {
    transform: scale(1.06);
}

.pg-card__title {
    margin-top: 18px;
    font-size: 22px;
    font-weight: 700;
    line-height: 1.4;
    color: #163F45;
}

/* النقط: علامات صح */
.pg-card__points {
    margin-top: 12px;
    display: grid;
    gap: 8px;
}

.pg-card__points li {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    font-size: 15.5px;
    line-height: 1.6;
    color: #517074;
}

/* علامة الصح */
.pg-check {
    flex-shrink: 0;
    margin-top: 0.15em;
    color: #163F45;
}

/* النجوم يمين والسعر شمال */
.pg-card__meta {
    margin-top: auto;
    padding-top: 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
}

.pg-card__points {
    margin-bottom: 4px;
}

.pg-card__rating {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 15px;
    font-weight: 700;
    color: #163F45;
}

.pg-card__grade {
    font-weight: 500;
    color: #517074;
}

.pg-card__price {
    display: inline-flex;
    align-items: baseline;
    gap: 5px;
    font-size: 22px;
    font-weight: 800;
    color: #163F45;
}

.pg-card__price small {
    font-size: 13px;
    font-weight: 500;
    color: #899EA0;
}

@media (prefers-reduced-motion: reduce) {
    .pg-card,
    .pg-card__media img {
        transition: none;
    }

    .pg-card:hover,
    .pg-card:focus-visible,
    .pg-card:hover .pg-card__media img,
    .pg-card:focus-visible .pg-card__media img {
        transform: none;
    }
}
.pg-grid--flush {
    margin-top: 0;
}
.pg-more {
    display: flex;
    justify-content: center;
    margin-top: 40px;
}
</style>
