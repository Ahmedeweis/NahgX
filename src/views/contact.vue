<template>
    <div class="min-h-screen bg-white font-cairo text-gray-900" dir="rtl">
        <!-- Top Navigation -->
        <Navbar />
        <sectionHeader title="تواصل معنا" pageTitle="اتصل بنا"
            description="نسعد باستقبال استفساراتكم ومناقشة سبل تمكين وتطوير منظمتكم. فريقنا الاستشاري جاهز للرد وتقديم الدعم المناسب." />

        <main class="py-14 sm:py-20 bg-[#f5f7f8]">
            <div class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">

                <!-- قنوات التواصل -->
                <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 sm:gap-6 mb-14">
                    <a v-for="c in channels" :key="c.label" :href="c.href"
                        :target="c.href.startsWith('http') ? '_blank' : undefined" rel="noopener noreferrer"
                        class="group flex flex-col items-center text-center gap-3 p-6 rounded-3xl bg-nahg-aqua-5 border border-nahg-aqua-3 hover:border-nahg-dark hover:-translate-y-1 transition-all duration-300">
                        <span
                            class="w-14 h-14 rounded-2xl bg-nahg-dark text-nahg-aqua grid place-items-center group-hover:bg-nahg-aqua group-hover:text-nahg-dark transition-colors">
                            <svg class="w-7 h-7" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"
                                stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                                <path :d="c.icon" />
                            </svg>
                        </span>
                        <span class="text-sm font-semibold text-nahg-dark/60">{{ c.label }}</span>
                        <span class="text-base font-bold text-nahg-dark break-all" :dir="c.dir">{{ c.value }}</span>
                    </a>
                </div>

                <!-- الفورم: كارت أبيض وحقول بحدود وعنوان عائم على الحد (زي لوحة التحكم) -->
                <div class="max-w-3xl mx-auto">
                    <div class="cf-card">
                        <h2 class="text-base font-bold text-nahg-dark mb-6">تفاصيل الرسالة</h2>

                        <form @submit.prevent="handleSubmit" class="space-y-5">
                            <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
                                <div class="cf-field">
                                    <label for="cf-name">الاسم الكامل *</label>
                                    <input id="cf-name" v-model="form.name" type="text" required class="cf-input" />
                                </div>
                                <div class="cf-field">
                                    <label for="cf-org">اسم المنظمة / الجمعية</label>
                                    <input id="cf-org" v-model="form.organization" type="text" class="cf-input" />
                                </div>
                            </div>

                            <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
                                <div class="cf-field">
                                    <label for="cf-phone">رقم الجوال *</label>
                                    <input id="cf-phone" v-model="form.phone" type="tel" required dir="ltr"
                                        placeholder="05XXXXXXXX" class="cf-input text-right" />
                                </div>
                                <div class="cf-field">
                                    <label for="cf-email">البريد الإلكتروني *</label>
                                    <input id="cf-email" v-model="form.email" type="email" required dir="ltr"
                                        class="cf-input text-right" />
                                </div>
                            </div>

                            <div class="cf-field">
                                <label for="cf-service">الخدمة المطلوبة</label>
                                <select id="cf-service" v-model="form.service" class="cf-input cf-select">
                                    <option value="">اختر الخدمة</option>
                                    <option v-for="s in serviceOptions" :key="s" :value="s">{{ s }}</option>
                                    <option value="أخرى / استفسار عام">أخرى / استفسار عام</option>
                                </select>
                            </div>

                            <div class="cf-field">
                                <label for="cf-message">الرسالة *</label>
                                <textarea id="cf-message" v-model="form.message" rows="5" required
                                    placeholder="اكتب نبذة عن احتياجك أو الهدف اللي عايز تشتغل عليه..."
                                    class="cf-input resize-none"></textarea>
                            </div>

                            <div class="flex justify-start pt-3 pb-2">
                                <OffsetButton type="submit" :disabled="isSubmitting">
                                    {{ isSubmitting ? 'جاري الإرسال...' : 'إرسال الرسالة' }}
                                </OffsetButton>
                            </div>

                            <p v-if="submitted"
                                class="text-sm font-bold text-emerald-700 bg-emerald-50 p-4 rounded-xl border border-emerald-200">
                                ✓ تم استلام رسالتك بنجاح، وسنتواصل معك قريبًا.
                            </p>
                            <p v-if="errorMessage"
                                class="text-sm font-bold text-red-600 bg-red-50 p-4 rounded-xl border border-red-200">
                                ✕ {{ errorMessage }}
                            </p>
                        </form>
                    </div>
                </div>
            </div>
        </main>

        <!-- Footer -->
        <Footer />
    </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import Navbar from '@/components/Navbar.vue'
