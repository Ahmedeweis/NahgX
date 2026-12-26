<template>
    <div class="relative min-h-screen w-full font-cairo overflow-x-clip">
        <main>
            <!-- Section 1: Hero Landing -->
            <Navbar />
            <sectionHeader :title="bannerTitle" :pageTitle="bannerPageTitle" :description="bannerDescription" />
            <AboutSupport />
            <StatsSection />
            <Footer />
        </main>
    </div>
</template>
<script setup>
import Navbar from '@/components/Navbar.vue'
import sectionHeader from '@/components/sectionHeader.vue';
import StatsSection from '@/components/StatsSection.vue'
import AboutSupport from '@/components/AboutSupport.vue'
import Footer from '@/components/Footer.vue'

const bannerTitle = "من نحن";
const bannerPageTitle = "من نحن";
const bannerDescription = "شريك متخصص في دعم القطاع الثالث: نساعد الجمعيات والمؤسسات الأهلية على بناء حوكمة قوية، وخطط استراتيجية مستدامة، وأثر مجتمعي يمكن قياسه.";

</script>
<style scoped></style>
