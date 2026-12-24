<!--
  غلاف لمشروع صورته لوجو الجهة: خلفية فاتحة بنقط ودواير + اللوجو في كارت أبيض في النص
  + (لو مش compact) الحاجات اللي سلّمناها طايرة حوالين اللوجو بأيقونات

  الاستخدام (لازم يبقى ليه مقاس ثابت و position: relative أو absolute):
    <LogoCover class="relative h-full w-full" :logo="p.image" :alt="`شعار ${p.client}`" :items="p.deliverables.map(d => d.title)" />
    <LogoCover compact ... />   ← نسخة صغيرة من غير الحاجات (للكروت)

  - المقاسات بتتحسب من حجم الغلاف نفسه (container query) فبيظبط في أي مكان
  - اللوجوهات صغيرة (حوالي 250px)، فاللوجو مابيكبرش عن مقاسه الأصلي كتير عشان مايبقاش مغبّش
-->
<template>
    <div class="lc" :class="{ 'lc--compact': compact }">
        <span class="lc__dots" aria-hidden="true"></span>
        <svg class="lc__rings" viewBox="0 0 400 400" aria-hidden="true">
            <circle cx="200" cy="200" r="90" />
            <circle cx="200" cy="200" r="140" />
            <circle cx="200" cy="200" r="190" />
        </svg>

        <div class="lc__tile">
            <img :src="logo" :alt="alt" draggable="false" />
        </div>

        <ul v-if="!compact && items.length" class="lc__chips" aria-label="اللي عملناه">
            <li v-for="(t, i) in items.slice(0, 4)" :key="t" class="lc__chip" :class="`lc__chip--${i + 1}`">
                <span class="lc__icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor"
                        stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path :d="iconFor(t)" />
                    </svg>
                </span>
                {{ t }}
            </li>
        </ul>
    </div>
</template>

<script setup>
defineProps({
    logo: { type: String, required: true },
    alt: { type: String, default: '' },
    items: { type: Array, default: () => [] },
    compact: { type: Boolean, default: false },
})

// أيقونة حسب نوع الحاجة اللي اتسلّمت
const ICONS = {
    web: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18Zm-9 9h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z',
    platform: 'M4 4h16v12H4zM8 20h8M12 16v4M4 9h16',
    docs: 'M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6',
    design: 'M12 3a9 9 0 0 0 0 18c1.1 0 1.7-.9 1.3-1.9-.4-1 .3-2.1 1.4-2.1H17a4 4 0 0 0 4-4c0-5-4-10-9-10ZM7.5 11h.01M10 7.5h.01M14.5 7.5h.01',
    megaphone: 'M3 11v3l12 5V6L3 11Zm12-5 4-2v16l-4-2M6 15l1 5h3l-1-4',
    check: 'm5 12.5 4.5 4.5L19 7.5',
}
const iconFor = (t) => {
    if (/موقع|دومين|بريد/.test(t)) return ICONS.web
    if (/منص|تطبيق|نظام/.test(t)) return ICONS.platform
    if (/حوكم|لائح|لوائح|سياس|ملف|دليل/.test(t)) return ICONS.docs
    if (/هوي|شعار|تصميم/.test(t)) return ICONS.design
    if (/تسويق|إعلان|حمل|سوشيال|تواصل/.test(t)) return ICONS.megaphone
    return ICONS.check
}
</script>

<style scoped>
/* الـ position مش متحدد هنا عن قصد: اللي بيستخدمه يحط relative أو absolute (زي كروت السلايدر) */
.lc {
    overflow: hidden;
    display: grid;
    place-items: center;
    container-type: size;
    background:
        radial-gradient(90% 70% at 50% 0%, rgba(121, 205, 207, 0.35) 0%, rgba(121, 205, 207, 0) 70%),
        linear-gradient(180deg, #EEF8F8 0%, #FFFFFF 100%);
}

/* شبكة نقط باهتة بتختفي ناحية الأطراف */
.lc__dots {
    position: absolute;
    inset: 0;
    background-image: radial-gradient(rgba(22, 63, 69, 0.16) 1.1px, transparent 1.6px);
    background-size: 16px 16px;
    -webkit-mask-image: radial-gradient(closest-side, #000 30%, transparent 100%);
    mask-image: radial-gradient(closest-side, #000 30%, transparent 100%);
}

/* دواير حوالين اللوجو */
.lc__rings {
    position: absolute;
    width: max(120cqw, 120cqh);
    height: max(120cqw, 120cqh);
    fill: none;
    stroke: rgba(121, 205, 207, 0.55);
    stroke-width: 1;
}

.lc__rings circle:nth-child(2) {
    stroke-dasharray: 3 6;
}

/* كارت اللوجو */
.lc__tile {
    position: relative;
    display: grid;
    place-items: center;
    width: min(62cqw, 340px);
    padding: min(7cqw, 34px) min(8cqw, 40px);
    border-radius: min(5cqw, 24px);
    background: #fff;
    border: 1px solid #E1EEEE;
    box-shadow: 0 24px 50px -24px rgba(22, 63, 69, 0.4), 0 2px 6px rgba(22, 63, 69, 0.06);
}

.lc__tile img {
    width: 100%;
    max-width: 280px;
    height: auto;
}

.lc--compact .lc__tile {
    width: min(72cqw, 260px);
    padding: 7cqw 8cqw;
}

/* الحاجات اللي سلّمناها */
.lc__chips {
    position: absolute;
    inset: 0;
    pointer-events: none;
}

.lc__chip {
    position: absolute;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 7px 14px 7px 8px;
    border-radius: 99px;
    background: #fff;
    border: 1px solid #E1EEEE;
    box-shadow: 0 14px 30px -16px rgba(22, 63, 69, 0.45);
    font-size: clamp(12px, 3.2cqw, 15px);
    font-weight: 700;
    color: #163F45;
    white-space: nowrap;
    animation: lc-float 6s ease-in-out infinite;
}

.lc__icon {
    display: grid;
    place-items: center;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: #163F45;
    color: #79CDCF;
}

/* أماكن الحاجات حوالين اللوجو */
.lc__chip--1 {
    top: 13%;
    right: 8%;
}

.lc__chip--2 {
    top: 24%;
    left: 6%;
    animation-delay: -2s;
}

.lc__chip--3 {
    bottom: 14%;
    right: 12%;
    animation-delay: -4s;
}

.lc__chip--4 {
    bottom: 22%;
    left: 9%;
    animation-delay: -3s;
}

@keyframes lc-float {

    0%,
    100% {
        transform: translateY(0);
    }

    50% {
        transform: translateY(-6px);
    }
}

@media (prefers-reduced-motion: reduce) {
    .lc__chip {
        animation: none;
    }
}
</style>
