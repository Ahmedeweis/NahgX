import { createRouter, createWebHistory } from 'vue-router'
const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('../views/HomeView.vue')
  },
  {
    path: '/services',
    name: 'services',
    component: () => import('../views/ServicesView.vue')
  },
  {
    // تفاصيل الخدمة — البيانات من src/data/services.js
    path: '/services/:slug',
    name: 'service',
    component: () => import('../views/ServiceDetails.vue')
  },
  {
    path: '/about',
    name: 'about',
    component: () => import('../views/about.vue')
  },
  {
    path: '/portfolio',
    name: 'portfolio',
    component: () => import('../views/portfolio.vue')
  },
  {
    // تفاصيل المشروع — البيانات من src/data/projects.js
    path: '/portfolio/:slug',
    name: 'project',
    component: () => import('../views/ProjectDetails.vue')
  },
  // {
  //   path: '/projects',
  //   name: 'projects',
  //   component: () => import('../views/ProjectsView.vue')
  // },
  {
    path: '/contact',
    name: 'contact',
    component: () => import('../views/contact.vue')
  },
  {
    // صفحة سلة مؤقتة للسكاشن المشالة من الهوم — مش متربوطة بأي لينك
    path: '/trash',
    name: 'trash',
    component: () => import('../views/TrashView.vue')
  }
]
const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (to.hash) {
      return {
        el: to.hash,
        behavior: 'smooth'
      }
    }
    if (savedPosition) {
      return savedPosition
    }
    return { top: 0, behavior: 'smooth' }
  }
})
export default router
