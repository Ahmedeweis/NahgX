<template>
    <section id="services-bento" class="py-16 md:py-24 bg-white overflow-hidden" aria-labelledby="services-bento-heading">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">

            <!-- العنوان (الهيدر الموحّد) -->
            <SectionTitle
                id="services-bento-heading"
                title="كل ما تحتاجه جمعيتك في مكان واحد"
                highlight="في مكان واحد"
            />

            <!-- البنتو -->
            <div class="bento mt-10 md:mt-14">

                <!-- A: الكارت الكبير -->
                <article class="card bento__a">
                    <span class="icon" v-html="icons.strategy"></span>
                    <h3 class="card__title">التخطيط الاستراتيجي والتشغيلي</h3>
                    <p class="card__desc">
                        نبني لجمعيتك خطة واضحة تبدأ من الرؤية وتنتهي بمؤشرات أداء قابلة للقياس،
                        وخطة تشغيلية تحوّل الأهداف إلى مبادرات ومهام يومية.
                    </p>

                    <!-- شكل توضيحي: مراحل الخطة -->
                    <div class="plan" aria-hidden="true">
                        <div v-for="(step, i) in planSteps" :key="step" class="plan__row">
                            <span class="plan__dot">{{ i + 1 }}</span>
                            <span class="plan__label">{{ step }}</span>
                            <span class="plan__bar"><span :style="{ width: (100 - i * 18) + '%' }"></span></span>
                        </div>
                    </div>

                    <router-link to="/services" class="card__link">تفاصيل الخدمة <span aria-hidden="true">←</span></router-link>
                </article>

                <!-- B / C / D: الكروت الصغيرة -->
                <article v-for="s in smallCards" :key="s.key" class="card" :class="s.area">
                    <span class="icon" v-html="icons[s.icon]"></span>
                    <h3 class="card__title">{{ s.title }}</h3>
                    <p class="card__desc">{{ s.desc }}</p>
                    <router-link to="/services" class="card__link">تفاصيل الخدمة <span aria-hidden="true">←</span></router-link>
                </article>

                <!-- E: الكارت العريض الغامق -->
                <article class="card card--dark bento__e">
                    <div class="e__text">
                        <span class="icon icon--inverse" v-html="icons.digital"></span>
                        <h3 class="card__title">الحضور الرقمي والتسويق</h3>
                        <p class="card__desc">
                            هوية بصرية تعبّر عن رسالتكم، وموقع إلكتروني احترافي، وحضور مؤثر على
                            منصات التواصل، وحملات تستقطب المانحين والشركاء.
                        </p>
                        <router-link to="/services" class="card__link">تفاصيل الخدمة <span aria-hidden="true">←</span></router-link>
                    </div>
                    <ul class="chips">
                        <li v-for="c in digitalChips" :key="c">{{ c }}</li>
                    </ul>
                </article>
            </div>

            <!-- زرار كل الخدمات (نفس ستايل "اصنع أثرك") -->
            <div class="text-center">
                <router-link to="/services" class="cta-pill">كل الخدمات</router-link>
            </div>
        </div>
    </section>
</template>

<script setup>
import SectionTitle from './SectionTitle.vue'

const planSteps = ['الرؤية والرسالة', 'الأهداف الاستراتيجية', 'الخطة التشغيلية', 'مؤشرات الأداء']

const smallCards = [
    {
        key: 'governance', area: 'bento__b', icon: 'governance',
        title: 'الحوكمة واللوائح التنظيمية',
        desc: 'نصيغ السياسات واللوائح الداخلية المتوافقة مع الأنظمة واشتراطات الجهات المشرفة.',
    },
    {
        key: 'accounting', area: 'bento__c', icon: 'accounting',
        title: 'الخدمات المحاسبية',
        desc: 'مسك الدفاتر وإعداد القوائم المالية وضمان الامتثال الضريبي والزكوي.',
    },
    {
        key: 'projects', area: 'bento__d', icon: 'projects',
        title: 'تصميم المشاريع وتقارير الأثر',
        desc: 'نبني مشاريعكم التنموية ونتابع تنفيذها ونصيغ تقارير الأثر والإنجاز للمانحين.',
    },
]

const digitalChips = ['الهوية البصرية والشعار', 'المواقع الإلكترونية', 'إدارة السوشيال ميديا', 'التسويق للمانحين']

// أيقونات خطية بسيطة (نفس ستايل باقي الموقع)
const svg = (paths) =>
    `<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${paths}</svg>`

const icons = {
    strategy: svg('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/><path d="M21 3l-7.5 7.5"/><path d="M16 3h5v5"/>'),
    governance: svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>'),
    accounting: svg('<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8"/><path d="M8 10h2M12 10h2M16 10h0"/><path d="M8 14h2M12 14h2"/><path d="M8 18h2M12 18h4"/>'),
    projects: svg('<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/><path d="M15 8h4v4"/>'),
    digital: svg('<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><path d="M7 9l2 2-2 2M12 13h4"/>'),
}
</script>

