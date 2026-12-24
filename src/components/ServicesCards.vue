<!--
  سكشن الخدمات في الرئيسية: الهيدر الموحّد "كل ما تحتاجه جمعيتك في مكان واحد" + 4 كروت خدمات
  تصميم الكروت منقول من src/components/trash/ProgramCards.vue ("الأكثر طلبًا — استكشف أبرز برامجنا")
  (الوايرفريم اللي كان هنا: ServicesWireframe.vue)

  - كل كارت: صورة طويلة + اسم الخدمة + نقط (علامات صح) باللي بيدخل فيها + تحت: النجوم يمين والسعر (ر.س) شمال
  - 3 كروت في الصف، والصف الأخير بيبدأ من اليمين
  - ⚠️ الأسعار والتقييمات مؤقتة — محتاجة الأرقام الحقيقية
  - كل الكروت عليها إطار ملوّن وظل ثابتين؛ الهوفر: الكارت بيطلع لفوق والإطار يغمق والصورة تكبر سنة
  - البيانات: src/data/services.js — والكارت بيودّي على صفحة الخدمة /services/:slug (ServiceDetails.vue)
  - الصور من غير وشوش (قاعدة صور الموقع): src/assets/imgs/trash/arc-*.webp
-->
<template>
    <!-- overflow-hidden: خطوط الديكور بتاعة الهيدر بتوصل لحافة الشاشة -->
    <section id="services" class="py-16 md:py-24 overflow-hidden" aria-labelledby="services-heading">
        <div class="max-w-6xl mx-auto px-4 sm:px-6">
            <SectionTitle id="services-heading" title="كل ما تحتاجه جمعيتك في مكان واحد" />

            <div class="pg-grid">
                <router-link v-for="s in services" :key="s.slug" :to="`/services/${s.slug}`" class="pg-card">
                    <div class="pg-card__media">
                        <img :src="s.img" alt="" loading="lazy" />
                    </div>

                    <h3 class="pg-card__title">{{ s.title }}</h3>

                    <ul class="pg-card__points">
                        <li v-for="p in s.points" :key="p.title">
                            <!-- علامة صح خارجة من دايرة مفتوحة (outline) -->
                            <svg class="pg-check" viewBox="0 0 24 24" width="21" height="21" fill="none"
                                stroke="currentColor" stroke-width="2.2" stroke-linecap="round"
                                stroke-linejoin="round" aria-hidden="true">
                                <path d="M21.8 10A10 10 0 1 1 17 3.34" />
                                <path d="m8.5 11 3.5 3.5L22 4.5" />
                            </svg>
                            {{ p.title }}
                        </li>
                    </ul>

                    <!-- النجوم يمين والسعر شمال -->
                    <div class="pg-card__meta">
                        <!-- الرقم ← نجمة ← التقدير (ممتاز / جيد جدًا / جيد) -->
                        <span class="pg-card__rating">
                            <bdi dir="ltr">{{ s.rating.toFixed(1) }}</bdi>
                            <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
                                <path fill="#F5A623"
                                    d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z" />
                            </svg>
                            <span class="pg-card__grade">{{ gradeOf(s.rating) }}</span>
                        </span>
                        <span class="pg-card__price">
                            <small>يبدأ من</small>
                            <bdi dir="ltr">{{ s.price }}</bdi> ر.س
                        </span>
                    </div>
                </router-link>
            </div>
        </div>
    </section>
</template>

<script setup>
import SectionTitle from './SectionTitle.vue'
import { services, gradeOf } from '@/data/services'
</script>

<style scoped>
/* 3 في الصف، والصف الأخير بيبدأ من اليمين (أول السطر في RTL) */
.pg-grid {
    --gap: 32px;
    --cols: 3;
    margin-top: 48px;
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-start;
    gap: var(--gap);
}

.pg-grid > * {
    width: calc((100% - (var(--cols) - 1) * var(--gap)) / var(--cols));
}

@media (max-width: 1023px) {
    .pg-grid {
        --cols: 2;
    }
}

@media (max-width: 639px) {
    .pg-grid {
        --cols: 1;
    }
}

/* الكارت: فيه padding عشان الإطار الملوّن يبقى حوالين الصورة والكلام */
.pg-card {
    display: flex;
    flex-direction: column;
    padding: 16px 16px 22px;
    border-radius: 22px;
    /* الإطار والظل ثابتين على كل الكروت */
    border: 3px solid #79CDCF;
    background: #fff;
    box-shadow: 0 24px 50px -24px rgba(22, 63, 69, 0.35);
    transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
}

/* الهوفر: الكارت بيطلع لفوق، الإطار بيغمق للون اللوجو، والظل بيكبر */
.pg-card:hover,
.pg-card:focus-visible {
    transform: translateY(-8px);
    border-color: #163F45;
    box-shadow: 0 32px 60px -24px rgba(22, 63, 69, 0.5);
}

.pg-card:focus-visible {
    outline: none;
}

.pg-card__media {
    aspect-ratio: 350 / 380;
    border-radius: 18px;
    overflow: hidden;
    background: #DDF1F2;
}

.pg-card__media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

/* والصورة بتكبر سنة جوه الإطار */
.pg-card:hover .pg-card__media img,
.pg-card:focus-visible .pg-card__media img {
    transform: scale(1.06);
}

.pg-card__title {
    margin-top: 18px;
    font-size: 22px;
    font-weight: 700;
    line-height: 1.4;
    color: #163F45;
}

/* النقط: علامات صح */
.pg-card__points {
    margin-top: 12px;
    display: grid;
    gap: 8px;
}

.pg-card__points li {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    font-size: 15.5px;
    line-height: 1.6;
    color: #517074;
}

/* علامة الصح */
.pg-check {
    flex-shrink: 0;
    margin-top: 0.15em;
    color: #163F45;
}

/* النجوم يمين والسعر شمال */
.pg-card__meta {
    margin-top: auto;
    padding-top: 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
}

.pg-card__points {
    margin-bottom: 4px;
}

.pg-card__rating {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 15px;
    font-weight: 700;
    color: #163F45;
}

.pg-card__grade {
    font-weight: 500;
    color: #517074;
}

.pg-card__price {
    display: inline-flex;
    align-items: baseline;
    gap: 5px;
    font-size: 22px;
    font-weight: 800;
    color: #163F45;
}

.pg-card__price small {
    font-size: 13px;
    font-weight: 500;
    color: #899EA0;
}

@media (prefers-reduced-motion: reduce) {
    .pg-card,
    .pg-card__media img {
        transition: none;
    }

    .pg-card:hover,
    .pg-card:focus-visible,
    .pg-card:hover .pg-card__media img,
    .pg-card:focus-visible .pg-card__media img {
        transform: none;
    }
}
</style>
