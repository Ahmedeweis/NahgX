<!--
  زرارين الهيدر: الدارك مود (قمر ↔ شمس) واللغة (En ↔ ع)
  الحالة في composables/usePreferences.js
-->
<template>
  <div class="flex items-center gap-1.5">
    <!-- الثيم: في الفاتح بيظهر قمر (يحوّل لغامق)، وفي الغامق شمس (يحوّل لفاتح) -->
    <!-- الزرارين متعطّلين مؤقتاً — للتفعيل: THEME_ENABLED / LANG_ENABLED = true في usePreferences.js -->
    <!-- الـ span اللي برا عشان التولتيب "قريباً" يظهر في الهوفر حتى والزرار disabled -->
    <span class="hdr-tip-wrap">
    <button type="button" class="hdr-icon" @click="toggleTheme" :disabled="!themeEnabled"
      :aria-label="!themeEnabled ? 'الوضع الداكن (قريباً)' : isDark ? 'الوضع الفاتح' : 'الوضع الداكن'"
      :title="themeEnabled ? (isDark ? 'الوضع الفاتح' : 'الوضع الداكن') : undefined">
      <transition name="hdr-swap" mode="out-in">
        <svg v-if="!isDark" key="moon" width="19" height="19" viewBox="0 0 24 24" fill="none" aria-hidden="true">
          <path d="M20.5 14.2A8.5 8.5 0 019.8 3.5a8.5 8.5 0 1010.7 10.7z" stroke="currentColor" stroke-width="1.9"
            stroke-linecap="round" stroke-linejoin="round" />
        </svg>
        <svg v-else key="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">
          <circle cx="12" cy="12" r="4.2" stroke="currentColor" stroke-width="1.9" />
          <path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4"
            stroke="currentColor" stroke-width="1.9" stroke-linecap="round" />
        </svg>
      </transition>
    </button>
    <span v-if="!themeEnabled" class="hdr-tip" aria-hidden="true">قريباً</span>
    </span>

    <!-- اللغة: بيظهر اللغة اللي هيتحوّل لها -->
    <span class="hdr-tip-wrap">
    <button type="button" class="hdr-icon hdr-icon--lang" @click="toggleLang" :disabled="!langEnabled"
      :aria-label="!langEnabled ? 'English (قريباً)' : lang === 'ar' ? 'English' : 'العربية'"
      :title="langEnabled ? (lang === 'ar' ? 'English' : 'العربية') : undefined">
      <transition name="hdr-swap" mode="out-in">
        <span v-if="lang === 'ar'" key="en" lang="en" class="hdr-lang-en">En</span>
        <span v-else key="ar" lang="ar" class="hdr-lang-ar">ع</span>
      </transition>
    </button>
    <span v-if="!langEnabled" class="hdr-tip" aria-hidden="true">قريباً</span>
    </span>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { usePreferences } from '../composables/usePreferences'

const { theme, lang, toggleTheme, toggleLang, themeEnabled, langEnabled } = usePreferences()
const isDark = computed(() => theme.value === 'dark')
</script>

<style scoped>
.hdr-icon {
  width: 2.6rem;
  height: 2.6rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 0.8rem;
  color: #163F45;
  /* من غير خلفية ولا بوردر — أيقونة بس */
  border: 0;
  background: transparent;
  cursor: pointer;
  transition: color 0.2s ease, opacity 0.2s ease;
}

.hdr-icon:hover:not(:disabled) {
  color: #517074;
}

.hdr-icon:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

/* تولتيب "قريباً": أسود وكلام أبيض، بيظهر تحت الأيقونة في الهوفر */
.hdr-tip-wrap {
  position: relative;
  display: inline-flex;
}

.hdr-tip {
  position: absolute;
  top: calc(100% + 8px);
  left: 50%;
  transform: translate(-50%, -4px);
  padding: 0.3rem 0.7rem;
  border-radius: 0.5rem;
  background: #000;
  color: #fff;
  font-size: 0.8rem;
  font-weight: 700;
  line-height: 1.4;
  white-space: nowrap;
  pointer-events: none;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.15s ease, transform 0.15s ease, visibility 0.15s;
  z-index: 60;
}

/* السهم الصغير فوق التولتيب */
.hdr-tip::before {
  content: '';
  position: absolute;
  bottom: 100%;
  left: 50%;
  transform: translateX(-50%);
  border: 5px solid transparent;
  border-bottom-color: #000;
}

.hdr-tip-wrap:hover .hdr-tip {
  opacity: 1;
  visibility: visible;
  transform: translate(-50%, 0);
}

.hdr-icon:focus-visible {
  outline: 2px solid #79CDCF;
  outline-offset: 2px;
}

.hdr-lang-en {
  font-size: 0.9rem;
  font-weight: 700;
  letter-spacing: 0.01em;
}

.hdr-lang-ar {
  font-size: 1.15rem;
  font-weight: 800;
  line-height: 1;
  margin-top: -0.15em;
}

/* حركة التبديل */
.hdr-swap-enter-active,
.hdr-swap-leave-active {
  transition: opacity 0.18s ease, transform 0.25s ease;
}

.hdr-swap-enter-from {
  opacity: 0;
  transform: rotate(-60deg) scale(0.6);
}

.hdr-swap-leave-to {
  opacity: 0;
  transform: rotate(60deg) scale(0.6);
}

@media (prefers-reduced-motion: reduce) {

  .hdr-swap-enter-active,
  .hdr-swap-leave-active {
    transition: none;
  }
}
</style>
