import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import PatientView from '../views/PatientView.vue'
import DoctorView from '../views/DoctorView.vue'
import AdminView from '../views/AdminView.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', name: 'login', component: LoginView },
  { path: '/patient', name: 'patient', component: PatientView, meta: { role: 'patient' } },
  { path: '/doctor', name: 'doctor', component: DoctorView, meta: { role: 'doctor' } },
  { path: '/admin', name: 'admin', component: AdminView, meta: { role: 'admin' } },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, _from) => {
  const rawUser = localStorage.getItem('mini-bme-user')
  const user = rawUser ? JSON.parse(rawUser) : null

  if (to.name === 'login') {
    return true
  }

  if (!user) {
    return { name: 'login' }
  }

  if (to.meta.role && user.role !== to.meta.role) {
    if (user.role === 'patient') return { name: 'patient' }
    if (user.role === 'doctor') return { name: 'doctor' }
    return { name: 'admin' }
  }

  return true
})

export default router