import OffsetButton from '@/components/OffsetButton.vue'
import Footer from '@/components/Footer.vue'
import sectionHeader from '@/components/sectionHeader.vue'
import { services } from '@/data/services'

const serviceOptions = services.map((s) => s.title)

const channels = [
    { label: 'الهاتف والواتساب', value: '+966 58 076 2699', href: 'tel:+966580762699', dir: 'ltr', icon: 'M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z' },
    { label: 'البريد الإلكتروني', value: 'nahjaltanfith@gmail.com', href: 'mailto:nahjaltanfith@gmail.com', dir: 'ltr', icon: 'M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z' },
    { label: 'العنوان', value: 'أبها', href: 'https://www.google.com/maps/search/?api=1&query=Abha', dir: 'rtl', icon: 'M12 21s-7-5.6-7-11a7 7 0 1114 0c0 5.4-7 11-7 11zm0-8.5a2.5 2.5 0 100-5 2.5 2.5 0 000 5z' },
]

const isSubmitting = ref(false)
const submitted = ref(false)
const errorMessage = ref('')

const form = reactive({
    name: '',
    organization: '',
    phone: '',
    email: '',
    service: '',
    message: ''
})

const handleSubmit = async () => {
    isSubmitting.value = true
    submitted.value = false
    errorMessage.value = ''

    try {
        const response = await fetch('https://api.web3forms.com/submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            },
            body: JSON.stringify({
                access_key: 'a7841c52-dc40-485f-8abb-b67ae60e8453',
                subject: 'رسالة جديدة من صفحة اتصل بنا',
                'الاسم': form.name,
                'اسم المنظمة / الجمعية': form.organization || 'غير محدد',
                'رقم الجوال': form.phone,
                'البريد الإلكتروني': form.email,
                'الخدمة المطلوبة': form.service || 'غير محدد',
                'نص الرسالة': form.message
            })
        })

        const result = await response.json()

        if (result.success) {
            submitted.value = true
            form.name = ''
            form.organization = ''
            form.phone = ''
            form.email = ''
            form.service = ''
            form.message = ''
        } else {
            errorMessage.value = 'تعذر إرسال الرسالة، يرجى المحاولة مرة أخرى.'
        }
    } catch (error) {
        errorMessage.value = 'حدث خطأ في الاتصال بالشبكة، يرجى التحقق من اتصالك.'
    } finally {
        isSubmitting.value = false
    }
}
</script>

<style scoped>
.cf-card {
    background: #fff;
    border-radius: 16px;
    padding: 28px;
    border: 1px solid #eef1f1;
    box-shadow: 0 10px 40px -20px rgba(22, 63, 69, 0.25);
}

.cf-field {
    position: relative;
}

/* العنوان عائم على الحد العلوي (يمين) */
.cf-field label {
    position: absolute;
    top: -9px;
    right: 14px;
    padding: 0 6px;
    background: #fff;
    font-size: 11px;
    font-weight: 600;
    color: #8a9a9c;
    z-index: 1;
    pointer-events: none;
}

.cf-field:focus-within label {
    color: #2f9ea1;
}

.cf-input {
    width: 100%;
    padding: 14px 16px;
    border-radius: 8px;
    background: #fff;
    border: 1px solid #dfe5e6;
    font-size: 14px;
    color: #163f45;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.cf-input::placeholder {
    color: #a3b0b2;
}

.cf-input:focus {
    outline: none;
    border-color: #79cdcf;
    box-shadow: 0 0 0 3px rgba(121, 205, 207, 0.18);
}

.cf-select {
    appearance: none;
    padding-left: 38px;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%23163f45' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: left 14px center;
    cursor: pointer;
}
</style>
