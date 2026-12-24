<!--
  صفحة تفاصيل المشروع — /portfolio/:slug
  البيانات من src/data/projects.js (لينك "تفاصيل المشروع" في سلايدر الأعمال بيودّي هنا)

  الترتيب: الهيرو (العنوان + الوصف + بيانات المشروع + الصورة/اللوجو) ← اللي سلّمناه ← التحدي ← كيف اشتغلنا ← النتائج
           ← المشروع السابق/التالي + طلب استشارة
  كل سكشن بيظهر بس لو بياناته موجودة، والترقيم (01، 02…) بيتحسب لوحده
-->
<template>
    <div class="min-h-screen bg-white font-cairo text-[#0B2428]" dir="rtl">
        <TopBar />
        <Navbar />

        <main v-if="project">
            <!-- ===== الهيرو ===== -->
            <section class="pd-hero" aria-labelledby="project-title">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid lg:grid-cols-2 gap-10 lg:gap-16 items-center">
                    <div>
                        <nav class="pd-crumbs" aria-label="مسار التنقل">
                            <router-link to="/">الرئيسية</router-link>
                            <span aria-hidden="true">/</span>
                            <router-link to="/portfolio">سابقة الأعمال</router-link>
                            <span aria-hidden="true">/</span>
                            <span aria-current="page">{{ project.title }}</span>
                        </nav>

                        <span class="pd-tag">{{ project.tag }}</span>
                        <h1 id="project-title" class="pd-title">{{ project.title }}</h1>
                        <p class="pd-lead">{{ project.description }}</p>

                        <!-- بيانات المشروع -->
                        <dl v-if="meta.length" class="pd-meta">
                            <div v-for="m in meta" :key="m.label">
                                <dt>{{ m.label }}</dt>
                                <dd>{{ m.value }}</dd>
                            </div>
                        </dl>
                    </div>

                    <div class="pd-cover" :class="{ 'pd-cover--logo': project.logo }">
                        <!-- لو الصورة لوجو الجهة: غلاف متصمم واللي سلّمناه حواليه -->
                        <LogoCover v-if="project.logo" class="relative h-full w-full" :logo="project.image"
                            :alt="`شعار ${project.client}`" :items="(project.deliverables || []).map((d) => d.title)" />
                        <img v-else :src="project.image" :alt="project.title" />
                        <!-- مؤقت: لوجو الجهة في نص صورة الواير فريم لحد ما تيجي الصورة الحقيقية -->
                        <span v-if="project.clientLogo" class="pd-cover__logo">
                            <img :src="project.clientLogo" :alt="`شعار ${project.client}`" />
                        </span>
                    </div>
                </div>
            </section>

            <!-- ===== اللي سلّمناه للجهة ===== -->
            <section v-if="project.deliverables" class="py-16 md:py-24" aria-labelledby="deliverables-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <span class="pd-kicker">{{ num('deliverables') }}</span>
                    <h2 id="deliverables-heading" class="pd-h2">اللي عملناه</h2>

                    <div class="mt-10 grid gap-5 md:grid-cols-3">
                        <article v-for="d in project.deliverables" :key="d.title" class="pd-deliv">
                            <div v-if="d.image" class="pd-deliv__media"><img :src="d.image" alt="" loading="lazy" /></div>
                            <h3 class="pd-step__title">{{ d.title }}</h3>
                            <p v-if="d.text" class="pd-step__text">{{ d.text }}</p>
                            <a v-if="d.link" :href="d.link" target="_blank" rel="noopener noreferrer" class="pd-deliv__link">
                                زيارة <span aria-hidden="true">←</span>
                            </a>
                        </article>
                    </div>
                </div>
            </section>

            <!-- ===== التحدي ===== -->
            <section v-if="project.challenge" class="py-16 md:py-24" aria-labelledby="challenge-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid lg:grid-cols-12 gap-6 lg:gap-12">
                    <div class="lg:col-span-4">
                        <span class="pd-kicker">{{ num('challenge') }}</span>
                        <h2 id="challenge-heading" class="pd-h2">التحدي</h2>
                    </div>
                    <p class="lg:col-span-8 pd-text">{{ project.challenge }}</p>
                </div>
            </section>

            <!-- ===== كيف اشتغلنا ===== -->
            <section v-if="project.steps" class="py-16 md:py-24 bg-[#F4F8F8]" aria-labelledby="steps-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <span class="pd-kicker">{{ num('steps') }}</span>
                    <h2 id="steps-heading" class="pd-h2">كيف اشتغلنا</h2>

                    <ol class="mt-10 grid gap-5 md:grid-cols-3">
                        <li v-for="(s, i) in project.steps" :key="s.title" class="pd-step">
                            <span class="pd-step__num">{{ String(i + 1).padStart(2, '0') }}</span>
                            <h3 class="pd-step__title">{{ s.title }}</h3>
                            <p class="pd-step__text">{{ s.text }}</p>
                        </li>
                    </ol>
                </div>
            </section>

            <!-- ===== النتائج ===== -->
            <section v-if="project.results" class="py-16 md:py-24" aria-labelledby="results-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div class="pd-results">
                        <div>
                            <span class="pd-kicker pd-kicker--light">{{ num('results') }}</span>
                            <h2 id="results-heading" class="pd-h2 text-white">النتائج</h2>
                        </div>
                        <ul class="pd-results__list">
                            <li v-for="r in project.results" :key="r">
                                <svg viewBox="0 0 24 24" width="22" height="22" fill="none" aria-hidden="true">
                                    <path d="m5 12.5 4.5 4.5L19 7.5" stroke="currentColor" stroke-width="2.2"
                                        stroke-linecap="round" stroke-linejoin="round" />
                                </svg>
                                {{ r }}
                            </li>
                        </ul>
                    </div>
                </div>
            </section>

            <!-- ===== السابق / التالي + استشارة ===== -->
            <section class="pb-20 md:pb-28" aria-label="مشاريع أخرى">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div class="grid gap-4 md:grid-cols-2">
                        <router-link :to="`/portfolio/${prev.slug}`" class="pd-nav">
                            <span class="pd-nav__label">→ المشروع السابق</span>
                            <span class="pd-nav__title">{{ prev.title }}</span>
                        </router-link>
                        <router-link :to="`/portfolio/${next.slug}`" class="pd-nav pd-nav--next">
                            <span class="pd-nav__label">المشروع التالي ←</span>
                            <span class="pd-nav__title">{{ next.title }}</span>
                        </router-link>
                    </div>

                    <div class="pd-cta">
                        <h2 class="pd-cta__title">عندك مشروع مشابه؟</h2>
                        <p class="pd-cta__text">احكِ لنا عن جمعيتك، ونبني معك الخطوة الجاية.</p>
                        <div class="mt-8 flex flex-wrap justify-center gap-4">
                            <CtaPill dark @click="openConsultation">اطلب استشارة</CtaPill>
                            <CtaPill to="/portfolio">كل الأعمال</CtaPill>
                        </div>
                    </div>
                </div>
            </section>
        </main>

        <!-- لو اللينك غلط -->
        <main v-else class="py-32 text-center px-4">
            <h1 class="pd-h2">المشروع غير موجود</h1>
            <p class="mt-4 text-[#517074]">ممكن يكون اللينك اتغيّر.</p>
            <div class="mt-8">
                <CtaPill dark to="/portfolio">شوف كل الأعمال</CtaPill>
            </div>
        </main>

        <Footer />
    </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import TopBar from '@/components/TopBar.vue'
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import CtaPill from '@/components/CtaPill.vue'
import LogoCover from '@/components/LogoCover.vue'
import { useContactModal } from '@/composables/useContactModal'
import { projects } from '@/data/projects'

