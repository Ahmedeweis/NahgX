<template>
  <!-- الهيدر بس اللي بيفضل ثابت فوق وانت بتنزل (sticky) — التوب بار بيمشي مع الصفحة عادي
       transparent: من غير خلفية ولا ظل فوق الهيرو (في الرئيسية)، وأول ما الصفحة تنزل بيبقى أبيض -->
  <div class="w-full sticky top-0 z-50 transition-[background-color,box-shadow] duration-300"
    :class="transparent && !isScrolled ? 'bg-transparent' : 'bg-white shadow-[0_2px_20px_rgba(22,63,69,0.08)]'">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center h-20">
        <!-- Logo -->
        <!-- اللوجو الثانوي (الأفقي) من ملف الهوية: src/assets/brand/ -->
        <router-link to="/" class="flex items-center shrink-0" aria-label="شركة نهج — الرئيسية">
          <img src="../assets/brand/logo-horizontal.svg" class="h-12 xl:h-14 w-auto" alt="شركة نهج"
            width="154" height="48" />
        </router-link>

        <!-- Nav Links (Desktop) -->
        <nav class="hidden lg:flex items-center gap-1 xl:gap-2 ms-6 xl:ms-10">
          <template v-for="item in navItems" :key="item.label">
            <!-- رابط خارجي (الأسعار) -->
            <a v-if="item.external || item.route.startsWith('http')" :href="item.route" target="_blank"
              rel="noopener noreferrer"
              class="px-2.5 xl:px-4 py-2.5 whitespace-nowrap rounded-xl text-[15px] xl:text-[17px] font-bold transition-all duration-200 relative text-nahg-dark/55 hover:text-nahg-dark cursor-pointer">
              {{ item.label }}
            </a>

            <!-- روابط الصفحات الداخلية -->
            <router-link v-else :to="item.route"
              class="nav-link px-2.5 xl:px-4 py-2.5 whitespace-nowrap rounded-xl text-[15px] xl:text-[17px] font-bold transition-all duration-200 relative text-nahg-dark/55 hover:text-nahg-dark"
              active-class="nav-link--active">
              {{ item.label }}
            </router-link>
          </template>
        </nav>

        <!-- في الآخر: الدارك مود + اللغة + زرار قائمة الموبايل -->
        <div class="flex items-center gap-2 ms-auto">
          <HeaderToggles />

          <!-- Mobile Menu Toggle Button -->
          <button @click="isMobileMenuOpen = !isMobileMenuOpen" type="button" :aria-expanded="isMobileMenuOpen"
            aria-label="قائمة التنقل"
            class="lg:hidden w-11 h-11 flex items-center justify-center rounded-xl bg-nahg-aqua-4 text-nahg-dark hover:bg-nahg-aqua-4/80 transition-colors focus:outline-none cursor-pointer">
            <svg v-if="!isMobileMenuOpen" width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path d="M4 6H20M4 12H20M4 18H20" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" />
            </svg>
            <svg v-else width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path d="M6 18L18 6M6 6L18 18" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"
                stroke-linejoin="round" />
            </svg>
          </button>
        </div>

        <!-- زرار "احجز استشارة" اتشال من الهيدر مؤقتاً — للرجوع: انقل البلوك ده جوه الـ div اللي فوق قبل HeaderToggles
          <!— CTA Button (Desktop) —>
          <div class="hidden lg:flex items-center">
            <button @click="openConsultationModal" type="button"
              class="group relative inline-flex items-center gap-2.5 px-5 xl:px-7 py-3.5 whitespace-nowrap bg-nahg-dark text-white font-bold text-[15px] xl:text-base rounded-xl shadow-md overflow-hidden transition-all duration-300 hover:shadow-lg hover:-translate-y-0.5 active:translate-y-0 cursor-pointer">
              <span class="relative z-10">احجز استشارة</span>
              <div
                class="absolute inset-0 bg-gradient-to-r from-nahg-dark via-nahg-dark-2 to-nahg-aqua opacity-0 group-hover:opacity-100 transition-opacity duration-300">
              </div>
            </button>
          </div>
        -->
      </div>
    </div>

    <!-- Mobile Dropdown Menu -->
    <transition enter-active-class="transition duration-200 ease-out"
      enter-from-class="transform -translate-y-2 opacity-0" enter-to-class="transform translate-y-0 opacity-100"
      leave-active-class="transition duration-150 ease-in" leave-from-class="transform translate-y-0 opacity-100"
      leave-to-class="transform -translate-y-2 opacity-0">
      <div v-if="isMobileMenuOpen"
        class="lg:hidden border-t border-nahg-aqua-4/80 bg-white/95 backdrop-blur-md shadow-xl px-4 pt-3 pb-6">
        <nav class="flex flex-col space-y-1">
          <template v-for="item in navItems" :key="item.label">
            <!-- رابط خارجي للموبايل -->
            <a v-if="item.external || item.route.startsWith('http')" :href="item.route" target="_blank"
              rel="noopener noreferrer" @click="isMobileMenuOpen = false"
              class="flex items-center justify-between px-4 py-3 rounded-xl text-base font-bold transition-all duration-200 text-nahg-dark/80 hover:text-nahg-dark hover:bg-nahg-aqua-4/60 cursor-pointer">
              <span>{{ item.label }}</span>
              <svg class="w-4 h-4 text-nahg-dark/40 rotate-180" fill="none" viewBox="0 0 24 24"
                stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
              </svg>
            </a>

            <!-- روابط الصفحات الداخلية للموبايل -->
            <router-link v-else :to="item.route" @click="isMobileMenuOpen = false"
              class="flex items-center justify-between px-4 py-3 rounded-xl text-base font-bold transition-all duration-200 text-nahg-dark/80 hover:text-nahg-dark hover:bg-nahg-aqua-4/60"
              active-class="!text-nahg-dark !bg-nahg-aqua-4 font-extrabold">
              <span>{{ item.label }}</span>
              <svg class="w-4 h-4 text-nahg-dark/40 rotate-180" fill="none" viewBox="0 0 24 24"
                stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
              </svg>
            </router-link>
          </template>
        </nav>

        <!-- زرار "احجز استشارة" بتاع الموبايل اتشال مؤقتاً
        <div class="pt-4 mt-3 border-t border-nahg-aqua-4/70">
          <button @click="isMobileMenuOpen = false; openConsultationModal()" type="button"
            class="w-full flex items-center justify-center gap-2 py-3.5 bg-nahg-dark text-white font-bold text-[15px] rounded-xl shadow-md active:scale-[0.99] transition-all cursor-pointer hover:bg-nahg-dark-2">
            <span>احجز استشارة</span>
            <svg class="w-4 h-4 rotate-180" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M14 5l7 7m0 0l-7 7m7-7H3" />
            </svg>
          </button>
        </div>
        -->
      </div>
    </transition>

    <!-- Consultation Booking Modal -->
    <ConsultationModal />
  </div>
