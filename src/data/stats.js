// أرقام نهج — مصدر واحد للهيرو وسكشن "أرقامنا وإنجازاتنا"
// غيّر الرقم هنا والتغيير يظهر في المكانين.

// عدد المنظمات = عدد لوجوهات الشركاء في src/assets/imgs/companies (بيتحدث تلقائياً)
export const partnersCount = Object.keys(
  import.meta.glob('@/assets/imgs/companies/*.{webp,png,jpg,jpeg}')
).length

export const projectsCount = 37
// سنين الخبرة: بتتحسب لوحدها من تاريخ البداية 1-2-2025
// لو فاضل 3 شهور أو أقل على السنة الجاية، بتتقفل على السنة الجاية (مثلاً سنة و10 شهور = 2)
const START = new Date(2025, 1, 1) // الشهر بيبدأ من 0: يعني 1 فبراير 2025

function yearsSince(start, now = new Date()) {
  let months = (now.getFullYear() - start.getFullYear()) * 12 + (now.getMonth() - start.getMonth())
  if (now.getDate() < start.getDate()) months-- // الشهر الحالي لسه ماكملش
  return Math.max(1, Math.floor((months + 3) / 12))
}

export const yearsCount = yearsSince(START)
