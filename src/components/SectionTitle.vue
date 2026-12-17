<!--
  هيدر السكشن الموحّد للموقع كله (في النص + خطوط الديكور)

  الاستخدام:
    <SectionTitle
      id="services-heading"
      eyebrow="خدماتنا الاستشارية"
      title="كل ما تحتاجه جمعيتك في مكان واحد"
      highlight="في مكان واحد"
      link-to="/services"
      link-label="كل الخدمات"
    />

  - eyebrow: البادج الصغير فوق العنوان (اختياري)
  - title: العنوان
  - highlight: جزء (أو أكتر من جزء كـ array) من العنوان يتلوّن بلون اللوجو التاني #79CDCF (والباقي بلونه الأول #163F45)
  - linkTo / linkLabel: لينك تحت العنوان زي "كل الخدمات ←" (اختياري)
  - align: 'center' (الافتراضي) أو 'right'
  - lines: خطوط الديكور (فوق الهيدر، وعلى يمين العنوان). الافتراضي true
    ملحوظة: الخطوط بتوصل لحافة الشاشة، فالسكشن لازم يبقى عليه overflow-hidden
  - id: بيتحط على الـ h2 عشان aria-labelledby بتاع السكشن
-->
<template>
    <div class="section-title" :class="[`section-title--${align}`, { 'section-title--lines': lines }]">
        <!-- خط فوق الهيدر: من حافة الشاشة الشمال لحد النص -->
        <span v-if="lines" class="st-line st-line--top" aria-hidden="true"></span>

        <span v-if="eyebrow" class="section-title__eyebrow">{{ eyebrow }}</span>

        <div class="relative inline-block" :class="{ 'mt-4': eyebrow }">
            <h2 :id="id" class="section-title__h2">
                <template v-for="(part, i) in parts" :key="i">
                    <span v-if="part.hl" class="text-nahg-aqua">{{ part.text }}</span>
                    <template v-else>{{ part.text }}</template>
                </template>
            </h2>
            <!-- خط على يمين العنوان، في نفس مستواه -->
            <span v-if="lines" class="st-line st-line--side" aria-hidden="true"></span>
        </div>

        <router-link v-if="linkTo" :to="linkTo" class="section-title__link">
            {{ linkLabel }}
            <span aria-hidden="true">←</span>
        </router-link>
    </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
    title: { type: String, required: true },
    eyebrow: { type: String, default: '' },
    highlight: { type: [String, Array], default: () => [] },
    linkTo: { type: String, default: '' },
    linkLabel: { type: String, default: 'عرض الكل' },
    align: { type: String, default: 'center', validator: (v) => ['right', 'center'].includes(v) },
    lines: { type: Boolean, default: true },
    id: { type: String, default: undefined },
})

// بيقسم العنوان لأجزاء عادية وأجزاء ملوّنة
const parts = computed(() => {
    const hl = (Array.isArray(props.highlight) ? props.highlight : [props.highlight]).filter(Boolean)
    if (!hl.length) return [{ text: props.title, hl: false }]
    const escaped = hl.map((h) => h.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))
    return props.title
        .split(new RegExp(`(${escaped.join('|')})`))
        .filter(Boolean)
        .map((text) => ({ text, hl: hl.includes(text) }))
})
</script>

<style scoped>
.section-title {
    position: relative;
    display: flex;
    flex-direction: column;
}

.section-title--center {
    align-items: center;
    text-align: center;
}

.section-title--right {
    align-items: flex-start;
    text-align: right;
}

.section-title--lines {
    padding-top: 28px;
}

.section-title__eyebrow {
    display: inline-block;
    padding: 4px 16px;
    border-radius: 99px;
    background: #E8F7F3;
    color: #013035;
    font-size: 14px;
    font-weight: 700;
}

.section-title__h2 {
    font-size: 30px;
    font-weight: 700;
    line-height: 1.25;
    color: #163F45; /* لون اللوجو الأول */
}

@media (min-width: 768px) {
    .section-title__h2 {
        font-size: 48px;
    }
}

.section-title__link {
    margin-top: 16px;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-weight: 700;
    color: #013035;
    border-bottom: 2px solid #4ACCAE;
    padding-bottom: 2px;
    transition: gap 0.2s;
}

.section-title__link:hover {
    gap: 12px;
}

/* ===== خطوط الديكور ===== */
.st-line {
    position: absolute;
    display: block;
    height: 1.5px;
    pointer-events: none;
}

/* فوق الهيدر: من حافة الشاشة الشمال لحد النص */
.st-line--top {
    top: 0;
    left: calc(50% - 50vw);
    width: 50vw;
    background: linear-gradient(to right, transparent, #79CDCF);
}

/* على يمين العنوان: من أول العنوان لحد حافة الشاشة */
.st-line--side {
    top: 50%;
    left: calc(100% + 24px);
    width: 50vw;
    background: linear-gradient(to left, transparent, #79CDCF);
}

@media (prefers-reduced-motion: reduce) {
    .section-title__link {
        transition: none;
    }
}
</style>
