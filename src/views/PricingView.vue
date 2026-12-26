<template>
  <div class="relative min-h-screen w-full font-cairo overflow-x-clip">
    <main>
      <Navbar />
      <sectionHeader :title="bannerTitle" :pageTitle="bannerTitle" :description="bannerDescription" />
      <PricingSection />
      <CTAStripe />
      <Footer />
    </main>
  </div>
</template>

<script setup>
import Navbar from '@/components/Navbar.vue'
import sectionHeader from '@/components/sectionHeader.vue'
import PricingSection from '@/components/PricingSection.vue'
import CTAStripe from '@/components/CTAStripe.vue'
import Footer from '@/components/Footer.vue'

const bannerTitle = 'الأسعار'
const bannerDescription = 'باقات واضحة ومرنة تناسب حجم جمعيتك واحتياجها.'
</script>
