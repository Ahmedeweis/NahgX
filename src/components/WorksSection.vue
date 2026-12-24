<!--
  "أعمالنا تحكي قصّتنا" — معرض أعمال ثلاثي الأبعاد على خلفية غامقة
  (من التصميم: _wireframe/نهج/نفذ/نفذ.png) — نسخة الرئيسية؛ النسخة الأصلية في /trash: src/components/trash/WorkCoverflow.vue

  - الكارت اللي في النص ملوّن: صورة ملوّنة بالعرض كله من أول الكارت، وتحتها عنوان ← وصف ← سهم لينك
  - الكروت اللي على الجناب أبيض وأسود ومايلة ناحية النص
  - اللينك لتفاصيل المشروع (/portfolio/:slug) هو السهم + "تفاصيل المشروع" بس، مش الكارت كله
  - التنقل: دوسة على أي كارت جانبي، النقط اللي تحت، أسهم الكيبورد، السحب في الموبايل (ثابت، مابيقلبش لوحده)
  - المشاريع: مختارة من src/data/projects.js (FEATURED في السكريبت، 6 ماكسيموم)
-->
<template>
    <section class="wk-section" aria-labelledby="work-heading" aria-roledescription="carousel">
        <!-- حرف كبير باهت في الخلفية -->
        <span class="wk-bg-letter" aria-hidden="true">ن</span>

        <!-- العنوان (الهيدر الموحّد، نسخة الخلفية الغامقة) -->
        <div class="relative max-w-7xl mx-auto px-4 sm:px-6">
            <SectionTitle id="work-heading" title="أعمالنا تحكي قصّتنا" dark />
        </div>

        <div class="wk-stage" tabindex="0" aria-label="الأعمال — استخدم الأسهم للتنقل" @keydown="onKey"
            @pointerdown="onDown" @pointerup="onUp" @click.capture="onClickAfterDrag">
            <!-- إضاءة ورا الكارت اللي في النص -->
            <span class="wk-glow" aria-hidden="true"></span>

            <article v-for="(w, i) in works" :key="w.title" class="wk-card" :class="{ 'wk-card--active': i === active }"
                :style="cardStyle(i)" :aria-hidden="i !== active" @click="i !== active && go(i)">
                <!-- لو صورة المشروع لوجو الجهة: غلاف متصمم (LogoCover) بدل الصورة العادية -->
                <LogoCover v-if="w.logo" compact class="wk-card__img" :logo="w.image" :alt="`شعار ${w.client}`" />
                <img v-else :src="w.image" alt="" class="wk-card__img" draggable="false" />
                <!-- مؤقت: لوجو الجهة في نص صورة الواير فريم لحد ما تيجي الصورة الحقيقية -->
                <span v-if="w.clientLogo" class="wk-card__logo">
                    <img :src="w.clientLogo" :alt="`شعار ${w.client}`" draggable="false" />
                </span>

                <!-- المحتوى (بيظهر في الكارت اللي في النص بس): عنوان ← وصف (أو الحاجات اللي سلّمناها) ← سهم لينك -->
                <div class="wk-card__body">
                    <h3 class="wk-card__title">{{ w.title }}</h3>
                    <ul v-if="w.deliverables" class="wk-card__chips" aria-label="اللي عملناه">
                        <li v-for="d in w.deliverables" :key="d.title">{{ d.title }}</li>
                    </ul>
                    <p v-else class="wk-card__desc">{{ w.description }}</p>
                    <!-- اللينك: السهم + "تفاصيل المشروع" -->
                    <router-link :to="`/portfolio/${w.slug}`" class="wk-card__link"
                        :tabindex="i === active ? 0 : -1" :aria-label="`تفاصيل المشروع: ${w.title}`">
                        <span class="wk-card__btn" aria-hidden="true">
                            <svg viewBox="0 0 24 24" width="22" height="22" fill="none" aria-hidden="true">
                                <path d="M7 17 17 7m0 0H9m8 0v8" stroke="currentColor" stroke-width="2"
                                    stroke-linecap="round" stroke-linejoin="round" />
                            </svg>
                        </span>
                        <span class="wk-card__more" aria-hidden="true">تفاصيل المشروع</span>
                    </router-link>
                </div>
            </article>
        </div>

        <!-- النقط -->
        <div class="wk-dots" role="tablist" aria-label="اختار المشروع">
            <button v-for="(w, i) in works" :key="w.title" type="button" role="tab" :aria-selected="i === active"
                :aria-label="`المشروع ${i + 1}`" class="wk-dot" @click="go(i)"></button>
        </div>
    </section>
