<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import { ElMessage } from 'element-plus'

const router = useRouter()
const form = reactive({ username: 'patient1', password: 'patient123' })
const selectedRole = ref('patient')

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
  selectedRole.value = role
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
          <h1>医疗信息管理系统</h1>
          <div class="subtitle">三角色权限平台 · 安全认证</div>
        </div>
      </div>

      <div class="demo-pills">
        <el-button class="demo-button" :class="{ active: selectedRole === 'patient' }" plain @click="quickFill('patient')">患者</el-button>
        <el-button class="demo-button" :class="{ active: selectedRole === 'doctor' }" plain @click="quickFill('doctor')">医生</el-button>
        <el-button class="demo-button" :class="{ active: selectedRole === 'admin' }" plain @click="quickFill('admin')">管理员</el-button>
      </div>

      <div class="login-panel-title">登录</div>

      <el-form :model="form" label-position="top" class="login-form">
        <el-form-item :label="`账号（${selectedRole === 'patient' ? '患者' : selectedRole === 'doctor' ? '医生' : '管理员'}）`">
          <el-input v-model="form.username" placeholder="请输入账号" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-button type="primary" class="full-width" @click="handleLogin">登录</el-button>
      </el-form>

      <div class="tiny-note">
        已按所选身份自动填入演示账号，您也可自行修改。
      </div>
    </div>
  </div>
</template>
