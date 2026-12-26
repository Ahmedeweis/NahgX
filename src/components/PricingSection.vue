<!--
  سكشن الأسعار في الرئيسية "عقود مرنة تناسب احتياج جمعيتك." (قبل "ثلاث مراحل")
  منقول من src/components/trash/PricingPlans.vue (النسخة الأصلية فاضلة في /trash)
  الباقات: مفتاح تبديل (شهري / مخصص) + كارت فيه "تيكيت" السعر وقائمة المميزات
  (من التصميم: _wireframe/نهج/نفذ/سعر.png)

  - الأسعار والمميزات مؤقتة (أرقام للعرض بس) — تتظبط قبل النشر
  - التيكيت: ركنين مطويين، شكل مايل كبير في الخلفية، وخطوط زي الباركود تحت
-->
<template>
    <!-- overflow-hidden: خطوط الديكور بتوصل لحافة الشاشة. الخلفية بتيجي من alt-sections في الرئيسية -->
    <section id="pricing" class="py-16 md:py-24 bg-white overflow-hidden" aria-labelledby="pricing-heading">
        <div class="max-w-5xl mx-auto px-4 sm:px-6">

            <!-- العنوان + خطوط الديكور (نفس خطوط SectionTitle: خط فوق من الشمال، وخط على يمين العنوان) -->
            <div class="pr-head text-center">
                <span class="pr-line pr-line--top" aria-hidden="true"></span>
                <div class="pr-title-wrap relative inline-block">
                    <h2 id="pricing-heading" class="pr-title">
                        عقود مرنة تناسب احتياج جمعيتك<span class="pr-dot">.</span>
                    </h2>
                    <span class="pr-line pr-line--side" aria-hidden="true"></span>
                </div>
                <p class="pr-sub">اشتراكٌ شهري للأعمال المستمرة، وباقةٌ مخصّصة تلبّي الاحتياجات الأكبر.</p>
            </div>

            <!-- مفتاح التبديل -->
            <div class="pr-toggle" role="tablist" aria-label="نوع الباقة">
                <button v-for="(p, i) in plans" :key="p.key" type="button" role="tab" class="pr-toggle__btn"
                    :aria-selected="i === active" @click="active = i">
                    <span class="font-bold text-[#111]">{{ p.tab }}</span>
                    <span class="pr-toggle__hint">{{ p.tabHint }}</span>
                </button>
            </div>

            <!-- الكارت -->
            <div class="pr-tray">
                <div :key="active" class="pr-card">

                    <!-- التيكيت (يمين) -->
                    <div class="pr-card__ticket-wrap">
                        <div class="pr-ticket">
                            <!-- علامة لوجو نهج في الخلفية (من src/assets/brand/logo-mark.svg) بنفس لون الشكل القديم -->
                            <svg class="pr-ticket__shape" viewBox="1279.15 349.67 288.69 380.66" aria-hidden="true">
                                <path d="M1545.01 463.46L1549.11 462.49C1549.16 462.49 1549.2 462.47 1549.24 462.47C1549.57 462.39 1549.9 462.32 1550.22 462.23C1559.2 459.93 1565.84 451.77 1565.84 442.06L1565.84 351.67L1545.01 356.55L1545.01 402.2C1545.01 406.76 1541.88 410.6 1537.66 411.68C1537.53 411.72 1537.4 411.75 1537.27 411.77L1537.27 411.78L1433.91 435.99L1413.08 440.88L1301.99 466.9L1301.99 466.88L1299.47 467.49L1297.51 467.94L1296.63 468.15L1296.63 468.16L1296.63 468.16L1296.64 468.17C1291.08 469.64 1286.42 473.36 1283.71 478.3C1282.08 481.27 1281.15 484.68 1281.15 488.3L1281.15 546.59L1281.15 573.77C1281.15 585.28 1290.49 594.61 1301.99 594.61C1303.42 594.61 1304.83 594.46 1306.19 594.18C1306.56 594.11 1306.96 594.01 1307.33 593.92L1413.08 569.16L1413.08 569.16L1413.08 590.48L1301.99 616.51L1297.79 617.5C1297.45 617.56 1297.11 617.64 1296.78 617.73C1287.79 620.04 1281.16 628.2 1281.16 637.91L1281.16 674.85L1281.16 728.33L1301.99 723.45L1301.99 678.27L1301.99 678.19C1301.99 673.39 1305.25 669.35 1309.68 668.17C1309.78 668.14 1309.89 668.11 1310 668.1L1310.27 668.03C1310.28 668.02 1310.29 668.02 1310.31 668.02L1413.08 643.95L1417.04 643.02L1433.91 639.07L1545.01 613.04L1549.37 612.02L1549.37 612.01C1549.4 612.01 1549.42 612 1549.44 612C1549.9 611.9 1550.35 611.78 1550.8 611.65C1551.36 611.48 1551.91 611.29 1552.45 611.08C1552.6 611.04 1552.74 610.99 1552.87 610.93C1553.21 610.79 1553.53 610.64 1553.85 610.49C1554.1 610.37 1554.35 610.26 1554.59 610.13C1554.9 609.97 1555.2 609.8 1555.49 609.63L1555.5 609.63C1555.68 609.52 1555.86 609.4 1556.04 609.29C1556.39 609.07 1556.73 608.86 1557.06 608.62C1557.21 608.51 1557.36 608.4 1557.51 608.28C1557.85 608.02 1558.2 607.76 1558.53 607.48C1558.76 607.28 1558.98 607.07 1559.21 606.85C1559.52 606.57 1559.82 606.27 1560.12 605.97L1560.63 605.4C1560.63 605.4 1560.63 605.39 1560.63 605.39C1560.8 605.21 1560.97 605.02 1561.13 604.83L1561.13 604.83C1561.33 604.59 1561.5 604.33 1561.69 604.09C1562.01 603.66 1562.31 603.23 1562.59 602.78L1562.59 602.77C1562.81 602.44 1563.02 602.11 1563.21 601.77C1563.34 601.54 1563.45 601.3 1563.57 601.07C1563.57 601.07 1563.57 601.07 1563.57 601.07C1563.67 600.88 1563.75 600.68 1563.85 600.49C1564.69 598.69 1565.29 596.76 1565.59 594.72C1565.61 594.58 1565.63 594.44 1565.65 594.29C1565.76 593.42 1565.84 592.54 1565.84 591.64L1565.84 554.7L1565.84 533.37L1565.84 506.18C1565.84 494.67 1556.52 485.36 1545.01 485.35L1545 485.35C1544.32 485.35 1543.64 485.38 1542.97 485.45C1542.23 485.52 1541.51 485.62 1540.8 485.76C1540.47 485.83 1540.13 485.91 1539.8 486.01L1539.79 486.01L1433.91 510.8L1433.91 510.8L1433.91 489.48L1545.01 463.46M1433.91 564.27L1532.03 541.29L1532.08 541.29C1532.21 541.24 1532.34 541.22 1532.46 541.19C1532.48 541.19 1532.51 541.18 1532.54 541.18C1533.21 541.03 1533.9 540.96 1534.62 540.96C1540.33 540.96 1544.96 545.58 1545 551.28L1545 551.34L1545 551.35C1545 556.26 1541.58 560.38 1536.98 561.45L1433.91 585.6L1433.91 564.27M1413.08 515.69L1315.17 538.62L1314.78 538.71L1314.3 538.82C1313.68 538.94 1313.03 539 1312.37 539C1306.67 539 1302.03 534.39 1301.99 528.69L1301.99 528.56C1302.01 523.78 1305.27 519.76 1309.69 518.58C1309.73 518.57 1309.75 518.56 1309.8 518.56C1309.95 518.51 1310.11 518.47 1310.28 518.44C1310.34 518.43 1310.4 518.42 1310.46 518.42L1310.46 518.41L1413.08 494.36L1413.08 515.69L1413.08 515.69" />
                                <path class="pr-ticket__shape-dot" d="M1423.5 423.03L1395.27 394.79L1423.5 366.56L1451.73 394.79L1423.5 423.03" />
                                <path class="pr-ticket__shape-dot" d="M1423.5 714.29L1395.27 686.06L1423.5 657.83L1451.73 686.06L1423.5 714.29" />
                            </svg>

                            <h3 class="pr-ticket__name">{{ plan.name[0] }}<br />{{ plan.name[1] }}</h3>

                            <div class="pr-ticket__price">
                                <p v-if="plan.from" class="pr-ticket__from">يبدأ من</p>
                                <p class="pr-ticket__amount">
                                    <bdi dir="ltr">{{ plan.price }}</bdi>
                                    <span class="pr-ticket__cur">ر.س</span>
                                </p>
                                <p class="pr-ticket__per">{{ plan.per }}</p>
                                <p class="pr-ticket__billed">{{ plan.billed }}</p>
                            </div>

                            <!-- الباركود -->
                            <span class="pr-ticket__barcode" aria-hidden="true">
                                <i v-for="n in 9" :key="n"></i>
                            </span>
                        </div>
                    </div>

                    <!-- المميزات (شمال) -->
                    <div class="pr-card__features">
                        <span class="pr-pill pr-pill--sm">ماذا تتضمن الباقة</span>
                        <ul class="pr-list">
                            <li v-for="f in plan.features" :key="f">
                                <span class="pr-check" aria-hidden="true">
                                    <svg viewBox="0 0 16 16" width="12" height="12" fill="none">
                                        <path d="m4 8.5 2.5 2.5L12 5.5" stroke="currentColor" stroke-width="2"
                                            stroke-linecap="round" stroke-linejoin="round" />
                                    </svg>
                                </span>
                                {{ f }}
                            </li>
                        </ul>
                        <button type="button" class="pr-cta" @click="openConsultation">
                            {{ plan.cta }}
                            <svg viewBox="0 0 24 24" width="22" height="22" fill="none" aria-hidden="true">
                                <path d="M19 12H5m6-6-6 6 6 6" stroke="currentColor" stroke-width="2.4"
                                    stroke-linecap="round" stroke-linejoin="round" />
                            </svg>
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useContactModal } from '@/composables/useContactModal'

