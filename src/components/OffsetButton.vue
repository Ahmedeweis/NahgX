<!--
  زرار "Our Services" (من مشروع Light-Online): زرار مصمت وتحته وعلى جنبه خطين
  مزاحين زي ظل مرسوم. في الهوفر الزرار بيبقى أبيض وحدوده غامقة، والخطين بيتقفلوا (زي الأصل).

  الاستخدام:
    <OffsetButton to="/services">خدماتنا</OffsetButton>               ← لينك داخلي
    <OffsetButton href="https://...">...</OffsetButton>                 ← لينك خارجي
    <OffsetButton @click="open">احجز استشارة</OffsetButton>            ← زرار

  الألوان (الافتراضي ألوان الهوية):
    color       لون الزرار          (افتراضي #163F45)
    line-color  لون الخطين المزاحين (افتراضي #79CDCF)
    text-color  لون الكلام          (افتراضي أبيض)
  الألوان الأصلية في Light-Online:
    <OffsetButton color="#F50A43" line-color="#fff">Our Services</OffsetButton>

  المسافة اللي فوقه حطها على div حواليه، مش على الزرار نفسه:
    <div class="mt-11"><OffsetButton ...>...</OffsetButton></div>
  (normalize.css بيصفّر margin أي <button> وبيكسب على كلاسات Tailwind زي mt-11)
-->
<template>
  <router-link v-if="to" :to="to" class="offset-btn" :style="vars">
    <slot />
  </router-link>
  <a v-else-if="href" :href="href" target="_blank" rel="noopener noreferrer" class="offset-btn" :style="vars">
    <slot />
  </a>
  <button v-else :type="type" class="offset-btn" :style="vars">
    <slot />
  </button>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  to: { type: [String, Object], default: '' },
  href: { type: String, default: '' },
  type: { type: String, default: 'button' },
  color: { type: String, default: '#163F45' },
  lineColor: { type: String, default: '#79CDCF' },
  textColor: { type: String, default: '#ffffff' },
})

const vars = computed(() => ({
  '--ob-color': props.color,
  '--ob-line': props.lineColor,
  '--ob-text': props.textColor,
}))
</script>

<style scoped>
.offset-btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 150px;
  height: 50px;
  padding-inline: 1.5rem;
  font-size: 16px;
  font-weight: 700;
  color: var(--ob-text);
  background-color: var(--ob-color);
  border: 2px solid var(--ob-color);
  cursor: pointer;
  transition: background-color 0.25s ease, border-color 0.25s ease, color 0.25s ease;
}

/* الهوفر: خلفية بيضا، والحدود والكلام بلون الزرار الغامق */
.offset-btn:hover {
  background-color: #fff;
  border-color: var(--ob-color);
  color: var(--ob-color);
}

/* الخط اللي تحت */
.offset-btn::after {
  content: '';
  position: absolute;
  bottom: -6px;
  left: 6px;
  width: 102%;
  height: 2px; /* سُمك الخط */
  background-color: var(--ob-line);
  transition: width 0.3s ease;
}

/* الخط اللي على الجنب */
.offset-btn::before {
  content: '';
  position: absolute;
  top: 10px;
  right: -6px;
  width: 2px; /* سُمك الخط */
  height: 102%;
  background-color: var(--ob-line);
  transition: height 0.3s ease;
}

/* في الهوفر الخطين بيتقفلوا (زي الأصل) */
.offset-btn:hover::after {
  width: 0;
}

.offset-btn:hover::before {
  height: 0;
}

.offset-btn:focus-visible {
  outline: 2px solid var(--ob-line);
  outline-offset: 10px;
}

@media (prefers-reduced-motion: reduce) {

  .offset-btn,
  .offset-btn::after,
  .offset-btn::before {
    transition: none;
  }
}
</style>
