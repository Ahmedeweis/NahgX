<!--
  وايرفريم مؤقت مكان سكشن الخدمات في الرئيسية: الهيدر الموحّد (SectionTitle) + جملة "هنا يتم عرض المشاريع" + 4 كروت
  السكشن القديم "كل ما تحتاجه جمعيتك في مكان واحد" (ServicesShowcase.vue) اتنقل زي ما هو لصفحة /trash
-->
<template>
    <!-- overflow-hidden: خطوط الديكور بتاعة الهيدر بتوصل لحافة الشاشة -->
    <section id="services" class="py-16 md:py-24 overflow-hidden" aria-labelledby="services-wf-heading">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <!-- هيدر السكشن (الهيدر الموحّد بتاع الموقع) -->
            <SectionTitle id="services-wf-heading" title="كل ما تحتاجه جمعيتك في مكان واحد" highlight="في مكان واحد" />
            <p class="mt-10 md:mt-12 text-center text-lg font-semibold text-[#777]">هنا يتم عرض المشاريع</p>
            <!-- 4 كروت -->
            <div class="mt-8 grid sm:grid-cols-2 lg:grid-cols-4 gap-5">
                <div v-for="n in 4" :key="n" class="wf-box"></div>
            </div>
        </div>
    </section>
</template>
<script setup>
import SectionTitle from './SectionTitle.vue'
</script>
<style scoped>
/* مكان المحتوى (ستايل _wireframe: حدود متقطعة رمادي) */
.wf-box {
    display: grid;
    place-items: center;
    min-height: 260px;
    padding: 24px;
    border: 1.5px dashed #bdbdbd;
    border-radius: 20px;
    background: #fafafa;
    color: #777;
    font-size: 16px;
    font-weight: 600;
    text-align: center;
}
</style>