// الزرار بيفتح فورم الحجز في نفس الصفحة (مش بيودّي على صفحة تانية)
const { open: openConsultation } = useContactModal()

const plans = [
    {
        key: 'monthly', tab: 'شهري', tabHint: '4,999 ر.س',
        name: ['الاشتراك', 'الشهري'], price: '4,999', from: false, per: 'شهريًا', billed: 'يُدفع كل شهر',
        features: [
            'طلب واحد نشط في كل مرة',
            'تصاميم هوية أو سوشيال ميديا أو مواقع',
            'تسليم سريع',
            'تعديلات غير محدودة',
            'إيقاف أو إلغاء في أي وقت',
        ],
        cta: 'اشترك شهريًا',
    },
    {
        key: 'custom', tab: 'مخصص', tabHint: 'يبدأ من 10 آلاف ر.س',
        name: ['الباقة', 'المخصصة'], price: '10,000', from: true, per: 'للمشروع', billed: 'حسب نطاق العمل',
        features: [
            'فريق مخصص لمشروع جمعيتك',
            'نطاق عمل وخطة زمنية واضحة',
            'استراتيجية وهوية وموقع متكامل',
            'مدير مشروع ومتابعة أسبوعية',
            'تسليم على مراحل',
        ],
        cta: 'اطلب عرض سعر',
    },
]

