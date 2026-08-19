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
        <div>
          <p class="eyebrow">Mini BME-Hub</p>
          <strong>医疗设备管理平台</strong>
        </div>
      </div>

      <nav v-if="user" class="topbar-links">
        <el-button text @click="goToRoleHome">主页</el-button>
        <el-button text @click="logout">退出登录</el-button>
      </nav>
    </header>

    <main class="app-main">
      <router-view />
    </main>
  </div>
</template>
