<template>
  <div class="relative min-h-screen font-cairo">
    <!-- Section 1: Hero Landing -->
    <!-- الهيدر شفاف وخلفية الهيرو طالعة تحته (التوب بار ليه خلفيته #FAFBFD) -->
    <TopBar />
    <Navbar transparent />
    <main>
      <!-- الهيرو القديم: <HeroSection /> (src/components/HeroSection.vue) -->
      <HeroCube under-header />
      <PortfolioSection />
      <StatsSection />
      <MethodologySteps />
      <TestimonialsSection />
      <!-- الخدمات + المميزات + "جاهز لتمكين منظمتك" اتنقلوا هنا بعد آراء العملاء -->
      <ServicesBento />
      <FeaturesSection />
      <WhyAiAgents />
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