<!--
  بانر أول الصفحة الداخلية (من نحن، سابقة الأعمال، تواصل معنا، ...)
  الشكل: خلفية بيضا فيها موجات رمادي فاتح، وركنين ملوّنين بلون نهج (#163F45):
  فوق على الشمال وتحت على اليمين، وبين كل ركن والأبيض خط أبيض رفيع وخط فيروزي (#79CDCF)
  الكلام في النص: العنوان (اسم الصفحة) ← الوصف — من غير مسار تنقل
  (pageTitle لسه موجودة عشان الصفحات اللي بتبعتها، بس مش بتتعرض)
  الاستخدام: <sectionHeader title="..." description="..." />
-->
<template>
  <section class="ph" dir="rtl">
    <!-- الخلفية: SVG بيتمطّ على عرض البانر كله -->
    <svg class="ph__bg" viewBox="0 0 1440 300" preserveAspectRatio="none" aria-hidden="true">
      <defs>
        <linearGradient id="ph-shade-l" x1="0" y1="1" x2="1" y2="0">
          <stop offset="0" stop-color="#E4ECEC" />
          <stop offset="1" stop-color="#E4ECEC" stop-opacity="0" />
        </linearGradient>
        <linearGradient id="ph-shade-r" x1="1" y1="0" x2="0" y2="1">
          <stop offset="0" stop-color="#E4ECEC" />
          <stop offset="1" stop-color="#E4ECEC" stop-opacity="0" />
        </linearGradient>
      </defs>
      <!-- الركن الشمال فوق (+ الموجة الرمادي اللي جنبه) — في الموبايل بيضيق بالعرض -->
      <g class="ph__left">
        <path d="M560 0H900Q470 95 200 300H40Q230 115 560 0Z" fill="url(#ph-shade-l)" />
        <path d="M0 0H520Q230 110 40 300H0Z" fill="#fff" />
        <path d="M0 0H470Q190 105 0 300Z" fill="#79CDCF" />
        <path d="M0 0H455Q175 103 0 288Z" class="ph__corner" />
      </g>
      <!-- الركن اليمين تحت (+ الموجة الرمادي اللي جنبه) -->
      <g class="ph__right">
        <path d="M1400 0Q1190 185 780 300H960Q1300 170 1428 0Z" fill="url(#ph-shade-r)" />
        <path d="M1440 0V300H960Q1300 170 1428 0Z" fill="#fff" />
        <path d="M1440 0V300H1010Q1320 180 1440 0Z" fill="#79CDCF" />
        <path d="M1440 22V300H1025Q1330 185 1440 22Z" class="ph__corner" />
      </g>
    </svg>
    <div class="ph__content">
      <h1 class="ph__title">{{ title }}</h1>
      <p v-if="description" class="ph__desc">{{ description }}</p>
    </div>
  </section>
</template>
<script setup>
defineProps({
  title: {
    type: String,
    default: 'خدماتنا التقنية'
  },
  pageTitle: {
    type: String,
    default: 'الخدمات'
  },
  description: {
    type: String,
    default: 'نقدم مجموعة متكاملة من الخدمات الاستراتيجية بأعلى معايير الجودة وفقًا للمركز الوطني لتنمية القطاع غير الربحي'
  }
})
</script>
<style scoped>
.ph {
  position: relative;
  overflow: hidden;
  min-height: 170px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #fff;
  box-shadow: 0 18px 40px -30px rgba(22, 63, 69, 0.45);
}
.ph__bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}
.ph__corner {
  fill: #163F45;
}
/* الركنين بيضيقوا من عند حافتهم (في الموبايل) */
.ph__left {
  transform-origin: 0 0;
}
.ph__right {
  transform-origin: 1440px 0;
}
/* ===== الكلام في النص ===== */
.ph__content {
  position: relative;
  z-index: 1;
  max-width: 760px;
  /* تحت أكتر من فوق: الكلام طالع لفوق شوية */
  padding: 8px 24px 30px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
}
.ph__title {
  font-size: clamp(30px, 4.4vw, 52px);
  font-weight: 800;
  line-height: 1.2;
  margin: 0;
  color: #163F45;
  text-wrap: balance;
}
.ph__desc {
  margin: 8px 0 0;
  max-width: 680px;
  font-size: 19px;
  font-weight: 700;
  line-height: 1.8;
  color: #163F45;
}
/* ===== الموبايل: الركنين أصغر والكلام بعيد عنهم ===== */
@media (max-width: 767px) {
  .ph {
    min-height: 160px;
  }
  .ph__left,
  .ph__right {
    transform: scaleX(0.55);
  }
  .ph__content {
    padding: 12px 40px 28px;
  }
  .ph__desc {
    font-size: 16px;
  }
}
</style>
