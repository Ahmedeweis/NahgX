<template>
    <section class="w-full bg-gradient-to-l from-nahg-aqua-4 via-nahg-aqua-5 to-white py-16 sm:py-20 lg:py-24 font-sans"
        :dir="dir">
        <div class="max-w-7xl mx-auto px-6 sm:px-10 lg:px-12">
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-16 items-center">

                <!-- Visual: صورة واحدة متصلة بحافة مقطوعة للكارت + كارت الدعم منفصل جواها بفاصل -->
                <div class="relative w-full max-w-[560px] mx-auto lg:mx-0 aspect-square">
                    <svg width="0" height="0" class="absolute" aria-hidden="true">
                        <defs>
                            <clipPath id="about-support-clip" clipPathUnits="objectBoundingBox">
                                <path :transform="dir === 'rtl' ? 'matrix(-1 0 0 1 1 0)' : undefined"
                                    d="M0.05,0 H0.53 A0.05,0.05 0 0 1 0.58,0.05 V0.45 A0.05,0.05 0 0 0 0.63,0.5 H0.95 A0.05,0.05 0 0 1 1,0.55 V0.95 A0.05,0.05 0 0 1 0.95,1 H0.05 A0.05,0.05 0 0 1 0,0.95 V0.05 A0.05,0.05 0 0 1 0.05,0 Z" />
                            </clipPath>
                        </defs>
                    </svg>
                    <img :src="imageSrc" :alt="imageAlt" class="absolute inset-0 w-full h-full object-cover bg-nahg-aqua-3"
                        style="clip-path: url(#about-support-clip)" />
                    <!-- كارت الدعم -->
                    <div class="absolute bg-nahg-dark text-white rounded-[22px] sm:rounded-[30px] p-4 sm:p-7 flex flex-col justify-end gap-2 sm:gap-3"
                        style="inset-inline-start:61%; top:0; width:39%; height:47%">
                        <svg class="w-8 h-8 sm:w-10 sm:h-10 mb-auto" viewBox="0 0 24 24" fill="none"
                            stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"
                            aria-hidden="true">
                            <path d="M4 14v-2a8 8 0 0116 0v2" />
                            <rect x="2.5" y="13" width="4" height="6" rx="1.5" />
                            <rect x="17.5" y="13" width="4" height="6" rx="1.5" />
                            <path d="M19.5 19c0 1.7-2 3-5 3h-2" />
                        </svg>
                        <div class="text-xl sm:text-3xl font-light leading-tight">{{ supportTitle }}</div>
                        <p class="text-[11px] sm:text-sm text-white/70 leading-relaxed">{{ supportText }}</p>
                    </div>
                </div>

                <!-- Content -->
                <div class="flex flex-col items-start justify-center max-w-xl">
                    <div v-if="showIcon" class="mb-6 text-nahg-dark" aria-hidden="true">
                        <svg class="w-10 h-8 sm:w-11 sm:h-9" viewBox="0 0 44 32" fill="none" stroke="currentColor">
                            <path d="M14 6L4 16L14 26" stroke-width="3.5" stroke-linecap="round"
                                stroke-linejoin="round" />
                            <path d="M30 6L40 16L30 26" stroke-width="3.5" stroke-linecap="round"
                                stroke-linejoin="round" />
                        </svg>
                    </div>
                    <h2
                        class="text-3xl sm:text-4xl lg:text-[40px] font-extrabold text-nahg-dark tracking-tight leading-[1.2] mb-4">
                        {{ title }}
                    </h2>
                    <p class="text-nahg-dark/80 text-base sm:text-[17px] leading-relaxed mb-8">
                        {{ description }}
                    </p>

                    <div class="flex items-center gap-3 mb-5 w-full">
                        <h3 class="text-nahg-dark font-extrabold text-lg sm:text-xl whitespace-nowrap">{{ benefitsTitle }}</h3>
                        <span class="h-px flex-1 bg-gradient-to-l from-transparent to-nahg-aqua" aria-hidden="true"></span>
                    </div>
                    <ul class="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 w-full mb-10">
                        <li v-for="(item, i) in benefits" :key="i"
                            class="group relative flex items-center gap-3 rounded-2xl bg-white/80 backdrop-blur border border-nahg-aqua-3 p-4 shadow-sm hover:-translate-y-1 hover:shadow-lg hover:border-nahg-aqua hover:bg-white transition-all duration-300">
                            <span class="shrink-0 text-3xl font-black leading-none text-nahg-aqua group-hover:text-nahg-dark transition-colors duration-300" dir="ltr">0{{ i + 1 }}</span>
                            <span class="text-nahg-dark font-semibold text-sm sm:text-[15px] leading-relaxed">{{ item }}</span>
                        </li>
                    </ul>

                    <!-- مسافة صغيرة عشان الخطين المزاحين -->
                    <div class="pb-2 pe-2">
                        <OffsetButton :to="btnLink">{{ btnText }}</OffsetButton>
                    </div>
                </div>

            </div>
        </div>
    </section>
</template>

<script setup>
import OffsetButton from './OffsetButton.vue'
import defaultImage from '../assets/imgs/about.png'

defineProps({
    title: { type: String, default: 'شريكك الاستراتيجي لتمكين واستدامة القطاع غير الربحي' },
    description: {
        type: String,
        default: 'نعمل جنباً إلى جنب مع قيادات الجمعيات والمؤسسات الأهلية لتطبيق أعلى معايير الحوكمة والامتثال، وصياغة خطط استراتيجية مستدامة تضمن تعظيم الأثر المجتمعي وتحقيق أهدافها التنموية على المدى الطويل.'
    },
    showIcon: { type: Boolean, default: true },
    benefitsTitle: { type: String, default: 'مميزات خدماتنا' },
    benefits: {
        type: Array,
        default: () => [
            'حلول مثبتة ومبنية على أفضل الممارسات',
            'اعتماد من خبراء متخصصين',
            'التزام بالجودة والشفافية',
            'مصممة لتناسب جميع أنواع الأعمال'
        ]
    },
    supportTitle: { type: String, default: 'دعم 24/7' },
    supportText: { type: String, default: 'متاحون على مدار الساعة لمساعدتك في أي استفسار.' },
    btnText: { type: String, default: 'تعرف على خدماتنا' },
    btnLink: { type: String, default: '/services' },
    imageSrc: { type: String, default: defaultImage },
    imageAlt: { type: String, default: 'فريق الدعم' },
    dir: { type: String, default: 'rtl' }
})
</script>
