<!--
  سابقة الأعمال: كروت بشكل "كروت المنصات" (من _wireframe/نهج/نفذ/المنصات.png)
  صورة فوق + شارة + عنوان + وصف + زرار "المزيد..."
  - المواقع والمنصات: حقيقية (بيانات وصور من مشروع Nahg_System) — بتفتح الموقع الفعلي في تاب جديد
-->
<template>
    <div class="min-h-screen bg-white font-cairo text-gray-900" dir="rtl">
        <Navbar />
        <sectionHeader :title="bannerTitle" :pageTitle="bannerTitle" :description="bannerDescription" />

        <!-- المواقع -->
        <section class="py-16 md:py-20 overflow-hidden" aria-labelledby="sites-heading">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <SectionTitle id="sites-heading" title="مواقع نفّذناها" />
                <div class="mt-12 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 lg:gap-8">
                    <article v-for="w in websites" :key="w.id" class="pf-card">
                        <a :href="w.url" target="_blank" rel="noopener noreferrer" class="pf-card__media"
                            :aria-label="`زيارة ${w.name}`">
                            <img :src="w.image" :alt="w.name" loading="lazy" />
                        </a>
                        <div class="pf-card__body">
                            <img :src="w.logo" :alt="`شعار ${w.name}`" class="pf-logo" loading="lazy" />
                            <h3 class="pf-title">{{ w.name }}</h3>
                            <p class="pf-desc">{{ w.description }}</p>
                            <a :href="w.url" target="_blank" rel="noopener noreferrer" class="pf-btn">زيارة الموقع</a>
                        </div>
                    </article>
                </div>
            </div>
        </section>

        <!-- المنصات -->
        <section class="py-16 md:py-20 bg-nahg-aqua-5 overflow-hidden" aria-labelledby="platforms-heading">
            <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <SectionTitle id="platforms-heading" title="منصات وأنظمة" />
                <div class="mt-12 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 lg:gap-8">
                    <article v-for="pl in platforms" :key="pl.id" class="pf-card">
                        <a :href="pl.url" target="_blank" rel="noopener noreferrer" class="pf-card__media"
                            :aria-label="`فتح ${pl.name}`">
                            <img :src="pl.image" :alt="pl.name" loading="lazy" />
                        </a>
                        <div class="pf-card__body">
                            <img :src="pl.logo" :alt="`شعار ${pl.name}`" class="pf-logo" loading="lazy" />
                            <h3 class="pf-title">{{ pl.name }}</h3>
                            <p class="pf-desc">{{ pl.description }}</p>
                            <a :href="pl.url" target="_blank" rel="noopener noreferrer" class="pf-btn">المزيد...</a>
                        </div>
                    </article>
                </div>
            </div>
        </section>

        <CTAStripe />
        <Footer />
    </div>
</template>

<script setup>
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import sectionHeader from '@/components/sectionHeader.vue'
import SectionTitle from '@/components/SectionTitle.vue'
import CTAStripe from '@/components/CTAStripe.vue'
import imgRekaz from '@/assets/imgs/portfolio/real/rekaz.webp'
import imgMidad from '@/assets/imgs/portfolio/real/midad.webp'
import imgFares from '@/assets/imgs/portfolio/real/fares.webp'
import imgRuqi from '@/assets/imgs/portfolio/real/ruqi.webp'
import imgSharah from '@/assets/imgs/portfolio/real/sharah.webp'
import imgManager from '@/assets/imgs/portfolio/real/manager.webp'
import logoNahg from '@/assets/imgs/portfolio/logos/nahg.webp'
import imgNaama from '@/assets/imgs/portfolio/real/nemaa.webp'
import imgKafaa from '@/assets/imgs/portfolio/real/kafaa.webp'
import imgKafaaAdmin from '@/assets/imgs/portfolio/real/kafaadash.webp'
import imgTask from '@/assets/imgs/portfolio/real/task.webp'
import logoRekaz from '@/assets/imgs/portfolio/logos/rekaz.webp'
import logoFares from '@/assets/imgs/portfolio/logos/fares.webp'
import logoRuqi from '@/assets/imgs/portfolio/logos/ruqi.webp'
import logoSharah from '@/assets/imgs/portfolio/logos/sharah.webp'
import logoNaama from '@/assets/imgs/portfolio/logos/naama.webp'
import logoMidad from '@/assets/imgs/portfolio/logos/midad.webp'

const bannerTitle = 'سابقة الأعمال'
const bannerDescription = 'مواقع ومنصات حقيقية نفّذناها مع جمعيات ومؤسسات القطاع الثالث.'