</template>

<script setup>
import { ref } from 'vue'
import { findProject } from '@/data/projects'
import LogoCover from '@/components/LogoCover.vue'
import SectionTitle from '@/components/SectionTitle.vue'

// المشاريع اللي بتظهر في الرئيسية بس وبالترتيب ده (6 ماكسيموم) — باقي المشاريع في projects.js لصفحة سابقة الأعمال
const FEATURED = ['midad', 'sharah', 'ruqi', 'namaa', 'nahj-educational']
const works = FEATURED.map(findProject).filter(Boolean).slice(0, 6)

const active = ref(0) // أول مشروع في النص
const n = works.length

// المسافة (بالخانات) بين الكارت والكارت اللي في النص، بتلف من الناحيتين
const offsetOf = (i) => {
    let d = i - active.value
    if (d > n / 2) d -= n
    if (d < -n / 2) d += n
    return d
}

// في RTL: الكارت اللي بعده بيبقى على الشمال
function cardStyle(i) {
    const d = offsetOf(i)
    const a = Math.abs(d)
    // نفس مقاسات التصميم: الجانبي الأول على بعد 0.9 من عرض الكارت والتاني 1.62، ومايلين ناحية النص
    const x = -Math.sign(d) * (a === 0 ? 0 : a === 1 ? 96 : 176) // % من عرض الكارت
    const scale = a === 0 ? 1 : a === 1 ? 0.93 : 0.84
    const z = a === 0 ? 0 : a === 1 ? -30 : -90
    const rot = Math.sign(d) * (a === 0 ? 0 : a === 1 ? 36 : 40)
    return {
        transform: `translate(-50%, -50%) translateX(${x}%) translateZ(${z}px) rotateY(${rot}deg) scale(${scale})`,
        zIndex: 10 - a,
        opacity: a > 2 ? 0 : 1,
        pointerEvents: a > 2 ? 'none' : 'auto',
    }
}

const go = (i) => {
    active.value = ((i % n) + n) % n
}

// الكيبورد: في RTL السهم الشمال = اللي بعده
const onKey = (e) => {
    if (e.key === 'ArrowLeft') go(active.value + 1)
    else if (e.key === 'ArrowRight') go(active.value - 1)
    else return
    e.preventDefault()
}

// السحب (موبايل وماوس)
let startX = null
let dragged = false // لو السحب خلص على الكارت اللي في النص، مانفتحش اللينك
const onDown = (e) => {
    startX = e.clientX
    dragged = false
}
const onUp = (e) => {
    if (startX === null) return
    const dx = e.clientX - startX
    startX = null
    if (Math.abs(dx) < 40) return
    dragged = true
    go(active.value + (dx > 0 ? 1 : -1)) // سحب لليمين = اللي بعده (RTL)
}
const onClickAfterDrag = (e) => {
    if (!dragged) return
    dragged = false
    e.preventDefault()
    e.stopPropagation()
}
</script>

<style scoped>
.wk-section {
    position: relative;
    overflow: hidden;
    padding: 28px 0 34px;
    /* !important: عشان تلوين alt-sections في الرئيسية مايغيّرش الخلفية الغامقة */
    background: #061A1D !important;
    color: #fff;
    --accent: #79CDCF;
}

/* العنوان أكبر حبتين من باقي هيدرات السكاشن (30/48) */
.wk-section :deep(.section-title__h2) {
    font-size: 36px;
}

