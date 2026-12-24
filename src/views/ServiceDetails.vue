<!--
  صفحة تفاصيل الخدمة — /services/:slug
  البيانات من src/data/services.js (كروت "كل ما تحتاجه جمعيتك في مكان واحد" بتودّي هنا)

  الترتيب: الهيرو (العنوان + الوصف + التقييم والسعر + اطلب الخدمة + الصورة) ← الخدمة بتشمل إيه ← إزاي بنشتغل
           ← من أعمالنا (لو فيه مشاريع مربوطة) ← خدمات تانية ← اطلب الخدمة
-->
<template>
    <div class="min-h-screen bg-white font-cairo text-[#0B2428]" dir="rtl">
        <TopBar />
        <Navbar />

        <main v-if="service">
            <!-- ===== الهيرو ===== -->
            <section class="sd-hero" aria-labelledby="service-title">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid lg:grid-cols-2 gap-10 lg:gap-16 items-center">
                    <div>
                        <nav class="sd-crumbs" aria-label="مسار التنقل">
                            <router-link to="/">الرئيسية</router-link>
                            <span aria-hidden="true">/</span>
                            <router-link to="/services">الخدمات</router-link>
                            <span aria-hidden="true">/</span>
                            <span aria-current="page">{{ service.title }}</span>
                        </nav>

                        <h1 id="service-title" class="sd-title">{{ service.title }}</h1>
                        <p class="sd-lead">{{ service.summary }}</p>

                        <!-- التقييم والسعر -->
                        <div class="sd-meta">
                            <span class="sd-rating">
                                <bdi dir="ltr">{{ service.rating.toFixed(1) }}</bdi>
                                <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
                                    <path fill="#F5A623"
                                        d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z" />
                                </svg>
                                <span class="sd-grade">{{ gradeOf(service.rating) }}</span>
                            </span>
                            <span class="sd-sep" aria-hidden="true"></span>
                            <span class="sd-price">
                                <small>يبدأ من</small>
                                <bdi dir="ltr">{{ service.price }}</bdi> ر.س
                            </span>
                        </div>

                        <div class="mt-9 flex flex-wrap gap-4">
                            <CtaPill dark @click="openConsultation">اطلب الخدمة</CtaPill>
                            <CtaPill to="/portfolio">شوف أعمالنا</CtaPill>
                        </div>
                    </div>

                    <div class="sd-cover">
                        <img :src="service.img" alt="" />
                    </div>
                </div>
            </section>

            <!-- ===== الخدمة بتشمل إيه ===== -->
            <section class="py-16 md:py-24" aria-labelledby="includes-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <h2 id="includes-heading" class="sd-h2">الخدمة بتشمل إيه</h2>

                    <ul class="mt-10 grid gap-5 md:grid-cols-2">
                        <li v-for="p in service.points" :key="p.title" class="sd-inc">
                            <svg class="sd-check" viewBox="0 0 24 24" width="28" height="28" fill="none"
                                stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
                                aria-hidden="true">
                                <path d="M21.8 10A10 10 0 1 1 17 3.34" />
                                <path d="m8.5 11 3.5 3.5L22 4.5" />
                            </svg>
                            <div>
                                <h3 class="sd-inc__title">{{ p.title }}</h3>
                                <p v-if="p.text" class="sd-inc__text">{{ p.text }}</p>
                            </div>
                        </li>
                    </ul>
                </div>
            </section>

            <!-- ===== إزاي بنشتغل ===== -->
            <section class="py-16 md:py-24 bg-[#F4F8F8]" aria-labelledby="how-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <h2 id="how-heading" class="sd-h2">إزاي بنشتغل</h2>

                    <ol class="sd-steps">
                        <li v-for="(s, i) in serviceSteps" :key="s.title" class="sd-step">
                            <span class="sd-step__num">{{ i + 1 }}</span>
                            <h3 class="sd-step__title">{{ s.title }}</h3>
                            <p class="sd-step__text">{{ s.text }}</p>
                        </li>
                    </ol>
                </div>
            </section>

            <!-- ===== من أعمالنا ===== -->
            <section v-if="related.length" class="py-16 md:py-24" aria-labelledby="related-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <h2 id="related-heading" class="sd-h2">من أعمالنا في {{ service.title }}</h2>

                    <div class="mt-10 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
                        <router-link v-for="p in related" :key="p.slug" :to="`/portfolio/${p.slug}`" class="sd-work">
                            <div class="sd-work__media">
                                <LogoCover v-if="p.logo" compact class="relative h-full w-full" :logo="p.image"
                                    :alt="`شعار ${p.client}`" />
                                <img v-else :src="p.image" alt="" loading="lazy" />
                            </div>
                            <div class="p-6">
                                <h3 class="sd-work__title">{{ p.title }}</h3>
                                <span class="sd-work__more">تفاصيل المشروع <span aria-hidden="true">←</span></span>
                            </div>
                        </router-link>
                    </div>
                </div>
            </section>

            <!-- ===== خدمات تانية ===== -->
            <section class="py-16 md:py-24" :class="{ 'pt-0 md:pt-0': related.length }" aria-labelledby="more-heading">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <h2 id="more-heading" class="sd-h2">خدمات تانية</h2>

                    <div class="mt-10 grid gap-5 md:grid-cols-3">
                        <router-link v-for="o in others" :key="o.slug" :to="`/services/${o.slug}`" class="sd-other">
                            <img :src="o.img" alt="" loading="lazy" />
                            <span class="sd-other__title">{{ o.title }}</span>
                            <span class="sd-other__price">يبدأ من <bdi dir="ltr">{{ o.price }}</bdi> ر.س</span>
                        </router-link>
                    </div>
                </div>
            </section>

            <!-- ===== اطلب الخدمة ===== -->
            <section class="pb-20 md:pb-28">
                <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div class="sd-cta">
                        <h2 class="sd-cta__title">جاهز نبدأ {{ service.title }} لجمعيتك؟</h2>
                        <p class="sd-cta__text">احكِ لنا احتياجك، ونرجع لك بعرض واضح.</p>
                        <div class="mt-8">
                            <CtaPill @click="openConsultation">اطلب الخدمة</CtaPill>
                        </div>
                    </div>
                </div>
            </section>
        </main>

        <!-- لو اللينك غلط -->
        <main v-else class="py-32 text-center px-4">
            <h1 class="sd-h2">الخدمة غير موجودة</h1>
            <p class="mt-4 text-[#517074]">ممكن يكون اللينك اتغيّر.</p>
            <div class="mt-8">
                <CtaPill dark to="/services">شوف كل الخدمات</CtaPill>
            </div>
        </main>

        <Footer />
    </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import TopBar from '@/components/TopBar.vue'
