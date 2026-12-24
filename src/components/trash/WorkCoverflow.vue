<!--
  "أعمالنا تحكي قصّتنا" — معرض أعمال ثلاثي الأبعاد على خلفية غامقة
  (من التصميم: _wireframe/نهج/نفذ/نفذ.png)

  - الكارت اللي في النص ملوّن: صورة ملوّنة بالعرض كله من أول الكارت، وتحتها عنوان ← وصف ← سهم لينك
  - الكروت اللي على الجناب أبيض وأسود ومايلة ناحية النص
  - التنقل: دوسة على أي كارت، النقط اللي تحت، أسهم الكيبورد، السحب في الموبايل (ثابت، مابيقلبش لوحده)
  - المشاريع: src/data/projects.js (نفس مشاريع صفحة سابقة الأعمال)
-->
<template>
    <section class="wk-section" aria-labelledby="work-heading" aria-roledescription="carousel">
        <!-- حرف كبير باهت في الخلفية -->
        <span class="wk-bg-letter" aria-hidden="true">ن</span>

        <div class="relative text-center px-4">
            <h2 id="work-heading" class="wk-title">أعمالنا تحكي قصّتنا</h2>
        </div>

        <div class="wk-stage" tabindex="0" aria-label="الأعمال — استخدم الأسهم للتنقل" @keydown="onKey"
            @pointerdown="onDown" @pointerup="onUp">
            <!-- إضاءة ورا الكارت اللي في النص -->
            <span class="wk-glow" aria-hidden="true"></span>

            <article v-for="(w, i) in works" :key="w.title" class="wk-card" :class="{ 'wk-card--active': i === active }"
                :style="cardStyle(i)" :aria-hidden="i !== active" @click="go(i)">
                <!-- لو صورة المشروع لوجو الجهة: غلاف متصمم (LogoCover) بدل الصورة العادية -->
                <LogoCover v-if="w.logo" compact class="wk-card__img" :logo="w.image" :alt="`شعار ${w.client}`" />
                <img v-else :src="w.image" alt="" class="wk-card__img" draggable="false" />

                <!-- المحتوى (بيظهر في الكارت اللي في النص بس): عنوان ← وصف (أو الحاجات اللي سلّمناها) ← سهم لينك -->
                <div class="wk-card__body">
                    <h3 class="wk-card__title">{{ w.title }}</h3>
                    <ul v-if="w.deliverables" class="wk-card__chips" aria-label="اللي عملناه">
                        <li v-for="d in w.deliverables" :key="d.title">{{ d.title }}</li>
                    </ul>
                    <p v-else class="wk-card__desc">{{ w.description }}</p>
                    <router-link :to="`/portfolio/${w.slug}`" class="wk-card__link" :tabindex="i === active ? 0 : -1" @click.stop>
                        <span class="wk-card__btn" aria-hidden="true">
                            <svg viewBox="0 0 24 24" width="22" height="22" fill="none">
                                <path d="M17 17 7 7m0 0v8m0-8h8" stroke="currentColor" stroke-width="2"
                                    stroke-linecap="round" stroke-linejoin="round" />
                            </svg>
                        </span>
                        <span>تفاصيل المشروع</span>
                        <span class="sr-only">: {{ w.title }}</span>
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
import { projects as works } from '@/data/projects'
import LogoCover from '@/components/LogoCover.vue'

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
const onDown = (e) => {
    startX = e.clientX
}
const onUp = (e) => {
    if (startX === null) return
    const dx = e.clientX - startX
    startX = null
    if (Math.abs(dx) < 40) return
    go(active.value + (dx > 0 ? 1 : -1)) // سحب لليمين = اللي بعده (RTL)
}
</script>

<style scoped>
.wk-section {
    position: relative;
    overflow: hidden;
    padding: 28px 0 34px;
    background: #061A1D;
    color: #fff;
    --accent: #79CDCF;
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

/* عنوان في سطر واحد، بلون واحد */
.wk-title {
    font-size: clamp(30px, 6vw, 80px);
    font-weight: 800;
    line-height: 1.1;
    white-space: nowrap;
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

.wk-card--active {
    background: var(--accent);
    cursor: default;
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
    padding: 4% 7% 7%; /* العنوان لازق تحت الصورة على طول */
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
    color: #0B2428;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.wk-card__desc {
    margin-top: 8%; /* مسافة واضحة بين العنوان والوصف */
    font-size: calc(var(--card-w) * 0.046);
    line-height: 1.6;
    color: rgba(11, 36, 40, 0.8);
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

/* اللينك: السهم + "تفاصيل المشروع" جنبه، دايمًا في آخر الكارت */
.wk-card__link {
    margin-top: auto;
    display: inline-flex;
    align-items: center;
    gap: 10px;
    font-size: calc(var(--card-w) * 0.05);
    font-weight: 700;
    color: #0B2428;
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
    border-radius: 99px;
    background: rgba(255, 255, 255, 0.55);
    color: #0B2428;
    font-size: calc(var(--card-w) * 0.043);
    font-weight: 700;
}

.wk-card__btn {
    flex-shrink: 0;
    display: grid;
    place-items: center;
    width: calc(var(--card-w) * 0.16);
    height: calc(var(--card-w) * 0.16);
    border-radius: 50%;
    background: #fff;
    color: #0B2428;
    transition: transform 0.2s ease;
}

.wk-card__link:hover .wk-card__btn {
    transform: scale(1.06);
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
.wk-dot:focus-visible,
.wk-card__link:focus-visible {
    outline: 2px solid #fff;
    outline-offset: 3px;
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
