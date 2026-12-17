// تفضيلات المستخدم: الثيم (فاتح/غامق) واللغة (عربي/إنجليزي)
// بتتحفظ في localStorage، والحالة مشتركة بين كل الكومبوننتس
//
// - الثيم: بيحط class="dark" على <html> — استخدم dark:... في Tailwind
//   (متفعّل في style.css بـ @custom-variant dark)
// - اللغة: بتتحفظ وبتتحط في <html data-lang="..."> بس —
//   lang/dir الصفحة مش بيتغيروا لحد ما الترجمة الإنجليزي تتعمل
import { ref, watch } from 'vue'

const THEME_KEY = 'nahg-theme'
const LANG_KEY = 'nahg-lang'

// الزرارين متعطّلين مؤقتاً — خلي أي واحد true عشان تفعّله
const THEME_ENABLED = false // لحد ما ستايلات الدارك تتعمل
const LANG_ENABLED = false  // لحد ما الترجمة الإنجليزي تتعمل

const read = (key, allowed, fallback) => {
    try {
        const v = localStorage.getItem(key)
        return allowed.includes(v) ? v : fallback
    } catch {
        return fallback
    }
}
const save = (key, v) => {
    try { localStorage.setItem(key, v) } catch { /* private mode */ }
}

// وهو متعطّل: الثيم دايماً فاتح، حتى لو حد كان مختار غامق قبل كده
const theme = ref(THEME_ENABLED ? read(THEME_KEY, ['light', 'dark'], 'light') : 'light')
const lang = ref(LANG_ENABLED ? read(LANG_KEY, ['ar', 'en'], 'ar') : 'ar')

if (typeof document !== 'undefined') {
    const root = document.documentElement
    watch(theme, (t) => {
        root.classList.toggle('dark', t === 'dark')
        save(THEME_KEY, t)
    }, { immediate: true })
    watch(lang, (l) => {
        root.dataset.lang = l
        save(LANG_KEY, l)
    }, { immediate: true })
}

export function usePreferences() {
    const toggleTheme = () => {
        if (!THEME_ENABLED) return
        theme.value = theme.value === 'dark' ? 'light' : 'dark'
    }
    const toggleLang = () => {
        if (!LANG_ENABLED) return
        lang.value = lang.value === 'ar' ? 'en' : 'ar'
    }
    return { theme, lang, toggleTheme, toggleLang, themeEnabled: THEME_ENABLED, langEnabled: LANG_ENABLED }
}
