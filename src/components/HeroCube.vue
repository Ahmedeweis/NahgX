<!--
  الهيرو الجديد (ستايل Resend بس فاتح وبألوان نهج)
  الهيرو القديم لسه موجود في HeroSection.vue — للرجوع له بدّل الـ import في HomeView.vue
-->
<template>
  <section class="hero" :class="{ 'hero--under-header': underHeader }" dir="rtl" aria-labelledby="hero-heading">
    <!-- الخلفية: إضاءة ناعمة + شعاع مايل زي الريفرنس -->
    <div class="hero__bg" aria-hidden="true">
      <span class="hero__glow"></span>
      <span class="hero__beam"></span>
      <span class="hero__beam hero__beam--soft"></span>
    </div>

    <div class="relative max-w-7xl mx-auto px-5 sm:px-6 lg:px-8">
      <div class="hero__grid">
        <!-- النص -->
        <div class="hero__copy">
          <h1 id="hero-heading" class="hero__title">
            <span class="hero__line">نهج التنفيذ</span>
            <span class="hero__sub">
              <span class="hero__line">شريكك الاستراتيجي</span>
              <span class="hero__line hero__line--accent">للاستدامة</span>
            </span>
          </h1>

          <p class="hero__lead">
            فريق متخصص يقدّم أفضل الخدمات الاستراتيجية للمنظمات غير الربحية،
            لضمان التمكين والاستدامة وفق معايير المركز الوطني لتنمية القطاع غير الربحي.
          </p>

          <div class="hero__actions">
            <!-- الزرار أبو الشُرَط (OffsetButton) -->
            <OffsetButton @click="openConsultation">احجز استشارة</OffsetButton>
            <router-link to="/portfolio" class="hero__ghost">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <rect x="3" y="3" width="13" height="13" rx="2.5" stroke="currentColor" stroke-width="1.8" />
                <path d="M8 21h10.5A2.5 2.5 0 0021 18.5V8" stroke="currentColor" stroke-width="1.8"
                  stroke-linecap="round" />
              </svg>
              سابقة الأعمال
            </router-link>
          </div>
        </div>

        <!-- المكعب -->
        <div class="hero__visual">
          <span class="hero__shadow" aria-hidden="true"></span>
          <RubikCube class="hero__cube" />
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import RubikCube from './RubikCube.vue'
import OffsetButton from './OffsetButton.vue'
import { useContactModal } from '../composables/useContactModal'

// underHeader: الخلفية بتطلع لفوق تحت التوب بار + الهيدر (لازم يبقوا transparent)
defineProps({
  underHeader: { type: Boolean, default: false },
})

const { open: openConsultation } = useContactModal()
</script>

<style scoped>
.hero {
  --teal: #163F45; /* ألوان الهوية الجديدة */
  --aqua: #79CDCF;
  position: relative;
  overflow: hidden;
  isolation: isolate;
  background: linear-gradient(180deg, #ffffff 0%, #f2f9fa 55%, #F4F9FE 100%);
}

/* الخلفية تحت الهيدر: ارتفاع التوب بار (h-11) + الهيدر (h-20) = 7.75rem */
.hero--under-header {
  --header-h: 7.75rem;
  margin-top: calc(-1 * var(--header-h));
  padding-top: var(--header-h);
}

/* ---------- الخلفية ---------- */
.hero__bg {
  position: absolute;
  inset: 0;
  z-index: -1;
  pointer-events: none;
}

/* لمعة ورا المكعب */
.hero__glow {
  position: absolute;
  top: -10%;
  left: -5%;
  width: 70%;
  height: 110%;
  background: radial-gradient(closest-side, rgba(121, 205, 207, 0.14), rgba(121, 205, 207, 0.04) 55%, transparent);
}

/* الشعاع المايل اللي تحت (النسخة الفاتحة من شعاع الريفرنس) */
.hero__beam {
  position: absolute;
  left: -20%;
  right: -20%;
  top: 68%;
  height: 160px;
  transform: rotate(-9deg);
  background: linear-gradient(90deg, transparent, rgba(22, 63, 69, 0.07) 30%, rgba(22, 63, 69, 0.04) 60%, transparent);
  filter: blur(40px);
}

.hero__beam--soft {
  top: 76%;
  height: 60px;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.95) 35%, rgba(255, 255, 255, 0.6) 70%, transparent);
  filter: blur(18px);
}

