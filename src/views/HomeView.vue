<template>
  <div class="relative min-h-screen font-cairo">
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
        <StatsSection />        <!-- أرقامنا وإنجازاتنا -->
        <MethodologySteps />    <!-- ثلاث مراحل من التشخيص إلى الأثر -->
        <TestimonialsSection /> <!-- آراء عملائنا -->

        <!-- ===== تحت خالص: لسه هيتعمل لهم ديزاين جديد ===== -->
        <ServicesBento />       <!-- كل ما تحتاجه جمعيتك في مكان واحد -->
        <FeaturesSection />     <!-- امتثال وحوكمة / فريق استشاري / حلول رقمية / استدامة مالية -->
        <WhyAiAgents />         <!-- جاهز لتمكين منظمتك وتحقيق أثر مستدام؟ -->
      </div>
      <Footer />
    </main>
  </div>
</template>
<script setup>
import TopBar from '../components/TopBar.vue'
import Navbar from '../components/Navbar.vue'
import HeroCube from '../components/HeroCube.vue'
import FeaturesSection from '../components/FeaturesSection.vue'
import PortfolioSection from '../components/PortfolioSection.vue'
import StatsSection from '../components/StatsSection.vue'
import ServicesBento from '../components/ServicesBento.vue'
import MethodologySteps from '../components/MethodologySteps.vue'
import WhyAiAgents from '../components/WhyAiAgents.vue'
import TestimonialsSection from '../components/TestimonialsSection.vue'
import Footer from '../components/Footer.vue'

</script>
<style scoped></style>