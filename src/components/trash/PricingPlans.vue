<!--
  الباقات: مفتاح تبديل (شهري / مخصص) + كارت فيه "تيكيت" السعر وقائمة المميزات
  (من التصميم: _wireframe/نهج/نفذ/سعر.png)

  - الأسعار والمميزات مؤقتة (أرقام للعرض بس) — تتظبط قبل النشر
  - التيكيت: ركنين مطويين، شكل مايل كبير في الخلفية، وخطوط زي الباركود تحت
-->
<template>
    <section class="py-16 md:py-24 bg-white" aria-labelledby="pricing-heading">
        <div class="max-w-5xl mx-auto px-4 sm:px-6">

            <!-- العنوان -->
            <div class="text-center">
                <span class="pr-pill">الأسعار</span>
                <h2 id="pricing-heading" class="pr-title">
                    باقات بسيطة، والشغل يبدأ فورًا<span class="pr-dot">.</span>
                </h2>
                <p class="pr-sub">اشتراك شهري للأعمال المستمرة، وباقة مخصصة للاحتياجات الأكبر.</p>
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
                            <!-- الشكل المايل في الخلفية -->
                            <svg class="pr-ticket__shape" viewBox="0 0 240 240" aria-hidden="true">
                                <polygon points="150,0 240,0 90,240 0,240" />
                                <polygon points="200,70 240,70 240,240 150,240" />
                                <rect x="160" y="140" width="80" height="36" fill="#EFEFEF" />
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
                        <a href="#" class="pr-cta">
                            {{ plan.cta }}
                            <svg viewBox="0 0 24 24" width="22" height="22" fill="none" aria-hidden="true">
                                <path d="M19 12H5m6-6-6 6 6 6" stroke="currentColor" stroke-width="2.4"
                                    stroke-linecap="round" stroke-linejoin="round" />
                            </svg>
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </section>
</template>

<script setup>
import { computed, ref } from 'vue'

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
    margin-top: 14px;
    font-size: clamp(32px, 5vw, 62px);
    font-weight: 600;
    line-height: 1.15;
    letter-spacing: -0.01em;
    color: #111;
}

.pr-dot {
    color: #79CDCF;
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
    top: 0;
    left: 0;
    width: 72%;
    height: auto;
    fill: #E2E2E2;
    transform: scaleX(-1);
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
