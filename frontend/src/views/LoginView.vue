<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import { ElMessage } from 'element-plus'

const router = useRouter()
const form = reactive({ username: 'patient1', password: 'patient123' })

const roleRoutes = {
  patient: 'patient',
  doctor: 'doctor',
  admin: 'admin',
}

async function handleLogin() {
  try {
    const { data } = await api.post('/login', form)
    if (!data.success) {
      ElMessage.error(data.message || '登录失败')
      return
    }

    localStorage.setItem('mini-bme-user', JSON.stringify(data.user))
    localStorage.setItem('mini-bme-token', data.user.token)
    ElMessage.success('登录成功')
    router.push({ name: roleRoutes[data.user.role] || 'login' })
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '登录失败')
  }
}

function quickFill(role) {
  const presets = {
    patient: { username: 'patient1', password: 'patient123' },
    doctor: { username: 'doctor1', password: 'doctor123' },
    admin: { username: 'admin', password: 'admin123' },
  }

  const demo = presets[role]
  form.username = demo.username
  form.password = demo.password
}
</script>

<template>
  <div class="login-page">
    <div class="login-card">
      <div class="brand-wrap">
        <div class="brand-icon">M</div>
        <div>
          <p class="eyebrow">Mini BME-Hub</p>
          <h1>医疗设备管理平台</h1>
        </div>
      </div>

      <div class="demo-pills">
        <el-button type="primary" plain @click="quickFill('patient')">患者演示</el-button>
        <el-button type="warning" plain @click="quickFill('doctor')">医生演示</el-button>
        <el-button type="success" plain @click="quickFill('admin')">管理员演示</el-button>
      </div>

      <el-form :model="form" label-position="top" class="login-form">
        <el-form-item label="用户名">
          <el-input v-model="form.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-button type="primary" class="full-width" @click="handleLogin">登录系统</el-button>
      </el-form>

      <div class="tiny-note">
        默认账号：患者 patient1 / doctor1 / admin，密码相同
      </div>
    </div>
  </div>
</template>
