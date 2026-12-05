<template>
    <section id="methodology" class="relative py-16 md:py-24 bg-white overflow-hidden" aria-labelledby="methodology-heading">

        <div class="relative max-w-7xl mx-auto px-4 sm:px-6">

            <!-- العنوان (الهيدر الموحّد) -->
            <SectionTitle
                id="methodology-heading"
                title="ثلاث مراحل من التشخيص إلى الأثر."
                :highlight="['التشخيص', 'الأثر', '.']"
            />

            <!-- الكروت -->
            <ol class="mt-10 md:mt-14 grid gap-5 md:grid-cols-3">
                <li v-for="(step, i) in steps" :key="step.title" class="step-card">
                    <div class="step-card__text">
                        <span class="step-card__num">
                            <span class="text-[#4ACCAE]">.</span>{{ String(i + 1).padStart(2, '0') }}<span class="text-[#4ACCAE]">/</span>
                        </span>
                        <h3 class="step-card__title">{{ step.title }}</h3>
                        <p class="step-card__desc">{{ step.text }}</p>
                    </div>

                    <!-- الصورة: src/assets/imgs/steps/1 أو 2 أو 3 -->
                    <div class="step-card__media">
                        <img v-if="step.img" :src="step.img" :alt="step.title" loading="lazy" class="step-card__img"
                            :class="{ 'step-card__img--cover': step.cover }" />
                        <div v-else class="step-card__placeholder" aria-hidden="true">
                            <span v-html="step.icon"></span>
                        </div>
                    </div>
                </li>
            </ol>
        </div>
    </section>
</template>

<script setup>
import SectionTitle from './SectionTitle.vue'

// الصور اختيارية: حطها في src/assets/imgs/steps/ بالأرقام 1 و 2 و 3
// لو الصورة مش موجودة بيظهر مكانها أيقونة المرحلة
const images = import.meta.glob('@/assets/imgs/steps/*.{webp,png,jpg,jpeg}', { eager: true, import: 'default' })
const imgFor = (name) => {
    const path = Object.keys(images).find((p) => p.split('/').pop().split('.')[0] === name)
    return path ? images[path] : null
}

const svg = (paths) =>
    `<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">${paths}</svg>`

const steps = [
    {
        title: 'التشخيص والتخطيط',
        text: 'نقيّم الوضع الحالي للجمعية، ثم نصيغ مع فريقكم الأهداف والمبادرات ومؤشرات الأداء في خطة واضحة.',
        icon: svg('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/><path d="M8 11h6M11 8v6"/>'),
    },
    {
        title: 'التنفيذ والتمكين',
        cover: true, // صورة عريضة: بتملا المساحة كلها
        text: 'ننفّذ المبادرات، وندرّب الفريق، ونبني الأنظمة والسياسات التي تضمن استمرار العمل.',
        icon: svg('<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h11"/>'),
    },
    {
        title: 'قياس الأثر والاستدامة',
        text: 'نقيس النتائج، ونُعدّ تقارير الأثر للمانحين، ونضع خطة الاستدامة للمرحلة القادمة.',
        icon: svg('<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/><path d="M15 8h4v4"/>'),
    },
].map((s, i) => ({ ...s, img: imgFor(String(i + 1)) }))
</script>

<style scoped>
/* ===== الكارت ===== */
.step-card {
    position: relative;
    display: flex;
    flex-direction: column;
    min-height: 460px;
    border-radius: 24px;
    background: #0A0A0A;
    overflow: hidden;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.step-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 24px 48px -20px rgba(1, 48, 53, 0.45);
}

.step-card__text {
    padding: 24px 24px 0;
}

.step-card__num {
    font-size: 15px;
    font-weight: 700;
    color: #ffffff;
    direction: ltr;
    unicode-bidi: isolate;
    display: inline-block;
}

.step-card__title {
    margin-top: 14px;
    font-size: 26px;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.35;
}

.step-card__desc {
    margin-top: 10px;
    font-size: 14px;
    line-height: 1.9;
    color: #A3A3A3;
}

/* مكان الصورة تحت */
.step-card__media {
    position: relative;
    flex: 1;
    min-height: 260px;
    margin-top: 20px;
}

.step-card__img {
    position: absolute;
    bottom: 0;
    left: 50%;
    transform: translateX(-50%);
    width: 100%;
    height: 118%;
    object-fit: contain;
    object-position: bottom center;
    /* أول الصورة بيدوب في الأسود، فمفيش حافة باينة */
    -webkit-mask-image: linear-gradient(to bottom, transparent 0%, #000 22%);
    mask-image: linear-gradient(to bottom, transparent 0%, #000 22%);
    transition: transform 0.4s ease;
}

.step-card__img--cover {
    height: 100%;
    object-fit: cover;
    object-position: center;
}

.step-card:hover .step-card__img {
    transform: translateX(-50%) scale(1.04);
}

/* لحد ما الصور تيجي: أيقونة المرحلة في دايرة بتوهج نعناعي */
.step-card__placeholder {
    position: absolute;
    inset: 0;
    display: grid;
    place-items: center;
    color: #4ACCAE;
    background: radial-gradient(circle at 50% 70%, rgba(74, 204, 174, 0.18), transparent 60%);
}

.step-card__placeholder > span {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    border: 1px solid rgba(74, 204, 174, 0.35);
    background: rgba(74, 204, 174, 0.06);
}

/* موبايل */
@media (max-width: 639px) {
    .step-card {
        min-height: 420px;
    }
}

@media (prefers-reduced-motion: reduce) {
    .step-card,
    .step-card__img {
        transition: none;
    }

    .step-card:hover,
    .step-card:hover .step-card__img {
        transform: translateX(-50%);
    }

    .step-card:hover {
        transform: none;
    }
}
</style>