import Navbar from '@/components/Navbar.vue'
import Footer from '@/components/Footer.vue'
import CtaPill from '@/components/CtaPill.vue'
import LogoCover from '@/components/LogoCover.vue'
import { useContactModal } from '@/composables/useContactModal'
import { services, serviceSteps, gradeOf } from '@/data/services'
import { findProject } from '@/data/projects'

const route = useRoute()
const { open: openConsultation } = useContactModal()

const service = computed(() => services.find((s) => s.slug === route.params.slug))
const related = computed(() => (service.value?.projects || []).map(findProject).filter(Boolean))
const others = computed(() => services.filter((s) => s.slug !== route.params.slug).slice(0, 3))
</script>

<style scoped>
/* ===== الهيرو ===== */
.sd-hero {
    padding: 48px 0 64px;
    background: linear-gradient(180deg, #EEF7F7 0%, #fff 100%);
}

@media (min-width: 1024px) {
    .sd-hero {
        padding: 72px 0 96px;
    }
}

.sd-crumbs {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    font-size: 13px;
    color: #517074;
}

.sd-crumbs a:hover {
    color: #163F45;
}

.sd-crumbs [aria-current] {
    color: #163F45;
    font-weight: 700;
}

.sd-title {
    margin-top: 24px;
    font-size: clamp(34px, 4.6vw, 58px);
    font-weight: 800;
    line-height: 1.2;
    color: #163F45;
}

.sd-lead {
    margin-top: 18px;
    max-width: 560px;
    font-size: 18px;
    line-height: 1.9;
    color: #517074;
}

.sd-meta {
    margin-top: 28px;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 20px;
}

.sd-rating {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 17px;
    font-weight: 700;
    color: #163F45;
}

.sd-grade {
    font-weight: 500;
    color: #517074;
}

.sd-sep {
    width: 1px;
    height: 28px;
    background: #C6CFD1;
}

.sd-price {
    display: inline-flex;
    align-items: baseline;
    gap: 6px;
    font-size: 28px;
    font-weight: 800;
    color: #163F45;
}

.sd-price small {
    font-size: 14px;
    font-weight: 500;
    color: #899EA0;
}

.sd-cover {
    border-radius: 28px;
    overflow: hidden;
    aspect-ratio: 4 / 3.4;
    background: #DDF1F2;
    box-shadow: 0 30px 60px -30px rgba(22, 63, 69, 0.45);
}

.sd-cover img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

/* ===== عناوين السكاشن ===== */
.sd-h2 {
    font-size: clamp(28px, 3.4vw, 42px);
    font-weight: 800;
    line-height: 1.25;
    color: #163F45;
}

/* ===== الخدمة بتشمل إيه ===== */
.sd-inc {
    display: flex;
    gap: 16px;
    padding: 26px 28px;
    border-radius: 20px;
    border: 1px solid #DDE7E8;
    background: #fff;
}

.sd-check {
    flex-shrink: 0;
    color: #163F45;
}

.sd-inc__title {
    font-size: 19px;
    font-weight: 800;
    color: #163F45;
}

.sd-inc__text {
    margin-top: 6px;
    line-height: 1.8;
    color: #517074;
}

/* ===== إزاي بنشتغل ===== */
.sd-steps {
    margin-top: 40px;
    display: grid;
    gap: 20px;
}

@media (min-width: 768px) {
    .sd-steps {
        grid-template-columns: repeat(4, 1fr);
    }
}

.sd-step {
    position: relative;
}

/* خط بيوصّل بين الخطوات */
@media (min-width: 768px) {
    .sd-step:not(:last-child)::after {
        content: '';
        position: absolute;
        top: 24px;
        right: 64px;
        left: -4px;
        border-top: 2px dashed #A9D9DA;
    }
}

.sd-step__num {
    display: inline-grid;
    place-items: center;
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: #163F45;
    color: #fff;
    font-weight: 800;
    font-size: 18px;
}

.sd-step__title {
    margin-top: 18px;
    font-size: 19px;
    font-weight: 800;
    color: #163F45;
}

.sd-step__text {
    margin-top: 6px;
    line-height: 1.8;
    color: #517074;
}

/* ===== من أعمالنا ===== */
.sd-work {
    display: flex;
    flex-direction: column;
    border-radius: 22px;
    overflow: hidden;
    border: 1px solid #DDE7E8;
    background: #fff;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.sd-work:hover {
    border-color: #79CDCF;
    box-shadow: 0 24px 50px -28px rgba(22, 63, 69, 0.4);
}

.sd-work__media {
    aspect-ratio: 16 / 10;
    overflow: hidden; /* من غيرها الصورة الطويلة بتمدّ الكارت */
    background: #DDF1F2;
}

.sd-work__media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.sd-work__title {
    font-size: 18px;
    font-weight: 800;
    line-height: 1.5;
    color: #163F45;
}

.sd-work__more {
    display: inline-flex;
    gap: 6px;
    margin-top: 12px;
    font-weight: 700;
    color: #163F45;
    border-bottom: 2px solid #79CDCF;
}

/* ===== خدمات تانية ===== */
.sd-other {
    display: flex;
    flex-direction: column;
    padding: 14px 14px 20px;
    border-radius: 22px;
    border: 3px solid transparent;
    background: #F4F8F8;
    transition: border-color 0.2s ease;
}

.sd-other:hover {
    border-color: #79CDCF;
}

.sd-other img {
    aspect-ratio: 16 / 10;
    width: 100%;
    border-radius: 16px;
    object-fit: cover;
}

.sd-other__title {
    margin-top: 16px;
    font-size: 19px;
    font-weight: 800;
    color: #163F45;
}

.sd-other__price {
    margin-top: 4px;
    color: #517074;
}

/* ===== اطلب الخدمة ===== */
.sd-cta {
    padding: 56px 28px;
    border-radius: 28px;
    background: #163F45;
    text-align: center;
}

.sd-cta__title {
    font-size: clamp(24px, 3vw, 36px);
    font-weight: 800;
    color: #fff;
}

.sd-cta__text {
    margin-top: 10px;
    color: rgba(255, 255, 255, 0.75);
}

@media (prefers-reduced-motion: reduce) {

    .sd-work,
    .sd-other {
        transition: none;
    }
}
</style>
