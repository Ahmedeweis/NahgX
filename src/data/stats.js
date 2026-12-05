// أرقام نهج — مصدر واحد للهيرو وسكشن "أرقامنا وإنجازاتنا"
// غيّر الرقم هنا والتغيير يظهر في المكانين.

// عدد المنظمات = عدد لوجوهات الشركاء في src/assets/imgs/companies (بيتحدث تلقائياً)
export const partnersCount = Object.keys(
  import.meta.glob('@/assets/imgs/companies/*.{webp,png,jpg,jpeg}')
).length

export const projectsCount = 37
export const yearsCount = 5