@media (min-width: 768px) {
    .wk-section :deep(.section-title__h2) {
        font-size: 58px;
    }
}

.wk-bg-letter {
    position: absolute;
    top: 50%;
    left: -2%;
    transform: translateY(-50%);
    font-size: clamp(360px, 48vw, 720px);
    font-weight: 900;
    line-height: 1;
    color: rgba(255, 255, 255, 0.035);
    pointer-events: none;
    user-select: none;
}

/* ===== المسرح ===== */
.wk-stage {
    position: relative;
    height: calc(var(--card-h) + 40px);
    margin-top: 28px; /* مسافة بين العنوان والكروت عشان الكارت مايغطيش على الكلام */
    perspective: 1200px;
    outline: none;
    touch-action: pan-y;
    --card-w: clamp(200px, 21vw, 300px);
    --card-h: calc(var(--card-w) * 1.55);
}

.wk-glow {
    position: absolute;
    top: 50%;
    left: 50%;
    width: calc(var(--card-w) * 2.4);
    height: calc(var(--card-w) * 2);
    transform: translate(-50%, -45%);
    background: radial-gradient(closest-side, rgba(121, 205, 207, 0.35), rgba(121, 205, 207, 0) 70%);
    pointer-events: none;
}

.wk-card {
    position: absolute;
    top: 50%;
    left: 50%;
    width: var(--card-w);
    height: var(--card-h);
    border-radius: 18px;
    overflow: hidden;
    background: #1a1a1a;
    cursor: pointer;
    transition: transform 0.6s cubic-bezier(0.22, 0.8, 0.25, 1), opacity 0.5s ease, background-color 0.5s ease;
    will-change: transform;
    /* مقاسات زرار السهم والقطعة المقصوصة حواليه في الركن اللي تحت */
    --d: calc(var(--card-w) * 0.2);              /* قطر الزرار */
    --g: calc(var(--card-w) * 0.035);            /* الفراغ بين الزرار والكارت */
    --s: calc(var(--d) + var(--g));              /* مقاس القطعة المقصوصة */
    --r: calc(var(--d) / 2 + var(--g));          /* دوران القصّة حوالين الزرار */
    --k: calc(var(--card-w) * 0.05);             /* دوران الركنين اللي على حرف القصّة */
}

/* الصورة: في الكروت الجانبية مالية الكارت ورمادي، وفي النص صورة داخلية فوق */
.wk-card__img {
    position: absolute;
    top: 0;
    left: 0; /* من غير right: في RTL لو الاتنين موجودين left بيتلغي */
    height: 100%;
    width: 100%;
    object-fit: cover;
    filter: grayscale(1) brightness(0.8);
    transition: top 0.6s ease, left 0.6s ease, width 0.6s ease, height 0.6s ease,
        border-radius 0.6s ease, filter 0.6s ease;
    user-select: none;
}

/* لوجو الجهة في نص الواير فريم (بيمشي مع الصورة: نص الكارت في الجناب، ونص الصورة في الكارت اللي في النص) */
.wk-card__logo {
    position: absolute;
    z-index: 1;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    display: block;
    max-width: 70%;
    padding: calc(var(--card-w) * 0.045) calc(var(--card-w) * 0.06);
    border-radius: 14px;
    background: #fff;
    box-shadow: 0 18px 36px -18px rgba(22, 63, 69, 0.55);
    filter: grayscale(1) brightness(0.9);
    transition: top 0.6s ease, filter 0.6s ease;
}

.wk-card__logo img {
    display: block;
    height: calc(var(--card-w) * 0.2);
    width: auto;
    max-width: 100%;
    object-fit: contain;
    user-select: none;
}

.wk-card--active .wk-card__logo {
    top: 24%; /* نص الصورة (طولها 48%) */
    filter: none;
}

.wk-card--active {
    background: transparent;
    cursor: default; /* مش لينك — اللينك هو السهم + "تفاصيل المشروع" */
}