</template>

<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import ConsultationModal from './ConsultationModal.vue'
import HeaderToggles from './HeaderToggles.vue'
import { useContactModal } from '../composables/useContactModal'

defineProps({
  transparent: { type: Boolean, default: false },
})

const route = useRoute()
const isMobileMenuOpen = ref(false)
const { open: openConsultationModal } = useContactModal()

// أول ما الصفحة تنزل (بعد التوب بار، h-11 = 44px) الهيدر الشفاف بياخد خلفية بيضا
const isScrolled = ref(false)
const onScroll = () => {
  isScrolled.value = window.scrollY > 44
}
onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => {
  window.removeEventListener('scroll', onScroll)
})

// Close mobile menu automatically on page/route change
watch(() => route.path, () => {
  isMobileMenuOpen.value = false
})

const navItems = [
  { label: 'الرئيسية', route: '/' },
  { label: 'عن الشركة', route: '/about' },
  { label: 'الخدمات', route: '/services' },
  { label: 'الأسعار', route: 'https://wx0xe0.zid.store/', external: true },
  { label: 'سابقة اعمال', route: '/portfolio' },
  { label: 'اتصل بنا', route: '/contact' },
]
</script>

<style scoped>
/* اللينك الأكتف: غامق بالكامل (اللينكات التانية أفتح) */
.nav-link--active {
  color: #163F45;
}
</style>