const route = useRoute()
const { open: openConsultation } = useContactModal()

const index = computed(() => projects.findIndex((p) => p.slug === route.params.slug))
const project = computed(() => projects[index.value])
const prev = computed(() => projects[(index.value - 1 + projects.length) % projects.length])
const next = computed(() => projects[(index.value + 1) % projects.length])

// بيانات المشروع اللي في الهيرو (اللي موجود بس)
const meta = computed(() => {
    const p = project.value
    if (!p) return []
    return [
        { label: 'الجهة', value: p.client },
        { label: 'المدة', value: p.duration },
        { label: 'المكان', value: p.location },
        { label: 'الخدمات', value: p.services?.join('، ') },
    ].filter((m) => m.value)
})

// ترقيم السكاشن الموجودة بس (01، 02…)
const num = (key) => {
    const shown = ['deliverables', 'challenge', 'steps', 'results'].filter((k) => project.value?.[k])
    return String(shown.indexOf(key) + 1).padStart(2, '0')
}
</script>

<style scoped>
/* ===== الهيرو ===== */
.pd-hero {
    padding: 48px 0 64px;
    background: linear-gradient(180deg, #EEF7F7 0%, #fff 100%);
}

@media (min-width: 1024px) {
    .pd-hero {
        padding: 72px 0 96px;
    }
}

.pd-crumbs {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    font-size: 13px;
    color: #517074;
}

.pd-crumbs a:hover {
    color: #163F45;
}

.pd-crumbs [aria-current] {
    color: #163F45;
    font-weight: 700;
}

.pd-tag {
    display: inline-block;
    margin-top: 28px;
    padding: 5px 14px;
    border-radius: 99px;
    background: rgba(121, 205, 207, 0.25);
    color: #163F45;
    font-size: 13px;
    font-weight: 700;
}

.pd-title {
    margin-top: 16px;
    font-size: clamp(30px, 4.2vw, 52px);
    font-weight: 800;
    line-height: 1.25;
    color: #163F45;
}

.pd-lead {
    margin-top: 18px;
    max-width: 560px;
    font-size: 17px;
    line-height: 1.9;
    color: #517074;
}

.pd-meta {
    margin-top: 36px;
    display: grid;
    grid-template-columns: repeat(3, auto);
    justify-content: start;
    gap: 0;
    border-top: 1px solid #C6CFD1;
    padding-top: 20px;
}

.pd-meta > div {
    padding-inline-end: 28px;
    margin-inline-end: 28px;
    border-inline-end: 1px solid #C6CFD1;
}

.pd-meta > div:last-child {
    border: 0;
    margin: 0;
    padding: 0;
}

.pd-meta dt {
    font-size: 13px;
    color: #899EA0;
}

.pd-meta dd {
    margin-top: 4px;
    font-weight: 700;
    color: #163F45;
}

@media (max-width: 520px) {
    .pd-meta {
        grid-template-columns: 1fr;
        gap: 14px;
    }

    .pd-meta > div {
        border: 0;
        margin: 0;
        padding: 0;
    }
}

.pd-cover {
    position: relative;
    border-radius: 28px;
    overflow: hidden;
    aspect-ratio: 4 / 3.4;
    background: #163F45;
    box-shadow: 0 30px 60px -30px rgba(22, 63, 69, 0.45);
}

.pd-cover__logo {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    max-width: 70%;
    padding: 26px 34px;
    border-radius: 22px;
    background: #fff;
    box-shadow: 0 24px 50px -24px rgba(22, 63, 69, 0.5);
}

.pd-cover .pd-cover__logo img {
    display: block;
    height: 120px;
    width: auto;
    max-width: 100%;
    object-fit: contain;
}

.pd-cover img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

/* اللوجو: الغلاف المتصمم (LogoCover) */
.pd-cover--logo {
    background: #fff;
    border: 1px solid #DDE7E8;
    box-shadow: 0 30px 60px -36px rgba(22, 63, 69, 0.3);
}


/* ===== اللي سلّمناه ===== */
.pd-deliv {
    padding: 28px;
    border-radius: 20px;
    background: #F4F8F8;
    border-top: 4px solid #79CDCF;
}

.pd-deliv__media {
    margin-bottom: 4px;
    aspect-ratio: 16 / 10;
    border-radius: 14px;
    overflow: hidden;
    background: #fff;
}

.pd-deliv__media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.pd-deliv .pd-step__title {
    margin-top: 16px;
}

.pd-deliv__link {
    display: inline-flex;
    gap: 6px;
    margin-top: 16px;
    font-weight: 700;
    color: #163F45;
    border-bottom: 2px solid #79CDCF;
}

/* ===== عناوين السكاشن ===== */
.pd-kicker {
    display: block;
    font-size: 14px;
    font-weight: 800;
    color: #79CDCF;
}

.pd-h2 {
    margin-top: 6px;
    font-size: clamp(28px, 3.4vw, 42px);
    font-weight: 800;
    line-height: 1.25;
    color: #163F45;
}

.pd-text {
    font-size: 19px;
    line-height: 2;
    color: #2E4F53;
}

/* ===== الخطوات ===== */
.pd-step {
    padding: 28px;
    border-radius: 20px;
    background: #fff;
    border: 1px solid #DDE7E8;
}

.pd-step__num {
    display: inline-grid;
    place-items: center;
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: #163F45;
    color: #fff;
    font-weight: 800;
}

.pd-step__title {
    margin-top: 20px;
    font-size: 20px;
    font-weight: 800;
    color: #163F45;
}

.pd-step__text {
    margin-top: 10px;
    line-height: 1.8;
    color: #517074;
}

/* ===== النتائج ===== */
.pd-results {
    display: grid;
    gap: 28px;
    padding: 40px 28px;
    border-radius: 28px;
    background: #163F45;
    color: #fff;
}

@media (min-width: 1024px) {
    .pd-results {
        grid-template-columns: 4fr 8fr;
        gap: 48px;
        padding: 56px;
    }
}

.pd-results__list {
    display: grid;
    gap: 14px;
}

.pd-results__list li {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 18px 20px;
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.06);
    font-size: 17px;
    font-weight: 600;
}

.pd-results__list svg {
    flex-shrink: 0;
    color: #79CDCF;
}

/* ===== السابق / التالي ===== */
.pd-nav {
    display: flex;
    flex-direction: column;
    gap: 6px;
    padding: 24px 28px;
    border-radius: 20px;
    border: 1px solid #DDE7E8;
    transition: border-color 0.2s ease, background-color 0.2s ease;
}

.pd-nav--next {
    text-align: left;
}

.pd-nav:hover {
    border-color: #79CDCF;
    background: #F4F8F8;
}

.pd-nav__label {
    font-size: 13px;
    color: #899EA0;
}

.pd-nav__title {
    font-size: 18px;
    font-weight: 800;
    color: #163F45;
}

/* ===== استشارة ===== */
.pd-cta {
    margin-top: 64px;
    text-align: center;
}

.pd-cta__title {
    font-size: clamp(26px, 3vw, 38px);
    font-weight: 800;
    color: #163F45;
}

.pd-cta__text {
    margin-top: 10px;
    color: #517074;
}

@media (prefers-reduced-motion: reduce) {
    .pd-nav {
        transition: none;
    }
}
</style>
