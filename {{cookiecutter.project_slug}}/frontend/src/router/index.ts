import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  // Django serves the app shell for every URL under /app/
  history: createWebHistory('/app/'),
  routes: [
    {
      path: '/',
      name: 'landing',
      component: () => import('@/views/LandingView.vue'),
    },
  ],
})

export default router