<style scoped>
/* ===== البنتو ===== */
.bento {
    display: grid;
    gap: 20px;
    grid-template-columns: repeat(3, 1fr);
    grid-template-areas:
        "a a b"
        "a a c"
        "d e e";
}

.bento__a { grid-area: a; }
.bento__b { grid-area: b; }
.bento__c { grid-area: c; }
.bento__d { grid-area: d; }
.bento__e { grid-area: e; }

@media (max-width: 1023px) {
    .bento {
        grid-template-columns: 1fr 1fr;
        grid-template-areas: "a a" "b c" "d d" "e e";
    }
}

@media (max-width: 639px) {
    .bento {
        grid-template-columns: 1fr;
        grid-template-areas: "a" "b" "c" "d" "e";
    }
}

/* ===== الكارت ===== */
.card {
    display: flex;
    flex-direction: column;
    gap: 14px;
    padding: 28px;
    border-radius: 24px;
    background: #F9FAFB;
    border: 1px solid #EEF1F2;
    transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
}

.card:hover {
    transform: translateY(-4px);
    border-color: #4ACCAE;
    box-shadow: 0 18px 40px -18px rgba(1, 48, 53, 0.25);
}

.card__title {
    font-size: 21px;
    font-weight: 800;
    color: #013035;
    line-height: 1.4;
}

.bento__a .card__title {
    font-size: 26px;
}

.card__desc {
    color: #5b6b6c;
    line-height: 1.9;
    font-size: 15px;
}

.card__link {
    margin-top: auto;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-weight: 700;
    color: #013035;
    width: fit-content;
    transition: gap 0.2s;
}

.card:hover .card__link {
    gap: 10px;
}

/* الأيقونة */
.icon {
    width: 52px;
    height: 52px;
    border-radius: 16px;
    display: grid;
    place-items: center;
    background: #E8F7F3;
    color: #013035;
}

.icon--inverse {
    background: rgba(74, 204, 174, 0.16);
    color: #4ACCAE;
}

/* ===== شكل الخطة في الكارت الكبير ===== */
.plan {
    margin-top: 6px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    padding: 20px;
    border-radius: 18px;
    background: #ffffff;
    border: 1px solid #EEF1F2;
}

.plan__row {
    display: grid;
    grid-template-columns: auto 150px 1fr;
    align-items: center;
    gap: 12px;
}

.plan__dot {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    font-size: 13px;
    font-weight: 800;
    color: #ffffff;
    background: #013035;
}

.plan__label {
    font-size: 14px;
    font-weight: 700;
    color: #013035;
}

.plan__bar {
    height: 8px;
    border-radius: 99px;
    background: #EEF1F2;
    overflow: hidden;
}

.plan__bar > span {
    display: block;
    height: 100%;
    border-radius: 99px;
    background: linear-gradient(90deg, #4ACCAE, #013035);
}

@media (max-width: 639px) {
    .plan__row {
        grid-template-columns: auto 1fr;
    }

    .plan__bar {
        grid-column: 2;
    }
}

/* ===== الكارت الغامق ===== */
.card--dark {
    background: #013035;
    border-color: #013035;
    display: grid;
    grid-template-columns: 1.2fr 1fr;
    align-items: center;
    gap: 24px;
}

.card--dark:hover {
    border-color: #4ACCAE;
}

.e__text {
    display: flex;
    flex-direction: column;
    gap: 14px;
    height: 100%;
}

.card--dark .card__title,
.card--dark .card__link {
    color: #ffffff;
}

.card--dark .card__desc {
    color: rgba(255, 255, 255, 0.72);
}

.chips {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-content: center;
}

.chips li {
    padding: 10px 16px;
    border-radius: 99px;
    font-size: 14px;
    font-weight: 700;
    color: #ffffff;
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(74, 204, 174, 0.45);
}

@media (max-width: 639px) {
    .card {
        padding: 22px;
    }

    .card--dark {
        grid-template-columns: 1fr;
    }
}

@media (prefers-reduced-motion: reduce) {
    .card,
    .card__link {
        transition: none;
    }

    .card:hover {
        transform: none;
    }
}

/* زرار كل الخدمات: نفس ستايل زرار "اصنع أثرك" */
.cta-pill {
    margin-top: 2.75rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    height: 3.5rem;
    padding-inline: 2.5rem;
    background: #fff;
    color: #000;
    font-size: 1.1rem;
    font-weight: 700;
    border-radius: 10px;
    box-shadow: 0 0 0 7px #F8F8F8, 0 12px 32px rgb(0 0 0 / 10%);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.cta-pill:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 0 7px #F8F8F8, 0 16px 38px rgb(0 0 0 / 14%);
}
</style>