// البيانات والصور من مشروع Nahg_System (دليل مواقع ومنصات الشركة)
const websites = [
    { id: 'rekaze', name: 'جمعية ركاز', description: 'مبادرات تنموية وتأهيل مجتمعي مستدام لخدمة وتمكين المستفيدين.', url: 'https://rekaze.org.sa', image: imgRekaz, logo: logoRekaz },
    { id: 'midad', name: 'جمعية مداد', description: 'منظومة إثرائية لنشر المعرفة ودعم البرامج الثقافية والتعليمية للمجتمع.', url: 'https://midad.org.sa', image: imgMidad, logo: logoMidad },
    { id: 'alfaris', name: 'جمعية الفارس', description: 'برامج دعم وتمكين للشباب ورعاية المبادرات النوعية الرائدة.', url: 'https://alfaris.org.sa', image: imgFares, logo: logoFares },
    { id: 'ruqi', name: 'جمعية رُقي', description: 'موقع الجمعية مع لوحة تحكم لإدارة المحتوى وعرض برامجها ومبادراتها.', url: 'https://rhc.org.sa', image: imgRuqi, logo: logoRuqi },
    { id: 'sharah', name: 'مؤسسة شارة الوقفية', description: 'الموقع الرسمي لمؤسسة شارة الوقفية مع لوحة تحكم كاملة لإدارة المحتوى.', url: 'https://sharah.org.sa', image: imgSharah, logo: logoSharah },
    { id: 'naama', name: 'جمعية نماء', description: 'منظومة رقمية لوجستية لحفظ النعمة وتوزيع الفائض الغذائي بكفاءة وموثوقية.', url: 'https://naama.org.sa', image: imgNaama, logo: logoNaama },
]

const platforms = [
    { id: 'kafaa', name: 'منصة كفاءة', description: 'منصة خدمات رقمية لتقديم الخدمات للمستفيدين وإدارتها بكفاءة.', url: 'https://kafaa.naama.org.sa', image: imgKafaa, logo: logoNaama },
    { id: 'manager', name: 'منظومة نهج', description: 'عرض ومتابعة جميع مواقع وأنظمة الشركة وحالتها من مكان واحد.', url: 'https://dashboard.nahg.com.sa', image: imgManager, logo: logoNahg },
    { id: 'midad-tasks', name: 'نظام مداد لإدارة المهام', description: 'توزيع مهام فرق العمل ومتابعة تنفيذها وقياس الإنجاز.', url: 'https://system.midad.org.sa', image: imgTask, logo: logoMidad },
]
</script>

<style scoped>
.pf-logo {
    height: 56px;
    width: auto;
    max-width: 200px;
    object-fit: contain;
    object-position: right center;
    align-self: flex-start;
    margin-bottom: 4px;
}

.pf-card {
    display: flex;
    flex-direction: column;
    padding: 12px;
    border-radius: 24px;
    background: #fafafa;
    border: 1px solid #e7ebeb;
    box-shadow: 0 18px 40px -26px rgba(22, 63, 69, 0.35);
    transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
}

.pf-card:hover {
    transform: translateY(-6px);
    border-color: #79cdcf;
    box-shadow: 0 28px 50px -26px rgba(22, 63, 69, 0.5);
}

.pf-card__media {
    display: block;
    aspect-ratio: 16 / 10;
    border-radius: 16px;
    overflow: hidden;
    background: #ddf1f2;
}

.pf-card__media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.pf-card:hover .pf-card__media img {
    transform: scale(1.05);
}

.pf-card__body {
    display: flex;
    flex-direction: column;
    flex: 1;
    align-items: flex-start;
    padding: 18px 10px 10px;
}

.pf-tag {
    padding: 3px 12px;
    border-radius: 999px;
    background: #ddf1f2;
    color: #163f45;
    font-size: 12.5px;
    font-weight: 700;
}

.pf-title {
    margin-top: 12px;
    font-size: 20px;
    font-weight: 800;
    line-height: 1.45;
    color: #163f45;
}

.pf-desc {
    margin: 8px 0 20px;
    font-size: 15px;
    line-height: 1.8;
    color: #517074;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

/* زرار "المزيد..." زي المرجع: غامق بحواف مدورة خفيف */
.pf-btn {
    margin-top: auto;
    padding: 10px 26px;
    border-radius: 10px;
    background: #163f45;
    color: #fff;
    font-size: 16px;
    font-weight: 700;
    cursor: pointer;
    border: 2px solid #163f45;
    transition: background 0.2s ease, color 0.2s ease;
}

.pf-btn:hover {
    background: #fff;
    color: #163f45;
}

@media (prefers-reduced-motion: reduce) {

    .pf-card,
    .pf-card__media img {
        transition: none;
    }
}
</style>
