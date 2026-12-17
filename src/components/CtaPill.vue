<!--
  زرار "اصنع أثرك": أبيض، حوالينه حلقة #F8F8F8 وظل ناعم

  الاستخدام:
    <CtaPill @click="openConsultationModal">اصنع أثرك</CtaPill>   ← زرار
    <CtaPill to="/services">كل الخدمات</CtaPill>                    ← لينك داخلي
    <CtaPill href="https://...">...</CtaPill>                       ← لينك خارجي (بيفتح في تاب جديد)
    <CtaPill dark @click="...">...</CtaPill>                        ← النسخة الغامقة: خلفية #163F45 وكلام وحلقة بيض

  المسافة اللي فوقه حطها على div حواليه، مش على الزرار نفسه:
    <div class="mt-11"><CtaPill ...>...</CtaPill></div>
  (normalize.css بيصفّر margin أي <button> وبيكسب على كلاسات Tailwind زي mt-11)
-->
<template>
  <router-link v-if="to" :to="to" class="cta-pill" :class="{ 'cta-pill--dark': dark }">
    <slot />
  </router-link>
  <a v-else-if="href" :href="href" target="_blank" rel="noopener noreferrer" class="cta-pill"
    :class="{ 'cta-pill--dark': dark }">
    <slot />
  </a>
  <button v-else type="button" class="cta-pill" :class="{ 'cta-pill--dark': dark }">
    <slot />
  </button>
</template>

<script setup>
defineProps({
  to: { type: [String, Object], default: '' },
  href: { type: String, default: '' },
  dark: { type: Boolean, default: false },
})
</script>

<style scoped>
.cta-pill {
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
  /* حلقة #F8F8F8 حوالين الزرار + ظل ناعم برا */
  box-shadow: 0 0 0 7px #F8F8F8, 0 12px 32px rgb(0 0 0 / 10%);
  cursor: pointer;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.cta-pill:hover {
  transform: translateY(-2px);
  box-shadow: 0 0 0 7px #F8F8F8, 0 16px 38px rgb(0 0 0 / 14%);
}

/* النسخة الغامقة: خلفية #163F45، كلام أبيض، والحلقة اللي حواليه بيضا */
.cta-pill--dark {
  background: #163F45;
  color: #fff;
  box-shadow: 0 0 0 7px #fff, 0 12px 32px rgb(0 0 0 / 10%);
}

.cta-pill--dark:hover {
  box-shadow: 0 0 0 7px #fff, 0 16px 38px rgb(0 0 0 / 14%);
}

.cta-pill:focus-visible {
  outline: 2px solid #79CDCF;
  outline-offset: 9px;
}
</style>