/* لون الكارت اللي في النص، والركن اللي تحت على اليمين مقصوص حوالين زرار السهم
   الماسك مرسوم للركن اليمين وبعدين معكوس بـ scaleX(-1) فالقصّة بتبقى تحت على الشمال */
.wk-card::before {
    content: "";
    position: absolute;
    inset: 0;
    background: #163F45; /* جسم الكارت: لون نهج الغامق */
    opacity: 0;
    transform: scaleX(-1);
    transition: opacity 0.5s ease;
    --W: var(--card-w);
    --H: var(--card-h);
    -webkit-mask:
        linear-gradient(#000 0 0) 0 0 / var(--W) calc(var(--H) - var(--s) - var(--k)) no-repeat,
        linear-gradient(#000 0 0) 0 0 / calc(var(--W) - var(--k)) calc(var(--H) - var(--s)) no-repeat,
        radial-gradient(circle at 0 0, #000 calc(var(--k) - 0.5px), transparent var(--k))
            calc(var(--W) - var(--k)) calc(var(--H) - var(--s) - var(--k)) / var(--k) var(--k) no-repeat,
        linear-gradient(#000 0 0) 0 0 / calc(var(--W) - var(--s) - var(--k)) var(--H) no-repeat,
        linear-gradient(#000 0 0) 0 0 / calc(var(--W) - var(--s)) calc(var(--H) - var(--k)) no-repeat,
        radial-gradient(circle at 0 0, #000 calc(var(--k) - 0.5px), transparent var(--k))
            calc(var(--W) - var(--s) - var(--k)) calc(var(--H) - var(--k)) / var(--k) var(--k) no-repeat,
        radial-gradient(circle at 100% 100%, transparent calc(var(--r) - 0.5px), #000 var(--r))
            calc(var(--W) - var(--s)) calc(var(--H) - var(--s)) / var(--r) var(--r) no-repeat;
    mask:
        linear-gradient(#000 0 0) 0 0 / var(--W) calc(var(--H) - var(--s) - var(--k)) no-repeat,
        linear-gradient(#000 0 0) 0 0 / calc(var(--W) - var(--k)) calc(var(--H) - var(--s)) no-repeat,
        radial-gradient(circle at 0 0, #000 calc(var(--k) - 0.5px), transparent var(--k))
            calc(var(--W) - var(--k)) calc(var(--H) - var(--s) - var(--k)) / var(--k) var(--k) no-repeat,
        linear-gradient(#000 0 0) 0 0 / calc(var(--W) - var(--s) - var(--k)) var(--H) no-repeat,
        linear-gradient(#000 0 0) 0 0 / calc(var(--W) - var(--s)) calc(var(--H) - var(--k)) no-repeat,
        radial-gradient(circle at 0 0, #000 calc(var(--k) - 0.5px), transparent var(--k))
            calc(var(--W) - var(--s) - var(--k)) calc(var(--H) - var(--k)) / var(--k) var(--k) no-repeat,
        radial-gradient(circle at 100% 100%, transparent calc(var(--r) - 0.5px), #000 var(--r))
            calc(var(--W) - var(--s)) calc(var(--H) - var(--s)) / var(--r) var(--r) no-repeat;
}

.wk-card--active::before {
    opacity: 1;
}

/* الكارت اللي في النص: الصورة بالعرض كله من أول الكارت من فوق، وملوّنة */
.wk-card--active .wk-card__img {
    z-index: 1;
    top: 0;
    left: 0;
    width: 100%;
    height: 48%;
    border-radius: 0;
    filter: none;
}

/* تحت الصورة: عنوان ← وصف ← سهم لينك */
.wk-card__body {
    position: absolute;
    z-index: 2;
    top: 48%; /* نفس طول الصورة */
    left: 0;
    right: 0;
    bottom: 0;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    padding: 4% 7% calc(var(--d) + 5%); /* العنوان لازق تحت الصورة على طول، ومساحة تحت للسهم */
    opacity: 0;
    transform: translateY(10px);
    transition: opacity 0.4s ease, transform 0.4s ease;
    pointer-events: none;
}

.wk-card--active .wk-card__body {
    opacity: 1;
    transform: none;
    transition-delay: 0.2s;
    pointer-events: auto;
}

.wk-card__title {
    font-size: calc(var(--card-w) * 0.072);
    font-weight: 800;
    line-height: 1.35;
    color: #fff;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.wk-card__desc {
    margin-top: 8%; /* مسافة واضحة بين العنوان والوصف */
    font-size: calc(var(--card-w) * 0.046);
    line-height: 1.6;
    color: rgba(255, 255, 255, 0.8);
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

/* اللينك: السهم في الركن المقصوص (تحت على الشمال) + "تفاصيل المشروع" على يمينه */
.wk-card__link {
    position: absolute;
    left: 0;
    bottom: 0;
    height: var(--d);
    display: inline-flex;
    flex-direction: row-reverse; /* في RTL: الزرار يروح للشمال */
    align-items: center;
    gap: calc(var(--g) + 10px);
    color: #fff;
}

/* "تفاصيل المشروع": واضحة وبخط تحتها، وبتنوّر مع الهوفر */
.wk-card__more {
    font-size: calc(var(--card-w) * 0.06);
    font-weight: 800;
    text-decoration: underline;
    text-decoration-color: rgba(121, 205, 207, 0.7);
    text-decoration-thickness: 2px;
    text-underline-offset: 10px;
    transition: color 0.3s ease, text-decoration-color 0.3s ease;
}

.wk-card__link:hover .wk-card__more,
.wk-card__link:focus-visible .wk-card__more {
    color: #79CDCF;
    text-decoration-color: #79CDCF;
}

/* الحاجات اللي سلّمناها للجهة */
.wk-card__chips {
    margin-top: 6%;
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}

.wk-card__chips li {
    padding: 4px 12px;
    border-radius: 5px;
    background: #fff;
    color: #163F45;
    font-size: calc(var(--card-w) * 0.043);
    font-weight: 700;
}

.wk-card__btn {
    flex-shrink: 0;
    display: grid;
    place-items: center;
    width: var(--d);
    height: var(--d);
    border-radius: 50%;
    /* الهوفر: الخلفية بتتملي بلون نهج الفاتح من تحت لفوق (الغامق مش هيبان على الكارت الغامق) */
    background: linear-gradient(#79CDCF, #79CDCF) bottom / 100% 0% no-repeat, #fff;
    color: #0B2428;
    transition: background-size 0.35s ease, color 0.35s ease;
}

.wk-card__btn svg {
    width: 50%;
    height: 50%;
    transition: transform 0.35s ease;
}

/* الهوفر: السهم يلف من ↗ لـ → */
.wk-card__link:hover .wk-card__btn,
.wk-card__link:focus-visible .wk-card__btn {
    background-size: 100% 100%, auto;
    color: #163F45;
}

.wk-card__link:hover .wk-card__btn svg,
.wk-card__link:focus-visible .wk-card__btn svg {
    transform: rotate(45deg);
}


/* ===== النقط ===== */
.wk-dots {
    position: relative;
    display: flex;
    justify-content: center;
    gap: 7px;
    margin-top: 6px;
}

.wk-dot {
    width: 7px;
    height: 7px;
    border-radius: 99px;
    background: rgba(255, 255, 255, 0.75);
    cursor: pointer;
    transition: width 0.3s ease, background-color 0.3s ease;
}

.wk-dot[aria-selected="true"] {
    width: 36px;
    background: var(--accent);
}

.wk-stage:focus-visible .wk-card--active,
.wk-dot:focus-visible {
    outline: 2px solid #fff;
    outline-offset: 3px;
}

/* اللينك (السهم + الكلام) */
.wk-card__link:focus-visible {
    outline: none;
}

.wk-card__link:focus-visible .wk-card__more {
    outline: 2px solid #79CDCF;
    outline-offset: 4px;
}

@media (prefers-reduced-motion: reduce) {

    .wk-card,
    .wk-card__img,
    .wk-card__body,
    .wk-dot {
        transition: none;
    }
}
</style>
