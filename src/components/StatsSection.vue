<template>
    <section id="stats" class="py-16 md:py-24 bg-[#F9FAFB] overflow-hidden" aria-labelledby="stats-heading">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">

            <!-- العنوان (الهيدر الموحّد) -->
            <SectionTitle id="stats-heading" title="أرقامنا وإنجازاتنا" highlight="وإنجازاتنا" />

            <!-- الكروت: موبايل كارت في كل صف، تابلت كارتين وبعدين كارت في النص، كمبيوتر 3 جنب بعض -->
            <div ref="gridEl" class="mt-10 md:mt-14 flex flex-wrap justify-center gap-6 lg:gap-10">
                <article v-for="(s, i) in stats" :key="s.key"
                    class="stat-card relative w-full max-w-md sm:max-w-none sm:w-[calc(50%-12px)] lg:w-[calc((100%-80px)/3)] h-[424px] lg:h-[500px] rounded-2xl md:rounded-3xl overflow-hidden">

                    <!-- الشكل المائل: من فوق يمين لحد الشمال تحت -->
                    <div class="stat-card__shape" :style="{ background: s.color }" aria-hidden="true"></div>

                    <!-- الرقم والوصف -->
                    <div class="relative z-10 h-full flex flex-col justify-start items-center text-center pt-5 px-6 md:px-8">
                        <div class="stat-card__number mb-3 md:mb-4 text-5xl md:text-6xl font-bold">
                            <bdi dir="ltr">{{ format(displayed[i]) }}<span class="stat-card__plus">+</span></bdi>
                        </div>
                        <p class="stat-card__label text-xl md:text-2xl font-medium leading-tight">{{ s.label }}</p>
                    </div>

                    <!-- الصورة: src/assets/imgs/progress/1 أو 2 أو 3 -->
                    <img v-if="s.img" :src="s.img" :alt="s.label" loading="lazy" class="stat-card__img"
                        :style="s.imgMaxH ? { maxHeight: s.imgMaxH } : null" />
                </article>
            </div>
        </div>
    </section>
</template>

<script setup>
import SectionTitle from './SectionTitle.vue'
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { partnersCount, projectsCount, yearsCount } from '../data/stats'

// الصور في src/assets/imgs/progress/ بالأرقام: 1 = المنظمات، 2 = المشاريع، 3 = الخبرة
// اختيارية: لو الملف مش موجود الكارت بيظهر من غير صورة
const images = import.meta.glob('@/assets/imgs/progress/*.{webp,png,jpg,jpeg}', { eager: true, import: 'default' })
const imgFor = (name) => {
    const path = Object.keys(images).find((p) => p.split('/').pop().split('.')[0] === name)
    return path ? images[path] : null
}

// ألوان الشكل المائل = ألوان اللوجو: الأول الغامق والتاني الفاتح
const DARK = '#163F45'
const MINT = '#79CDCF'

const stats = [
    { key: 'organizations', img: imgFor('1'), value: partnersCount, label: 'منظمة غير ربحية', color: DARK },
    { key: 'projects', img: imgFor('2'), value: projectsCount, label: 'مشاريع وخطط', color: MINT },
    { key: 'experience', img: imgFor('3'), value: yearsCount, label: 'عاماً من الخبرة', color: DARK, imgMaxH: '55%' }, // الشهادة أصغر من باقي الصور
]

// العدّاد: بيعدّ من 0 للرقم أول ما السكشن يظهر على الشاشة
const displayed = ref(stats.map(() => 0))
const gridEl = ref(null)
let observer = null
let frame = 0
const format = (n) => n.toLocaleString('en-US')

const runCounter = () => {
    const duration = 1400
    const start = performance.now()
    const tick = (now) => {
        const t = Math.min((now - start) / duration, 1)
        const eased = 1 - Math.pow(1 - t, 3)
        displayed.value = stats.map((s) => Math.round(s.value * eased))
        if (t < 1) frame = requestAnimationFrame(tick)
    }
    frame = requestAnimationFrame(tick)
}

onMounted(() => {
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    if (reduceMotion || !('IntersectionObserver' in window)) {
        displayed.value = stats.map((s) => s.value)
        return
    }
    observer = new IntersectionObserver((entries) => {
        if (entries.some((e) => e.isIntersecting)) {
            runCounter()
            observer.disconnect()
        }
    }, { threshold: 0.3 })
    observer.observe(gridEl.value)
})

onBeforeUnmount(() => {
    observer?.disconnect()
    cancelAnimationFrame(frame)
})
</script>

<style scoped>
/* الشكل المائل: بيبدأ من يمين عند مستوى الرقم وينزل للشمال بميل خفيف، وتحت كله ملوّن */
.stat-card__shape {
    position: absolute;
    inset: 0;
    /* الشكل بيبدأ 40px تحت أول الكارت: الكارت أطول من فوق بس، فالأرقام بتطلع لفوق والشكل والصورة في مكانهم */
    top: 40px;
    clip-path: polygon(100% 18%, 100% 100%, 0 100%, 0 76%);
}

.stat-card__number {
    line-height: 1;
    color: #013035;
    font-variant-numeric: tabular-nums;
}

.stat-card__label {
    color: #374151;
    opacity: 0.7;
}

/* علامة + بنفس لون الرقم */
.stat-card__plus {
    color: #013035;
}

.stat-card__img {
    position: absolute;
    z-index: 5;
    bottom: 4%;
    left: 50%;
    transform: translateX(-50%);
    width: 112%;
    max-width: none;
    max-height: 62%;
    object-fit: contain;
    object-position: bottom;
    pointer-events: none;
    filter: drop-shadow(0 14px 22px rgba(0, 0, 0, 0.35));
}
</style>
