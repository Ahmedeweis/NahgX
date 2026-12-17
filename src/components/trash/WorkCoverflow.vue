<!--
  "أعمالنا تحكي قصّتنا بنفسها" — معرض أعمال ثلاثي الأبعاد على خلفية غامقة
  (من التصميم: _wireframe/نهج/نفذ/نفذ.png)

  - الكارت اللي في النص ملوّن: صورة داخلية فوق + عنوان المشروع + رقم النتيجة + زرار سهم
  - الكروت اللي على الجناب أبيض وأسود ومايلة ناحية النص
  - التنقل: دوسة على أي كارت، النقط اللي تحت، أسهم الكيبورد، السحب في الموبايل، وبيقلب لوحده كل 4.5 ثانية
  - المشاريع مؤقتة (للعرض بس) — الصور: src/assets/imgs/trash/work-*.webp
-->
<template>
    <section class="wk-section" aria-labelledby="work-heading" aria-roledescription="carousel">
        <!-- حرف كبير باهت في الخلفية -->
        <span class="wk-bg-letter" aria-hidden="true">ن</span>

        <div class="relative text-center px-4">
            <p class="wk-brand">نهج <span>التنفيذ</span></p>
            <h2 id="work-heading" class="wk-title">
                <span class="block">أعمالنا <em>تحكي</em></span>
                <span class="block"><em>قصّتنا</em> بنفسها</span>
            </h2>
        </div>

        <div class="wk-stage" tabindex="0" aria-label="الأعمال — استخدم الأسهم للتنقل" @keydown="onKey"
            @mouseenter="hover = true" @mouseleave="hover = false" @pointerdown="onDown" @pointerup="onUp">
            <!-- إضاءة ورا الكارت اللي في النص -->
            <span class="wk-glow" aria-hidden="true"></span>

            <article v-for="(w, i) in works" :key="w.title" class="wk-card" :class="{ 'wk-card--active': i === active }"
                :style="cardStyle(i)" :aria-hidden="i !== active" @click="go(i)">
                <img :src="w.img" alt="" class="wk-card__img" draggable="false" />

                <!-- المحتوى (بيظهر في الكارت اللي في النص بس) -->
                <span class="wk-card__word" aria-hidden="true">أثر</span>
                <div class="wk-card__body">
                    <h3 class="wk-card__title">{{ w.title }}</h3>
                    <div class="wk-card__foot">
                        <a href="#" class="wk-card__btn" :tabindex="i === active ? 0 : -1" aria-label="شاهد المشروع"
                            @click.stop>
                            <svg viewBox="0 0 24 24" width="26" height="26" fill="none" aria-hidden="true">
                                <path d="M17 17 7 7m0 0v8m0-8h8" stroke="currentColor" stroke-width="2"
                                    stroke-linecap="round" stroke-linejoin="round" />
                            </svg>
                        </a>
                        <p class="wk-card__stat">{{ w.stat }}</p>
                    </div>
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
import { onBeforeUnmount, onMounted, ref } from 'vue'

const files = import.meta.glob('@/assets/imgs/trash/work-*.webp', { eager: true, import: 'default' })
const img = (n) => files[Object.keys(files).find((k) => k.endsWith(`work-${n}.webp`))]

const works = [
    { img: img(1), title: 'إطلاق الهوية الرقمية لجمعية خيرية من الصفر.', stat: '3,100 متابع في أول أسبوعين، والمحتوى مجدول لأسبوعين قدّام.' },
    { img: img(2), title: 'بناء الخطة الاستراتيجية لجمعية تنموية.', stat: '4 أهداف استراتيجية و18 مؤشر أداء قابل للقياس.' },
    { img: img(3), title: 'تجهيز جمعية لمعايير الحوكمة.', stat: '12 لائحة وسياسة معتمدة خلال 6 أسابيع.' },
    { img: img(4), title: 'تقرير أثر سنوي لجهة مانحة.', stat: 'تقرير من 40 صفحة يوثّق أثر 9 مشاريع.' },
    { img: img(5), title: 'موقع إلكتروني لجمعية أهلية.', stat: 'ضعف عدد طلبات التطوع في أول شهر.' },
    { img: img(6), title: 'حملة رمضانية لجمع التبرعات.', stat: 'تجاوز المستهدف بنسبة 35٪.' },
    { img: img(7), title: 'تأهيل فريق المتطوعين وإدارته.', stat: '120 متطوعًا مدرّبًا في 3 مدن.' },
]

const active = ref(Math.floor(works.length / 2))
const hover = ref(false)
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

// يقلب لوحده
let timer = 0
onMounted(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    timer = setInterval(() => {
        if (!hover.value && !document.hidden) go(active.value + 1)
    }, 4500)
})
onBeforeUnmount(() => clearInterval(timer))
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

.wk-brand {
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 0.02em;
}

.wk-brand span {
    color: var(--accent);
}

.wk-title {
    margin-top: 10px;
    font-size: clamp(40px, 7vw, 92px);
    font-weight: 800;
    line-height: 1.05;
}

.wk-title em {
    font-style: normal;
    color: var(--accent);
}

/* ===== المسرح ===== */
.wk-stage {
    position: relative;
    height: calc(var(--card-h) + 40px);
    margin-top: -18px;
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

.wk-card--active .wk-card__img {
    top: 15%;
    left: 9%;
    width: 82%;
    height: 46%;
    border-radius: 14px;
    filter: grayscale(1) brightness(0.55);
}

/* الكلمة الكبيرة ورا الصورة */
.wk-card__word {
    position: absolute;
    top: -3%;
    left: 50%;
    transform: translateX(-50%);
    font-size: calc(var(--card-w) * 0.5);
    font-weight: 900;
    line-height: 1;
    color: #fff;
    opacity: 0;
    z-index: 0;
    transition: opacity 0.5s ease;
    pointer-events: none;
}

.wk-card--active .wk-card__img {
    z-index: 1;
}

.wk-card--active .wk-card__word {
    opacity: 0.9;
}

.wk-card__body {
    position: absolute;
    z-index: 2;
    left: 0;
    right: 0;
    bottom: 0;
    padding: 0 7% 7%;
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
    font-size: calc(var(--card-w) * 0.085);
    font-weight: 800;
    line-height: 1.3;
    color: #0B2428;
}

.wk-card__foot {
    margin-top: 10%;
    display: flex;
    align-items: center;
    gap: 10px;
}

.wk-card__btn {
    flex-shrink: 0;
    display: grid;
    place-items: center;
    width: calc(var(--card-w) * 0.2);
    height: calc(var(--card-w) * 0.2);
    border-radius: 50%;
    background: #fff;
    color: #0B2428;
    transition: transform 0.2s ease;
}

.wk-card__btn:hover {
    transform: scale(1.06);
}

.wk-card__stat {
    font-size: calc(var(--card-w) * 0.042);
    line-height: 1.5;
    color: rgba(11, 36, 40, 0.8);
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
.wk-card__btn:focus-visible {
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
