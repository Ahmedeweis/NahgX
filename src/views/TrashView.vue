<template>
  <!-- صفحة "سلة" مؤقتة: سكاشن اتشالت من الهوم عشان نرجع نشوفها لو احتجنا حاجة منها.
       مش متربوطة بأي لينك في الموقع — بتتفتح بس من /trash -->
  <div class="relative min-h-screen font-cairo">
    <TopBar />
    <Navbar />
    <main>
      <div class="py-6 text-center text-sm text-gray-500 bg-gray-100">
        صفحة السلة — سكاشن مشالة من الصفحة الرئيسية (للمراجعة فقط)
      </div>
      <!-- ===== تصاميم جديدة للتجربة (من _wireframe/نهج/نفذ) — كل واحد فوقه اسم الصورة اللي اتعمل منها ===== -->
      <template v-for="d in drafts" :key="d.file">
        <div class="py-3 text-center text-sm font-bold text-nahg-dark bg-nahg-aqua-4 border-y border-nahg-aqua-3">
          تصميم جديد · من صورة: نفذ/{{ d.file }}
        </div>
        <component :is="d.comp" />
      </template>

      <div class="py-3 text-center text-sm text-gray-500 bg-gray-100">سكاشن قديمة اتشالت من الرئيسية</div>
      <div class="alt-sections">
        <ServicesShowcase />    <!-- كل ما تحتاجه جمعيتك في مكان واحد (قائمة جانبية + كارت تفاصيل) — اتبدّل في الرئيسية بوايرفريم -->
        <ServicesBento />       <!-- البنتو القديم: كل ما تحتاجه جمعيتك في مكان واحد (اتبدّل بـ ServicesShowcase) -->
        <FeaturesSection />     <!-- امتثال وحوكمة / فريق استشاري / حلول رقمية / استدامة مالية -->
        <WhyAiAgents />         <!-- جاهز لتمكين منظمتك وتحقيق أثر مستدام؟ + كروت الخدمات الأربعة -->
      </div>
      <Footer />
    </main>
  </div>
</template>
<script setup>
import TopBar from '../components/TopBar.vue'
import Navbar from '../components/Navbar.vue'
import ServicesShowcase from '../components/ServicesShowcase.vue'
import ServicesBento from '../components/ServicesBento.vue'
import FeaturesSection from '../components/FeaturesSection.vue'
import WhyAiAgents from '../components/WhyAiAgents.vue'
import Footer from '../components/Footer.vue'
import SocialArcGallery from '../components/trash/SocialArcGallery.vue'
import PlatformCards from '../components/trash/PlatformCards.vue'
import PricingPlans from '../components/trash/PricingPlans.vue'
import ProgramCards from '../components/trash/ProgramCards.vue'
import WorkCoverflow from '../components/trash/WorkCoverflow.vue'

// التصاميم الجديدة بنفس ترتيب ملفات الفولدر
const drafts = [
  { file: 'التصاميم سويشال.png', comp: SocialArcGallery },
  { file: 'المنصات.png', comp: PlatformCards },
  { file: 'سعر.png', comp: PricingPlans },
  { file: 'كروت خدمات ما.png', comp: ProgramCards },
  { file: 'نفذ.png', comp: WorkCoverflow },
]
</script>
