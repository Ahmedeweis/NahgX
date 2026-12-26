<template>
  <div class="relative min-h-screen font-cairo" @click.capture="blockLinks">
    <!-- Section 1: Hero Landing -->
    <!-- الهيدر شفاف وخلفية الهيرو طالعة تحته (التوب بار ليه خلفيته #FAFBFD) -->
    <TopBar />
    <Navbar transparent />
    <main>
      <!-- الهيرو القديم: <HeroSection /> (src/components/HeroSection.vue) -->
      <HeroCube under-header />
      <!-- السكاشن هنا خلفيتها بتتبادل لون ولون أوتوماتيك (alt-sections في style.css)
           — الألوان نفسها: --section-color-1 / --section-color-2 -->
      <div class="alt-sections">
        <PortfolioSection />    <!-- 28+ جهة تصنع أثرها مع نهج -->
        <ServicesCards more-to="/services" />       <!-- كل ما تحتاجه جمعيتك في مكان واحد + كروت (منقولة من ProgramCards في /trash). الوايرفريم القديم: ServicesWireframe.vue -->
        <WorksSection />        <!-- أعمالنا تحكي قصّتنا (سلايدر المشاريع — نسخة من WorkCoverflow اللي في /trash) -->
        <PricingSection />      <!-- عقود مرنة تناسب احتياج جمعيتك (الأسعار — منقول من PricingPlans اللي في /trash) -->
        <MethodologySteps />    <!-- ثلاث مراحل من التشخيص إلى الأثر -->
        <StatsSection />        <!-- أرقامنا وإنجازاتنا (بعد المنهجية: الدليل على النتيجة، وجنب آراء العملاء) -->
        <TestimonialsSection /> <!-- آراء عملائنا -->

        <!-- FeaturesSection و WhyAiAgents اتنقلوا لصفحة /trash (src/views/TrashView.vue) -->
      </div>
      <Footer />
    </main>

    <!-- توست "الموقع تحت التطوير" — بيظهر لما حد يدوس لينك أو زرار استشارة -->
    <Teleport to="body">
      <Transition name="dev-toast">
        <div v-if="toastVisible" class="dev-toast" role="status" aria-live="polite">
          <span class="dev-toast__icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z" />
            </svg>
          </span>
          <span class="dev-toast__text">
            <strong>الموقع لا يزال تحت مرحلة التطوير</strong>
            <small>نعمل على تجهيز باقي الصفحات، ترقّبونا قريبًا</small>
          </span>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>
<script setup>
import TopBar from '../components/TopBar.vue'
import Navbar from '../components/Navbar.vue'
import HeroCube from '../components/HeroCube.vue'
import PortfolioSection from '../components/PortfolioSection.vue'
import WorksSection from '../components/WorksSection.vue'
import StatsSection from '../components/StatsSection.vue'
import ServicesCards from '../components/ServicesCards.vue'
import MethodologySteps from '../components/MethodologySteps.vue'
import PricingSection from '../components/PricingSection.vue'
import TestimonialsSection from '../components/TestimonialsSection.vue'
import Footer from '../components/Footer.vue'
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { setContactModalLocked } from '../composables/useContactModal'

// قفل مؤقت: كل لينكات الصفحة الرئيسية مش بتودّي في حتة، وزراير الاستشارة مش بتفتح المودال.
// الحاجات اللي جوه الصفحة (السلايدر، تابات الخدمات، منيو الموبايل) شغالة عادي.
// على اللوكال (npm run dev) اللينكات شغالة عادي ومفيش توست — القفل على النسخة المرفوعة (build) بس.
// عشان ترجّع كل حاجة زي ما كانت في كل مكان: خلّي LINKS_DISABLED = false
const LINKS_DISABLED = !import.meta.env.DEV

const toastVisible = ref(false)
let toastTimer = null
const showDevToast = () => {
  toastVisible.value = true
  clearTimeout(toastTimer)
  toastTimer = setTimeout(() => (toastVisible.value = false), 3000)
}

const blockLinks = (e) => {
  if (!LINKS_DISABLED) return
  if (e.target.closest('a')) {
    e.preventDefault()
    e.stopPropagation()
    showDevToast()
  }
}

onMounted(() => setContactModalLocked(LINKS_DISABLED, showDevToast))
onBeforeUnmount(() => {
  setContactModalLocked(false)
  clearTimeout(toastTimer)
})

</script>
<style scoped>
.dev-toast {
  position: fixed;
  bottom: 28px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 9999;
  display: flex;
  align-items: center;
  gap: 14px;
  width: max-content;
  max-width: calc(100vw - 32px);
  padding: 14px 22px 14px 18px;
  background: #163F45;
  color: #fff;
  border-radius: 16px;
  border-inline-start: 4px solid #79CDCF;
  box-shadow: 0 18px 40px -12px rgba(22, 63, 69, 0.55);
  direction: rtl;
  font-family: inherit;
}
.dev-toast__icon {
  display: grid;
  place-items: center;
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 12px;
  background: rgba(121, 205, 207, 0.16);
  color: #79CDCF;
}
.dev-toast__icon svg { width: 20px; height: 20px; }
.dev-toast__text { display: flex; flex-direction: column; gap: 2px; line-height: 1.5; }
.dev-toast__text strong { font-size: 15px; font-weight: 700; }
.dev-toast__text small { font-size: 13px; color: rgba(255, 255, 255, 0.72); }

.dev-toast-enter-active,
.dev-toast-leave-active { transition: opacity 0.3s ease, transform 0.3s ease; }
.dev-toast-enter-from,
.dev-toast-leave-to { opacity: 0; transform: translate(-50%, 16px); }
</style>