<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const user = computed(() => {
  const raw = localStorage.getItem('mini-bme-user')
  return raw ? JSON.parse(raw) : null
})

const isLoginPage = computed(() => route.name === 'login')

const menuMap = {
  patient: [
    { label: '我的健康档案', to: '/patient' },
    { label: '医生时间查看', to: '/patient' },
  ],
  doctor: [
    { label: '患者信息调阅', to: '/doctor' },
    { label: '设备台账看板', to: '/doctor' },
    { label: '设备预约', to: '/doctor' },
  ],
  admin: [
    { label: '系统用户管理', to: '/admin' },
    { label: '设备物资维护', to: '/admin' },
  ],
}

const currentMenus = computed(() => {
  if (!user.value) return []
  return menuMap[user.value.role] || []
})

function logout() {
  localStorage.removeItem('mini-bme-user')
  localStorage.removeItem('mini-bme-token')
  router.push({ name: 'login' })
}

function goToRoleHome() {
  if (!user.value) return
  if (user.value.role === 'patient') router.push({ name: 'patient' })
  if (user.value.role === 'doctor') router.push({ name: 'doctor' })
  if (user.value.role === 'admin') router.push({ name: 'admin' })
}
</script>

<template>
  <div class="app-shell">
    <header v-if="!isLoginPage" class="topbar">
      <div class="topbar-left">
        <div class="brand-mini">M</div>
        <div class="brand-text">
          <p class="eyebrow">Mini BME-Hub</p>
          <strong>医疗信息管理系统</strong>
        </div>
      </div>

      <div v-if="user" class="topbar-right">
        <div class="user-chip">
          {{ user.real_name }}（{{ user.role === 'patient' ? '患者' : user.role === 'doctor' ? '医生' : '管理员' }}）
        </div>
        <nav class="topbar-links">
          <el-button text @click="goToRoleHome">主页</el-button>
          <el-button text @click="logout">退出登录</el-button>
        </nav>
      </div>
    </header>

    <div v-if="!isLoginPage" class="workspace-shell">
      <aside class="workspace-sidebar">
        <div class="sidebar-title">功能导航</div>
        <router-link
          v-for="item in currentMenus"
          :key="item.label"
          :to="item.to"
          class="sidebar-item"
          active-class="active"
        >
          {{ item.label }}
        </router-link>
      </aside>

      <main class="app-main">
        <router-view />
      </main>
    </div>

    <main v-else class="app-main login-shell">
      <router-view />
    </main>
  </div>
</template>
