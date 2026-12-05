<template>
  <div class="relative min-h-screen font-cairo">
    <!-- Section 1: Hero Landing -->
    <TopBar />
    <Navbar />
    <main>
      <HeroSection />
      <ServicesBento />
      <FeaturesSection />
      <WhyAiAgents />
      <PortfolioSection />
      <StatsSection />
      <MethodologySteps />
      <TestimonialsSection />
      <Footer />
    </main>
  </div>
</template>
<script setup>
import TopBar from '../components/TopBar.vue'
import Navbar from '../components/Navbar.vue'
import HeroSection from '../components/HeroSection.vue'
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