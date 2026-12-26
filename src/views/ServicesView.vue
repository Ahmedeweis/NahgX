<template>
  <div class="relative min-h-screen w-full font-cairo overflow-x-clip">
    <main>
      <Navbar />
      <sectionHeader :title="bannerTitle" :pageTitle="bannerTitle" :description="bannerDescription" />
      <!-- كل الخدمات بنفس كروت الرئيسية (كاتيجوريز تحت بعض) -->
      <ServicesCards :limit="0" :show-title="false" />
      <CTAStripe />
      <Footer />
    </main>
  </div>
</template>

<script setup>
import Navbar from '@/components/Navbar.vue'
import sectionHeader from '@/components/sectionHeader.vue'
import ServicesCards from '@/components/ServicesCards.vue'
import CTAStripe from '@/components/CTAStripe.vue'
import Footer from '@/components/Footer.vue'

const bannerTitle = 'خدماتنا'
const bannerDescription = 'خدمات متكاملة تغطي احتياج جمعيتك من الهوية والتحول الرقمي لحد الحوكمة والتخطيط الاستراتيجي.'
</script>
