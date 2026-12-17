<!--
  "الأكثر طلبًا — استكشف أبرز برامجنا": كروت بصورة طويلة + عنوان + المكان + التقييم والسعر
  (من التصميم: _wireframe/نهج/نفذ/كروت خدمات ما.png)

  - الكارت المختار (أول واحد، وبعدين اللي عليه الماوس) عليه إطار ملوّن وظل
  - البرامج والأسعار والتقييمات مؤقتة (للعرض بس)
  - الصور مؤقتة: src/assets/imgs/trash/card-*.webp
-->
<template>
    <section class="py-16 md:py-24 bg-white" aria-labelledby="programs-heading">
        <div class="max-w-6xl mx-auto px-4 sm:px-6">
            <p class="pg-eyebrow">الأكثر طلبًا</p>
            <h2 id="programs-heading" class="pg-title">استكشف أبرز برامجنا</h2>

            <div class="pg-grid">
                <router-link v-for="(p, i) in programs" :key="p.title" to="/services" class="pg-card"
                    :class="{ 'pg-card--active': i === active }" @mouseenter="active = i" @focus="active = i">
                    <div class="pg-card__media">
                        <img :src="p.img" alt="" loading="lazy" />
                    </div>

                    <h3 class="pg-card__title">{{ p.title }}</h3>

                    <p class="pg-card__place">
                        <!-- دبوس المكان -->
                        <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
                            <path fill="currentColor"
                                d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z" />
                        </svg>
                        {{ p.place }}
                    </p>

                    <div class="pg-card__meta">
                        <span class="pg-card__rating">
                            <svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true">
                                <path fill="#F5A623"
                                    d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z" />
                            </svg>
                            <bdi dir="ltr">{{ p.rating }}</bdi> {{ p.ratingLabel }}
                        </span>
                        <span class="pg-card__price"><bdi dir="ltr">{{ p.price }}</bdi> ر.س</span>
                    </div>
                </router-link>
            </div>
        </div>
    </section>
</template>

<script setup>
import { ref } from 'vue'

const files = import.meta.glob('@/assets/imgs/trash/card-*.webp', { eager: true, import: 'default' })
const img = (n) => files[Object.keys(files).find((k) => k.endsWith(`card-${n}.webp`))]

const programs = [
    { img: img(6), title: 'ورشة بناء الخطة الاستراتيجية للجمعيات', place: 'الرياض', rating: '5.0', ratingLabel: 'ممتاز', price: '1,270' },
    { img: img(1), title: 'برنامج تأهيل المتطوعين وإدارة الفرق', place: 'جدة', rating: '4.5', ratingLabel: 'جيد جدًا', price: '1,350' },
    { img: img(4), title: 'دورة إعداد تقارير الأثر للمانحين', place: 'عن بُعد', rating: '4.0', ratingLabel: 'جيد', price: '780' },
    { img: img(3), title: 'ورشة الحوكمة واللوائح التنظيمية', place: 'الدمام', rating: '4.8', ratingLabel: 'ممتاز', price: '950' },
    { img: img(5), title: 'لقاء تمكين القيادات في القطاع غير الربحي', place: 'المدينة المنورة', rating: '4.6', ratingLabel: 'ممتاز', price: '1,100' },
    { img: img(2), title: 'برنامج إدارة حملات التبرع والتوزيع', place: 'مكة المكرمة', rating: '4.7', ratingLabel: 'ممتاز', price: '890' },
]

const active = ref(0)
</script>

<style scoped>
.pg-eyebrow {
    font-size: 17px;
    font-weight: 700;
    color: #2B8285; /* نسخة أغمق من اللون الفاتح عشان الكلام الصغير يتقري */
}

.pg-title {
    margin-top: 6px;
    font-size: clamp(26px, 3vw, 34px);
    font-weight: 600;
    color: #163F45;
}

.pg-grid {
    margin-top: 34px;
    display: grid;
    gap: 14px;
    grid-template-columns: repeat(3, 1fr);
}

@media (max-width: 1023px) {
    .pg-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 639px) {
    .pg-grid {
        grid-template-columns: 1fr;
    }
}

/* الكارت: فيه padding عشان الإطار الملوّن يبقى حوالين الصورة والكلام */
.pg-card {
    display: flex;
    flex-direction: column;
    padding: 18px 18px 20px;
    border-radius: 22px;
    border: 3px solid transparent;
    background: #fff;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.pg-card--active {
    border-color: #79CDCF;
    box-shadow: 0 24px 50px -24px rgba(22, 63, 69, 0.35);
}

.pg-card:focus-visible {
    outline: none;
}

.pg-card__media {
    aspect-ratio: 350 / 450;
    border-radius: 18px;
    overflow: hidden;
    background: #DDF1F2;
}

.pg-card__media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.pg-card__title {
    margin-top: 18px;
    font-size: 21px;
    font-weight: 600;
    line-height: 1.55;
    color: #163F45;
    min-height: 3.1em;
}

.pg-card__place {
    margin-top: 10px;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 18px;
    color: #2B8285;
}

.pg-card__place svg {
    color: #79CDCF;
}

.pg-card__meta {
    margin-top: 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
}

.pg-card__rating {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 15px;
    color: #222;
}

.pg-card__price {
    font-size: 21px;
    font-weight: 700;
    color: #2B8285;
}
</style>
