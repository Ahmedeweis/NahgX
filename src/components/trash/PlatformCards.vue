<!--
  كروت المنصات: صورة كبيرة فوق، وتحتها لوجو المنصة والعنوان والوصف وزرار "المزيد..."
  (من التصميم: _wireframe/نهج/نفذ/المنصات.png)

  - المحتوى مؤقت (أسماء منصات للعرض بس)
  - الصور مؤقتة: src/assets/imgs/trash/platform-*.webp
-->
<template>
    <section class="py-16 md:py-20 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="grid gap-6 md:grid-cols-2 lg:grid-cols-3 lg:gap-8">
                <article v-for="p in platforms" :key="p.key" class="plat-card">
                    <div class="plat-card__media">
                        <img :src="p.img" alt="" loading="lazy" />
                    </div>

                    <div class="plat-card__body">
                        <!-- اللوجو -->
                        <div class="plat-logo">
                            <span class="plat-logo__mark" v-html="p.mark"></span>
                            <span class="plat-logo__name">{{ p.logo }}</span>
                        </div>

                        <h3 class="plat-card__title">{{ p.title }}</h3>
                        <p class="plat-card__desc">{{ p.desc }}</p>

                        <a href="#" class="plat-card__btn">المزيد...</a>
                    </div>
                </article>
            </div>
        </div>
    </section>
</template>

<script setup>
const files = import.meta.glob('@/assets/imgs/trash/platform-*.webp', { eager: true, import: 'default' })
const img = (n) => files[Object.keys(files).find((k) => k.endsWith(`platform-${n}.webp`))]

// علامات بسيطة بلونين (الغامق + الفاتح) مكان لوجوهات المنصات
const mark = (inner) =>
    `<svg viewBox="0 0 48 48" width="46" height="46" fill="none" aria-hidden="true">${inner}</svg>`

const platforms = [
    {
        key: 'governance', img: img(1), logo: 'حوكمة',
        mark: mark('<rect x="6" y="8" width="30" height="30" rx="9" stroke="#163F45" stroke-width="4"/><rect x="14" y="14" width="28" height="28" rx="9" fill="#79CDCF" opacity=".85"/><path d="m21 28 4 4 8-9" stroke="#163F45" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'),
        title: 'منصة الحوكمة',
        desc: 'تنظيم العضويات والمجالس واللجان، ومتابعة الامتثال لمعايير الحوكمة بشفافية.',
    },
    {
        key: 'beneficiaries', img: img(2), logo: 'مستفيد',
        mark: mark('<circle cx="18" cy="18" r="11" stroke="#163F45" stroke-width="4"/><circle cx="30" cy="30" r="12" fill="#79CDCF" opacity=".85"/><circle cx="30" cy="27" r="4" fill="#163F45"/><path d="M23 37c1.5-3.5 4-5 7-5s5.5 1.5 7 5" stroke="#163F45" stroke-width="3" stroke-linecap="round"/>'),
        title: 'منصة المستفيدين',
        desc: 'استقبل طلبات المستفيدين وتابع حالاتهم، وتواصل معهم عبر قناة موحّدة.',
    },
    {
        key: 'grants', img: img(3), logo: 'منح',
        mark: mark('<path d="M8 30c6-10 14-10 20-4" stroke="#163F45" stroke-width="4" stroke-linecap="round"/><path d="M14 14c8 2 14 8 16 16" stroke="#79CDCF" stroke-width="5" stroke-linecap="round"/><circle cx="34" cy="14" r="6" fill="#163F45"/><path d="M12 40c8-4 18-4 26 0" stroke="#79CDCF" stroke-width="4" stroke-linecap="round"/>'),
        title: 'منصة المنح',
        desc: 'تابع دورة حياة المنح من التقديم حتى التوثيق وقياس الأثر في مكان واحد.',
    },
]
</script>

<style scoped>
.plat-card {
    display: flex;
    flex-direction: column;
    padding: 16px;
    border-radius: 22px;
    background: #F7F7F7;
    box-shadow: 0 2px 14px rgba(0, 0, 0, 0.04);
}

.plat-card__media {
    border-radius: 14px;
    overflow: hidden;
    aspect-ratio: 514 / 367;
    background: #DDF1F2;
}

.plat-card__media img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.plat-card:hover .plat-card__media img {
    transform: scale(1.03);
}

.plat-card__body {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    flex: 1;
    padding: 0 18px 20px;
}

/* اللوجو (على اليمين — أول السطر في RTL) */
.plat-logo {
    margin-top: 48px;
    display: inline-flex;
    align-items: center;
    gap: 8px;
}

.plat-logo__mark {
    display: grid;
}

.plat-logo__name {
    font-size: 22px;
    font-weight: 800;
    color: #163F45;
}

.plat-card__title {
    margin-top: 22px;
    font-size: clamp(24px, 2.2vw, 30px);
    font-weight: 800;
    color: #111;
    line-height: 1.3;
}

.plat-card__desc {
    margin-top: 10px;
    font-size: 18px;
    line-height: 1.75;
    color: #4a4a4a;
}

/* الزرار تحت (في RTL على اليمين) */
.plat-card__btn {
    margin-top: 24px;
    display: inline-flex;
    align-items: center;
    height: 46px;
    padding-inline: 18px;
    border-radius: 8px;
    background: #163F45;
    color: #fff;
    font-size: 18px;
    font-weight: 800;
    transition: background-color 0.2s ease;
}

.plat-card__btn:hover {
    background: #0f3035;
}
</style>
