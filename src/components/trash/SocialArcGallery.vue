<!--
  "أعمالنا في السوشيال ميديا" — صور ماشية على منحنى ثلاثي الأبعاد
  (من التصميم: _wireframe/نهج/نفذ/التصاميم سويشال.png)

  - الكروت متوزعة على قوس (زي ما تكون واقف جوه أسطوانة): اللي على الأطراف أقرب وأكبر ومايلة
  - القوس بيلف لوحده ببطء، وبيقف لما الماوس يبقى عليه
  - الأطراف بتختفي تدريجيًا (mask)
  - الصور مؤقتة: src/assets/imgs/trash/arc-*.webp
-->
<template>
    <section class="arc-section" aria-labelledby="arc-heading">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 text-center">
            <h2 id="arc-heading" class="arc-title">أعمالنا في السوشيال ميديا</h2>
            <p class="arc-sub">تصاميم ومحتوى لجمعيات تصنع أثرًا</p>
        </div>

        <div ref="stageEl" class="arc-stage" @mouseenter="paused = true" @mouseleave="paused = false">
            <div v-for="(img, i) in images" :key="i" :ref="(el) => (cardEls[i] = el)" class="arc-card">
                <img :src="img" alt="" loading="lazy" draggable="false" />
            </div>
        </div>

        <div class="arc-actions">
            <a href="#" class="arc-btn arc-btn--solid">شاهد الأعمال</a>
            <a href="#" class="arc-btn arc-btn--outline">اطلب تصميمك</a>
        </div>
    </section>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'

const files = import.meta.glob('@/assets/imgs/trash/arc-*.webp', { eager: true, import: 'default' })
// الصور مكررة مرتين عشان القوس يتملي من غير فراغات وهو بيلف
const base = Object.keys(files).sort().map((k) => files[k])
const images = [...base, ...base]

const stageEl = ref(null)
const cardEls = []
const paused = ref(false)

let frame = 0
let last = 0
let offset = 0 // بالدرجات
let width = 0
let ro = null

// كل كارت بياخد زاوية على القوس، والقوس كله بيلف بـ offset
const GAP = 12 // المسافة بين الكروت (px)
const SPEED = 3 // درجة في الثانية
let STEP = 14 // الزاوية بين كل كارت والتاني — بتتحسب من عرض الكارت

function layout() {
    const n = images.length
    const radius = width * 0.62
    const cardW = cardEls[0]?.offsetWidth || 180
    STEP = ((cardW + GAP) / radius) * (180 / Math.PI)
    const span = n * STEP
    cardEls.forEach((el, i) => {
        if (!el) return
        // الزاوية من -span/2 لـ span/2 (بتلف)
        let a = (((i * STEP + offset) % span) + span) % span - span / 2
        const rad = (a * Math.PI) / 180
        const x = radius * Math.sin(rad)
        const z = radius * (1 - Math.cos(rad)) * 0.55 // الأطراف أقرب للعين
        const visible = Math.abs(a) < 66
        el.style.transform = `translate(-50%, -50%) translateX(${x}px) translateZ(${z}px) rotateY(${-a}deg)`
        el.style.opacity = visible ? 1 : 0
        el.style.zIndex = String(100 - Math.round(Math.abs(a)))
    })
}

function tick(now) {
    const dt = last ? (now - last) / 1000 : 0
    last = now
    if (!paused.value) offset += SPEED * dt
    layout()
    frame = requestAnimationFrame(tick)
}

onMounted(() => {
    ro = new ResizeObserver(() => {
        width = stageEl.value?.clientWidth || 0
        layout()
    })
    ro.observe(stageEl.value)
    width = stageEl.value.clientWidth
    offset = STEP / 2 // يبدأ بكارتين في النص زي التصميم
    layout()
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        frame = requestAnimationFrame(tick)
    }
})

onBeforeUnmount(() => {
    cancelAnimationFrame(frame)
    ro?.disconnect()
})
</script>

<style scoped>
.arc-section {
    background: #EAEAE5;
    padding: 72px 0 80px;
    overflow: hidden;
}

.arc-title {
    font-size: clamp(30px, 4vw, 46px);
    font-weight: 500;
    line-height: 1.2;
    color: #151515;
}

.arc-sub {
    margin-top: 6px;
    font-size: clamp(18px, 2vw, 24px);
    color: #3a3a3a;
}

/* المسرح: perspective + الأطراف بتختفي */
.arc-stage {
    position: relative;
    height: calc(var(--card-h) * 1.32);
    margin-top: 28px;
    perspective: 1100px;
    transform-style: preserve-3d;
    --card-w: clamp(118px, 13.5vw, 200px);
    --card-h: calc(var(--card-w) * 1.38);
    -webkit-mask-image: linear-gradient(to right, transparent 0, #000 12%, #000 88%, transparent 100%);
    mask-image: linear-gradient(to right, transparent 0, #000 12%, #000 88%, transparent 100%);
}

.arc-card {
    position: absolute;
    top: 50%;
    left: 50%;
    width: var(--card-w);
    height: var(--card-h);
    border-radius: 14px;
    overflow: hidden;
    backface-visibility: hidden;
    box-shadow: 0 10px 24px -12px rgba(0, 0, 0, 0.35);
    transition: opacity 0.4s ease;
    will-change: transform;
}

.arc-card img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    user-select: none;
}

.arc-actions {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin-top: 8px;
}

.arc-btn {
    display: inline-flex;
    align-items: center;
    height: 38px;
    padding-inline: 18px;
    border-radius: 99px;
    font-size: 14px;
    font-weight: 600;
    transition: background-color 0.2s ease, color 0.2s ease;
}

.arc-btn--solid {
    background: #163F45;
    color: #fff;
    border: 1.5px solid #163F45;
}

.arc-btn--solid:hover {
    background: #0f3035;
}

.arc-btn--outline {
    color: #163F45;
    border: 1.5px solid #163F45;
}

.arc-btn--outline:hover {
    background: #163F45;
    color: #fff;
}
</style>
