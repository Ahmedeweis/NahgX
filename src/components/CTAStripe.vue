<template>
  <section class="relative w-full bg-white pb-16 lg:pb-20 px-4 sm:px-6 lg:px-8">
    <div class="max-w-7xl mx-auto">
      <!-- كارت الـ CTA بستايل بوستر نهج: باترن "المسار" على الشمال والكلام + الزرار على اليمين -->
      <div class="relative w-full rounded-[32px] bg-nahg-dark overflow-hidden shadow-card-md">

        <!-- باترن نهج (نفس بوستر _wireframe/poster-cta) -->
        <svg class="absolute inset-0 w-full h-full pointer-events-none" viewBox="0 0 2700 1000"
          preserveAspectRatio="xMinYMid slice" aria-hidden="true">
          <defs>
            <radialGradient id="ctaNahgGlow" cx="620" cy="520" r="900" gradientUnits="userSpaceOnUse">
              <stop offset="0" stop-color="#235A61" />
              <stop offset="1" stop-color="#163F45" />
            </radialGradient>
            <linearGradient id="ctaNahgFill" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stop-color="#3A7F83" />
              <stop offset="1" stop-color="#1D4C52" />
            </linearGradient>
            <path id="ctaNahgMark" d="M1545.01 463.46L1549.11 462.49C1549.16 462.49 1549.2 462.47 1549.24 462.47C1549.57 462.39 1549.9 462.32 1550.22 462.23C1559.2 459.93 1565.84 451.77 1565.84 442.06L1565.84 351.67L1545.01 356.55L1545.01 402.2C1545.01 406.76 1541.88 410.6 1537.66 411.68C1537.53 411.72 1537.4 411.75 1537.27 411.77L1537.27 411.78L1433.91 435.99L1413.08 440.88L1301.99 466.9L1301.99 466.88L1299.47 467.49L1297.51 467.94L1296.63 468.15L1296.63 468.16L1296.63 468.16L1296.64 468.17C1291.08 469.64 1286.42 473.36 1283.71 478.3C1282.08 481.27 1281.15 484.68 1281.15 488.3L1281.15 546.59L1281.15 573.77C1281.15 585.28 1290.49 594.61 1301.99 594.61C1303.42 594.61 1304.83 594.46 1306.19 594.18C1306.56 594.11 1306.96 594.01 1307.33 593.92L1413.08 569.16L1413.08 569.16L1413.08 590.48L1301.99 616.51L1297.79 617.5C1297.45 617.56 1297.11 617.64 1296.78 617.73C1287.79 620.04 1281.16 628.2 1281.16 637.91L1281.16 674.85L1281.16 728.33L1301.99 723.45L1301.99 678.27L1301.99 678.19C1301.99 673.39 1305.25 669.35 1309.68 668.17C1309.78 668.14 1309.89 668.11 1310 668.1L1310.27 668.03C1310.28 668.02 1310.29 668.02 1310.31 668.02L1413.08 643.95L1417.04 643.02L1433.91 639.07L1545.01 613.04L1549.37 612.02L1549.37 612.01C1549.4 612.01 1549.42 612 1549.44 612C1549.9 611.9 1550.35 611.78 1550.8 611.65C1551.36 611.48 1551.91 611.29 1552.45 611.08C1552.6 611.04 1552.74 610.99 1552.87 610.93C1553.21 610.79 1553.53 610.64 1553.85 610.49C1554.1 610.37 1554.35 610.26 1554.59 610.13C1554.9 609.97 1555.2 609.8 1555.49 609.63L1555.5 609.63C1555.68 609.52 1555.86 609.4 1556.04 609.29C1556.39 609.07 1556.73 608.86 1557.06 608.62C1557.21 608.51 1557.36 608.4 1557.51 608.28C1557.85 608.02 1558.2 607.76 1558.53 607.48C1558.76 607.28 1558.98 607.07 1559.21 606.85C1559.52 606.57 1559.82 606.27 1560.12 605.97L1560.63 605.4C1560.63 605.4 1560.63 605.39 1560.63 605.39C1560.8 605.21 1560.97 605.02 1561.13 604.83L1561.13 604.83C1561.33 604.59 1561.5 604.33 1561.69 604.09C1562.01 603.66 1562.31 603.23 1562.59 602.78L1562.59 602.77C1562.81 602.44 1563.02 602.11 1563.21 601.77C1563.34 601.54 1563.45 601.3 1563.57 601.07C1563.57 601.07 1563.57 601.07 1563.57 601.07C1563.67 600.88 1563.75 600.68 1563.85 600.49C1564.69 598.69 1565.29 596.76 1565.59 594.72C1565.61 594.58 1565.63 594.44 1565.65 594.29C1565.76 593.42 1565.84 592.54 1565.84 591.64L1565.84 554.7L1565.84 533.37L1565.84 506.18C1565.84 494.67 1556.52 485.36 1545.01 485.35L1545 485.35C1544.32 485.35 1543.64 485.38 1542.97 485.45C1542.23 485.52 1541.51 485.62 1540.8 485.76C1540.47 485.83 1540.13 485.91 1539.8 486.01L1539.79 486.01L1433.91 510.8L1433.91 510.8L1433.91 489.48L1545.01 463.46M1433.91 564.27L1532.03 541.29L1532.08 541.29C1532.21 541.24 1532.34 541.22 1532.46 541.19C1532.48 541.19 1532.51 541.18 1532.54 541.18C1533.21 541.03 1533.9 540.96 1534.62 540.96C1540.33 540.96 1544.96 545.58 1545 551.28L1545 551.34L1545 551.35C1545 556.26 1541.58 560.38 1536.98 561.45L1433.91 585.6L1433.91 564.27M1413.08 515.69L1315.17 538.62L1314.78 538.71L1314.3 538.82C1313.68 538.94 1313.03 539 1312.37 539C1306.67 539 1302.03 534.39 1301.99 528.69L1301.99 528.56C1302.01 523.78 1305.27 519.76 1309.69 518.58C1309.73 518.57 1309.75 518.56 1309.8 518.56C1309.95 518.51 1310.11 518.47 1310.28 518.44C1310.34 518.43 1310.4 518.42 1310.46 518.42L1310.46 518.41L1413.08 494.36L1413.08 515.69L1413.08 515.69" />
          </defs>
          <rect width="2700" height="1000" fill="url(#ctaNahgGlow)" />
          <g transform="translate(700 500) skewX(-28) scale(-3.1 3.1) translate(-1423.5 -540)" stroke="#79CDCF">
            <use href="#ctaNahgMark" transform="translate(-150 0)" fill="none" stroke-opacity=".10" stroke-width="1.5" vector-effect="non-scaling-stroke" />
            <use href="#ctaNahgMark" transform="translate(-75 0)" fill="none" stroke-opacity=".20" stroke-width="1.5" vector-effect="non-scaling-stroke" />
            <use href="#ctaNahgMark" transform="translate(75 0)" fill="none" stroke-opacity=".20" stroke-width="1.5" vector-effect="non-scaling-stroke" />
            <use href="#ctaNahgMark" transform="translate(150 0)" fill="none" stroke-opacity=".10" stroke-width="1.5" vector-effect="non-scaling-stroke" />
            <use href="#ctaNahgMark" fill="url(#ctaNahgFill)" stroke-opacity=".85" stroke-width="2" vector-effect="non-scaling-stroke" />
          </g>
          <rect x="-22" y="-22" width="44" height="44" fill="#79CDCF" transform="translate(1210 150) rotate(45)" />
          <rect x="-14" y="-14" width="28" height="28" fill="#79CDCF" fill-opacity=".55" transform="translate(150 860) rotate(45)" />
        </svg>

        <!-- تغميق ورا الكلام: على الموبايل الكارت كله، وعلى الديسكتوب ناحية اليمين بس -->
        <div class="absolute inset-0 pointer-events-none bg-nahg-dark/85 md:bg-transparent cta-fade"></div>

        <div class="relative flex justify-start px-6 py-12 sm:px-10 sm:py-14 lg:px-16 lg:py-16 md:min-h-[400px] items-center">
          <div class="w-full md:w-[58%] lg:w-1/2 text-right">
            <p class="flex items-center gap-3 text-nahg-aqua text-sm sm:text-base mb-4">
              <span class="w-8 h-0.5 rounded bg-nahg-aqua"></span>
              شريكك الاستراتيجي للاستدامة
            </p>
            <h3 class="text-3xl sm:text-4xl lg:text-5xl font-bold text-nahg-aqua leading-[1.25]">
              خطتك جاهزة؟<br>خلينا ننفذها معك
            </h3>
            <p class="mt-3 text-lg sm:text-xl lg:text-2xl text-white leading-relaxed">
              من الاستراتيجية إلى أثر يقاس
            </p>

            <div class="mt-8 flex flex-wrap items-center gap-x-8 gap-y-5">
              <!-- الزرار: يفتح فورم الحجز -->
              <button @click="isModalOpen = true" type="button"
                class="cta-btn group inline-flex items-center gap-4 rounded-full bg-nahg-aqua text-nahg-dark font-bold text-base sm:text-lg ps-7 pe-2 py-2 transition-all duration-300 hover:bg-nahg-aqua-2 hover:-translate-y-1 active:translate-y-0 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-white">
                <span class="whitespace-nowrap">احجز استشارتك الآن</span>
                <span
                  class="grid place-items-center w-11 h-11 rounded-full bg-nahg-dark text-nahg-aqua transition-transform duration-300 group-hover:-translate-x-1.5">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"
                    stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                    <path d="M19 12H5M11 6l-6 6 6 6" />
                  </svg>
                </span>
              </button>

              <a href="tel:+966580762699" dir="ltr"
                class="inline-flex items-center gap-3 text-white/90 hover:text-nahg-aqua text-base sm:text-lg transition-colors">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#79CDCF" stroke-width="2"
                  stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <path
                    d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z" />
                </svg>
                +966 58 076 2699
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Booking Modal -->
    <Teleport to="body">
      <div v-if="isModalOpen"
        class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm" dir="rtl"
        @click.self="closeModal">
        <div
          class="relative w-full max-w-md bg-white rounded-3xl p-6 sm:p-8 shadow-2xl border border-gray-100 animate-fadeIn text-right">

          <!-- Close Button -->
          <button type="button" @click="closeModal"
            class="absolute top-4 left-4 w-9 h-9 rounded-full bg-gray-100 hover:bg-gray-200 flex items-center justify-center text-gray-500 hover:text-gray-700 transition">
            ✕
          </button>

          <h4 class="text-xl font-bold text-gray-900 mb-2">حجز جلسة استشارية</h4>
          <p class="text-sm text-gray-500 mb-6">أدخل بياناتك وسنتواصل معك لتأكيد الموعد.</p>

          <form @submit.prevent="handleSubmit" class="flex flex-col gap-4">
            <div>
              <label class="block text-xs font-semibold text-gray-700 mb-1">الاسم</label>
              <input v-model="form.name" type="text" required placeholder="الاسم بالكامل"
                class="w-full px-4 py-3 text-sm rounded-xl border border-gray-200 focus:outline-none focus:border-blue-600 transition" />
            </div>

            <div>
              <label class="block text-xs font-semibold text-gray-700 mb-1">رقم الهاتف / واتساب</label>
              <input v-model="form.phone" type="tel" required placeholder="05xxxxxxxxx / 01xxxxxxxxx"
                class="w-full px-4 py-3 text-sm rounded-xl border border-gray-200 focus:outline-none focus:border-blue-600 transition" />
            </div>

            <p v-if="statusMessage" :class="isSuccess ? 'text-emerald-600' : 'text-rose-600'"
              class="text-sm font-medium text-center">
              {{ statusMessage }}
            </p>

            <button type="submit" :disabled="isLoading"
              class="w-full py-3.5 mt-2 bg-gray-900 hover:bg-black text-white font-bold rounded-xl shadow transition disabled:opacity-50">
              {{ isLoading ? 'جاري الإرسال...' : 'تأكيد الحجز' }}
            </button>
          </form>
        </div>
      </div>
    </Teleport>
  </section>