/* ---------- الجريد ---------- */
.hero__grid {
  display: grid;
  grid-template-columns: 1fr;
  align-items: center;
  gap: 1rem;
  padding-block: 1.75rem 2rem;
}

@media (min-width: 1024px) {
  .hero__grid {
    grid-template-columns: 1.05fr 1fr;
    gap: 2rem;
    min-height: min(calc(100svh - 7.75rem), 600px);
    padding-block: 0 2.5rem; /* قريب من الهيدر */
  }
}

/* ---------- النص ---------- */
.hero__copy {
  position: relative;
  z-index: 1;
  text-align: right;
}

.hero__title {
  display: flex;
  flex-direction: column;
  font-size: clamp(3rem, 6.2vw, 5.6rem);
  font-weight: 700;
  line-height: 1.15;
  margin-bottom: -0.1em;
}

.hero__line {
  white-space: nowrap;
}

/* السطر التاني: "شريكك الاستراتيجي للاستدامة" على سطر واحد وأصغر من "نهج التنفيذ" */
.hero__sub {
  display: flex;
  flex-wrap: nowrap;
  gap: 0.3em;
  font-size: clamp(1.45rem, 2.9vw, 2.6rem);
  line-height: 1.4;
  margin-top: 0.15em;
}

.hero__line {
  /* درجات التيل من فوق لتحت، زي تدرّج الأبيض للرمادي في الريفرنس */
  background: linear-gradient(180deg, var(--teal) 15%, #517074 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  padding-bottom: 0.12em; /* عشان ذيول الحروف العربي متتقصّش */
}

.hero__line--accent {
  background-image: linear-gradient(180deg, #79CDCF 10%, #3f9fa2 100%);
}

.hero__lead {
  margin-top: 0.75rem;
  max-width: 34rem;
  font-size: clamp(1rem, 1.35vw, 1.2rem);
  line-height: 1.9;
  font-weight: 500;
  color: #517074;
}

.hero__actions {
  margin-top: 2.25rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.75rem 1.75rem;
}

.hero__ghost {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  font-weight: 700;
  font-size: 1rem;
  color: var(--teal);
  opacity: 0.8;
  transition: opacity 0.2s ease;
}

.hero__ghost:hover {
  opacity: 1;
}

.hero__ghost:focus-visible {
  outline: 2px solid var(--aqua);
  outline-offset: 3px;
}

/* ---------- المكعب ---------- */
.hero__visual {
  position: relative;
  width: 100%;
  max-width: 360px;
  aspect-ratio: 1;
  margin: -1.5rem auto 0;
}

@media (min-width: 1024px) {
  .hero__visual {
    margin-top: 0;
  }
}

@media (min-width: 640px) and (max-width: 1023px) {
  .hero__visual {
    max-width: 440px;
  }
}

@media (min-width: 1024px) {
  .hero__visual {
    max-width: 600px;
  }
}

.hero__cube {
  position: absolute;
  inset: 0;
}

/* ظل ناعم تحت المكعب */
.hero__shadow {
  position: absolute;
  left: 50%;
  bottom: 9%;
  width: 52%;
  height: 9%;
  transform: translateX(-50%);
  border-radius: 50%;
  background: radial-gradient(closest-side, rgba(22, 63, 69, 0.22), rgba(22, 63, 69, 0.06) 60%, transparent);
  filter: blur(6px);
}
</style>