const active = ref(0)
const plan = computed(() => plans[active.value])
</script>

<style scoped>
/* ===== العنوان ===== */
.pr-pill {
    display: inline-block;
    padding: 2px 10px;
    border: 1.5px solid #111;
    border-radius: 99px;
    font-size: 15px;
    font-weight: 600;
    color: #111;
}

.pr-pill--sm {
    font-size: 14px;
    padding: 1px 9px;
}

.pr-title {
    font-size: clamp(32px, 5vw, 62px);
    font-weight: 600;
    line-height: 1.15;
    letter-spacing: -0.01em;
    color: #163F45;
}

/* ===== خطوط الديكور (زي SectionTitle) ===== */
.pr-head {
    position: relative;
    padding-top: 28px;
}

.pr-line {
    position: absolute;
    display: block;
    height: 1.5px;
    pointer-events: none;
}

/* فوق الهيدر: من حافة الشاشة الشمال لحد النص */
.pr-line--top {
    top: 0;
    left: calc(50% - 50vw);
    width: 50vw;
    background: linear-gradient(to right, transparent, #79CDCF);
}

/* على يمين العنوان: من أول العنوان لحد حافة الشاشة */
.pr-line--side {
    top: 50%;
    left: calc(100% + 24px);
    width: 50vw;
    background: linear-gradient(to left, transparent, #79CDCF);
}

.pr-dot {
    color: #79CDCF;
}

/* الموبايل: لو العنوان نزل سطرين بياخد العرض كله والخط اللي على يمينه بيتزق برا الشاشة،
   فبنسيب له مساحة (24px من كل ناحية عشان العنوان يفضل في النص)، والسطور متساوية */
@media (max-width: 767px) {
    .pr-title-wrap {
        max-width: calc(100% - 48px);
    }

    .pr-line--side {
        left: calc(100% + 8px);
    }

    .pr-title {
        text-wrap: balance;
    }
}

.pr-sub {
    margin-top: 10px;
    font-size: clamp(16px, 1.8vw, 22px);
    color: #555;
}

/* ===== مفتاح التبديل ===== */
.pr-toggle {
    margin: 40px auto 0;
    max-width: 680px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
    padding: 9px;
    border-radius: 20px;
    background: #F3F3F3;
    border: 1px solid #E6E6E6;
}

.pr-toggle__btn {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    height: 54px;
    border-radius: 12px;
    font-size: clamp(15px, 1.6vw, 20px);
    cursor: pointer;
    transition: background-color 0.2s ease, box-shadow 0.2s ease;
}

.pr-toggle__hint {
    color: #8a8a8a;
}

.pr-toggle__btn[aria-selected="true"] {
    background: #fff;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
}

.pr-toggle__btn[aria-selected="true"] .pr-toggle__hint {
    color: #333;
}

/* ===== الصينية اللي حوالين الكارت ===== */
.pr-tray {
    margin: 22px auto 0;
    max-width: 860px;
    padding: 10px;
    border-radius: 24px;
    background: #F2F2F2;
    border: 1px solid #E4E4E4;
    box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.06), 0 30px 60px -40px rgba(0, 0, 0, 0.4);
}

.pr-card {
    display: grid;
    grid-template-columns: 1fr 1fr;
    border-radius: 18px;
    background: #fff;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.12);
    animation: pr-in 0.35s cubic-bezier(0.2, 0.7, 0.2, 1) backwards;
}

@keyframes pr-in {
    from {
        opacity: 0;
        transform: translateY(6px);
    }
}

.pr-card__ticket-wrap {
    padding: 40px 40px 40px 40px;
    border-inline-end: 1.5px solid #EDEDED;
}

/* ===== التيكيت ===== */
.pr-ticket {
    position: relative;
    height: 100%;
    min-height: 450px;
    padding: 26px 22px 22px;
    background: #EFEFEF;
    border-radius: 4px;
    overflow: hidden;
    /* ركن مطوي فوق (يمين في RTL) وركن تحت (شمال) */
    clip-path: polygon(0 0, calc(100% - 34px) 0, 100% 34px, 100% 100%, 34px 100%, 0 calc(100% - 34px));
}

/* الطيّة: مثلث فاتح في كل ركن */
.pr-ticket::before,
.pr-ticket::after {
    content: '';
    position: absolute;
    width: 34px;
    height: 34px;
    background: linear-gradient(225deg, transparent 50%, #FAFAFA 50%, #DADADA 100%);
}

.pr-ticket::before {
    top: 0;
    right: 0;
}

.pr-ticket::after {
    bottom: 0;
    left: 0;
    transform: rotate(180deg);
}

.pr-ticket__shape {
    position: absolute;
    top: 6%;
    left: -6%;
    width: 64%;
    height: auto;
    fill: #E2E2E2;
}

.pr-ticket__name {
    position: relative;
    font-size: clamp(30px, 3.4vw, 42px);
    font-weight: 600;
    line-height: 1.15;
    color: #111;
}

.pr-ticket__price {
    position: absolute;
    bottom: 22px;
    inset-inline-start: 22px;
}

.pr-ticket__from {
    font-size: 15px;
    color: #555;
}

.pr-ticket__amount {
    display: flex;
    align-items: baseline;
    gap: 8px;
    font-size: clamp(44px, 5vw, 64px);
    font-weight: 600;
    line-height: 1;
    color: #111;
}

.pr-ticket__cur {
    font-size: 0.42em;
    font-weight: 800;
    color: #79CDCF;
}

.pr-ticket__per {
    margin-top: 12px;
    font-size: 17px;
    color: #333;
}

.pr-ticket__billed {
    font-size: 17px;
    color: #8a8a8a;
}

/* الباركود: خطوط صغيرة فوق بعض في الركن */
.pr-ticket__barcode {
    position: absolute;
    bottom: 30px;
    inset-inline-end: 34px;
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.pr-ticket__barcode i {
    display: block;
    width: 20px;
    height: 3px;
    background: #C9C9C9;
}

.pr-ticket__barcode i:first-child {
    height: 9px;
}

/* ===== المميزات ===== */
.pr-card__features {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    padding: 30px 32px 32px;
}

.pr-list {
    margin-top: 14px;
    width: 100%;
}

.pr-list li {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 16px 0;
    font-size: clamp(16px, 1.6vw, 19px);
    line-height: 1.6;
    color: #333;
    border-bottom: 1.5px dashed #E2E2E2;
}

.pr-list li:last-child {
    border-bottom: 0;
}

.pr-check {
    flex-shrink: 0;
    margin-top: 5px;
    display: grid;
    place-items: center;
    width: 20px;
    height: 20px;
    border-radius: 50%;
    background: #D9D9D9;
    color: #333;
}

.pr-cta {
    margin-top: auto;
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    height: 60px;
    border-radius: 12px;
    background: #111;
    color: #fff;
    font-size: 20px;
    font-weight: 700;
    box-shadow: 0 14px 22px -10px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    transition: transform 0.2s ease;
}

.pr-cta svg {
    color: #79CDCF;
    transition: transform 0.2s ease;
}

.pr-cta:hover svg {
    transform: translateX(-4px);
}

/* ===== موبايل ===== */
/* مفتاح التبديل: الاسم فوق والسعر الصغير تحته، عشان "يبدأ من 10 آلاف ر.س" كان بيزق الصندوق برا الشاشة */
@media (max-width: 639px) {
    .pr-toggle {
        grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
        padding: 6px;
        border-radius: 16px;
    }

    .pr-toggle__btn {
        flex-direction: column;
        gap: 2px;
        height: auto;
        min-height: 58px;
        padding: 8px 6px;
        font-size: 16px;
        line-height: 1.3;
        text-align: center;
    }

    .pr-toggle__hint {
        font-size: 13px;
    }
}

@media (max-width: 767px) {
    .pr-card {
        grid-template-columns: 1fr;
    }

    .pr-card__ticket-wrap {
        padding: 20px;
        border-inline-end: 0;
        border-bottom: 1.5px solid #EDEDED;
    }

    .pr-ticket {
        min-height: 340px;
    }

    .pr-card__features {
        padding: 22px 20px 24px;
    }

    .pr-cta {
        margin-top: 16px;
    }
}

@media (prefers-reduced-motion: reduce) {
    .pr-card {
        animation: none;
    }
}
</style>
