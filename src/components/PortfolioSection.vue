<template>
    <section id="partners" class="pt-16 pb-8 md:pt-20 md:pb-10 overflow-hidden relative bg-[#f0f0f0]">
        <div class="max-w-6xl mx-auto px-4 sm:px-6">
            <div class="stage" @mouseenter="paused = true" @mouseleave="paused = false">
                <!-- دايرة واحدة كبيرة، والجزء اللي فوق بس هو اللي باين -->
                <div class="wheel-pos">
                    <div class="wheel">
                        <div v-for="slot in slots" :key="slot.id" class="wheel-item"
                            :style="{ left: slot.x + '%', top: slot.y + '%' }">
                            <div class="partner-circle">
                                <img :src="slot.img" :alt="slot.alt" loading="lazy" class="partner-logo" />
                            </div>
                        </div>
                    </div>
                </div>
                <!-- الكلام اللي في النص -->
                <div class="stage-center">
                    <h2 id="partners-heading" class="text-3xl md:text-5xl font-bold text-black leading-tight">
                        <bdi dir="ltr" class="text-[#013035]">{{ partners.length }}+</bdi>
                        جهة تصنع أثرها مع <span class="text-[#4ACCAE]">نهج</span>
                    </h2>
                    <!-- زرار CTA: بيفتح فورم الحجز -->
                    <button type="button" class="cta-pill" @click="openConsultationModal">اصنع أثرك</button>
                </div>
            </div>
        </div>
    </section>
</template>
<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { useContactModal } from '../composables/useContactModal'

// نفس مودال الحجز اللي بيفتح من الـ Navbar
const { open: openConsultationModal } = useContactModal()
const images = import.meta.glob('@/assets/imgs/companies/*.{webp,png,jpg,jpeg}', {
    eager: true,
    import: 'default'
})
const partners = computed(() => {
    return Object.keys(images)
        .sort((a, b) => {
            const aNum = parseInt(a.match(/\d+/)?.[0] || 0);
            const bNum = parseInt(b.match(/\d+/)?.[0] || 0);
            return aNum - bNum;
        })
        .map((path, index) => {
            return {
                id: index + 1,
                img: images[path],
                alt: `Company ${index + 1}`
            }
        })
})
// ── الدايرة ──
// SLOTS: عدد الأماكن على الدايرة كلها. الجزء الظاهر حوالي 200°، فـ 28 مكان = 13 دايرة ظاهرة على الكمبيوتر (22 = 11).
// لما مكان يعدي من تحت (الجزء المخفي) بياخد اللوجو اللي عليه الدور، فكل الـ 28 لوجو بيعدوا بالترتيب.
const SLOTS = 28
const STEP = 360 / SLOTS
const SPEED = 5 // درجة في الثانية
const rotation = ref(0)
const paused = ref(false)
const slots = computed(() => {
    const list = partners.value
    if (!list.length) return []
    return Array.from({ length: SLOTS }, (_, s) => {
        const total = s * STEP + rotation.value
        const lap = Math.floor(total / 360)
        const order = s - lap * SLOTS                      // ترتيب اللوجو على الدايرة
        const partner = list[((order % list.length) + list.length) % list.length]
        const rad = ((total - lap * 360 - 90) * Math.PI) / 180 // من -90° (تحت) لـ 270° (تحت)
        return {
            id: s,
            img: partner.img,
            alt: partner.alt,
            x: 50 + 50 * Math.cos(rad),
            y: 50 - 50 * Math.sin(rad)
        }
    })
})
// زيادة الزاوية = اللوجوهات اللي فوق بتمشي من اليمين للشمال
let frame = null
let last = 0
const tick = (now) => {
    if (last && !paused.value) rotation.value += ((now - last) / 1000) * SPEED
    last = now
    frame = requestAnimationFrame(tick)
}
onMounted(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    frame = requestAnimationFrame(tick)
})
onBeforeUnmount(() => cancelAnimationFrame(frame))
</script>
<style scoped>
/*
  --wheel: عرض الدايرة الكبيرة بالنسبة لعرض السكشن
  --logo:  حجم الدايرة الصغيرة بالنسبة لعرض الدايرة الكبيرة
*/
.stage {
    --wheel: 150%;
    --logo: 9%;
    position: relative;
    width: 100%;
    aspect-ratio: 8 / 7;
    /* الجزء اللي تحت بيختفي بالتدريج زي الصورة */
    -webkit-mask-image: linear-gradient(to bottom, #000 82%, transparent 100%);
    mask-image: linear-gradient(to bottom, #000 82%, transparent 100%);
}
@media (min-width: 768px) {
    .stage {
        --wheel: 88%;
        aspect-ratio: 11 / 5;
    }
}
.wheel-pos {
    position: absolute;
    left: 50%;
    top: 0;
    width: var(--wheel);
    margin-top: 5%;
    transform: translateX(-50%);
}
.wheel {
    position: relative;
    width: 100%;
    aspect-ratio: 1;
}
.wheel-item {
    position: absolute;
    width: var(--logo);
    transform: translate(-50%, -50%);
}
.stage-center {
    position: absolute;
    left: 50%;
    top: 66%;
    transform: translate(-50%, -50%);
    width: 84%;
    text-align: center;
}
@media (min-width: 768px) {
    .stage-center {
        width: 44%;
        top: 62%;
    }
}
/* ── الدايرة: لوجو جوه، وحواليه حلقة بيضا عريضة وظل ناعم ── */
.partner-circle {
    width: 100%;
    aspect-ratio: 1;
    border-radius: 9999px;
    background: #F8F8F8;
    padding: 7%;
    box-shadow: 0 10px 30px rgb(0 0 0 / 10%), 0 2px 6px rgb(0 0 0 / 6%);
    transition: transform 0.25s ease;
}
.partner-circle:hover {
    transform: scale(1.08);
}
.partner-logo {
    width: 100%;
    height: 100%;
    border-radius: 9999px;
    background: #fff;
    box-shadow: inset 0 0 0 1px rgb(0 0 0 / 8%);
    padding: 14%;
    object-fit: contain;
    display: block;
}
/* ── زرار CTA ── */
.cta-pill {
    margin-top: 2.75rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    height: 3.5rem;
    padding-inline: 2.5rem;
    background: #fff;
    color: #000;
    font-size: 1.1rem;
    font-weight: 700;
    border-radius: 10px;
    /* حلقة #F8F8F8 حوالين الزرار (زي حلقات اللوجوهات) + ظل ناعم برا */
    box-shadow: 0 0 0 7px #F8F8F8, 0 12px 32px rgb(0 0 0 / 10%);
    cursor: pointer;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.cta-pill:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 0 7px #F8F8F8, 0 16px 38px rgb(0 0 0 / 14%);
}
</style>