</template>

<script setup>
import { reactive, ref } from 'vue'

const isModalOpen = ref(false)
const isLoading = ref(false)
const statusMessage = ref('')
const isSuccess = ref(false)

const form = reactive({
  name: '',
  phone: ''
})

const closeModal = () => {
  isModalOpen.value = false
  statusMessage.value = ''
}

const handleSubmit = async () => {
  isLoading.value = true
  statusMessage.value = ''

  try {
    const response = await fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify({
        access_key: 'a7841c52-dc40-485f-8abb-b67ae60e8453',
        subject: 'طلب حجز جلسة استشارية جديدة (من قسم الـ CTA)',
        'الاسم': form.name,
        'رقم الهاتف / واتساب': form.phone
      })
    })

    const result = await response.json()

    if (result.success) {
      isSuccess.value = true
      statusMessage.value = 'تم إرسال طلبك بنجاح! سنتواصل معك قريباً.'
      form.name = ''
      form.phone = ''
      setTimeout(() => {
        closeModal()
      }, 2000)
    } else {
      isSuccess.value = false
      statusMessage.value = 'حدث خطأ، برجاء المحاولة مرة أخرى.'
    }
  } catch (error) {
    isSuccess.value = false
    statusMessage.value = 'تعذر الاتصال بالخادم، تحقق من اتصال الإنترنت.'
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: scale(0.96);
  }

  to {
    opacity: 1;
    transform: scale(1);
  }
}

.animate-fadeIn {
  animation: fadeIn 0.2s ease-out;
}

/* ديسكتوب: الباترن باين على الشمال ويختفي تدريجياً ورا الكلام */
@media (min-width: 768px) {
  .cta-fade {
    background: linear-gradient(to right, rgba(22, 63, 69, 0) 0%, rgba(22, 63, 69, 0) 34%,
        rgba(22, 63, 69, .9) 50%, #163F45 58%);
  }
}

/* ظل الزرار المزاح (نفس البوستر) ويكبر مع الهوفر */
.cta-btn {
  box-shadow: 6px 6px 0 rgba(121, 205, 207, .25);
}

.cta-btn:hover {
  box-shadow: 8px 10px 0 rgba(121, 205, 207, .3);
}
</style>