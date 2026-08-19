<script setup>
import { computed, onMounted, ref } from 'vue'
import api from '../api'
import { ElMessage } from 'element-plus'

const users = ref([])
const devices = ref([])
const userForm = ref({ username: '', password: '123456', real_name: '', role: 'patient' })
const deviceForm = ref({ name: '', status: 'online', calibration_date: '2025-08-01', department: 'ICU', model: 'Model-A', description: '' })

const adminStats = computed(() => [
  { label: '用户数', value: users.value.length, tone: 'green' },
  { label: '设备数', value: devices.value.length, tone: 'blue' },
  { label: '在线率', value: `${Math.max(0, Math.round((devices.value.filter((item) => item.status === 'online').length / Math.max(devices.value.length, 1)) * 100))}%`, tone: 'amber' },
])

async function loadData() {
  try {
    const [userRes, deviceRes] = await Promise.all([
      api.get('/users'),
      api.get('/devices'),
    ])
    users.value = userRes.data.items || []
    devices.value = deviceRes.data.items || []
  } catch (error) {
    ElMessage.error('加载管理数据失败')
  }
}

async function handleCreateUser() {
  try {
    const { data } = await api.post('/users', userForm.value)
    if (!data.success) {
      ElMessage.error(data.message || '创建用户失败')
      return
    }
    ElMessage.success('创建用户成功')
    userForm.value = { username: '', password: '123456', real_name: '', role: 'patient' }
    await loadData()
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '创建用户失败')
  }
}

async function handleCreateDevice() {
  try {
    const { data } = await api.post('/devices', deviceForm.value)
    if (!data.success) {
      ElMessage.error(data.message || '创建设备失败')
      return
    }
    ElMessage.success('创建设备成功')
    deviceForm.value = { name: '', status: 'online', calibration_date: '2025-08-01', department: 'ICU', model: 'Model-A', description: '' }
    await loadData()
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '创建设备失败')
  }
}

async function handleDeleteUser(userId) {
  try {
    await api.delete(`/users/${userId}`)
    ElMessage.success('删除用户成功')
    await loadData()
  } catch (error) {
    ElMessage.error('删除用户失败')
  }
}

async function handleDeleteDevice(deviceId) {
  try {
    await api.delete(`/devices/${deviceId}`)
    ElMessage.success('删除设备成功')
    await loadData()
  } catch (error) {
    ElMessage.error('删除设备失败')
  }
}

onMounted(() => {
  loadData()
})
</script>

<template>
  <div class="page-wrap">
    <div class="stats-grid">
      <div v-for="item in adminStats" :key="item.label" class="stat-card" :class="item.tone">
        <div class="stat-label">{{ item.label }}</div>
        <div class="stat-value">{{ item.value }}</div>
      </div>
    </div>

    <el-row :gutter="20">
      <el-col :span="12">
        <div class="panel">
          <div class="panel-header">
            <div>
              <p class="eyebrow">系统管理员</p>
              <h2>用户管理</h2>
            </div>
          </div>

          <el-form :model="userForm" label-position="top">
            <el-form-item label="用户名">
              <el-input v-model="userForm.username" />
            </el-form-item>
            <el-form-item label="真实姓名">
              <el-input v-model="userForm.real_name" />
            </el-form-item>
            <el-form-item label="密码">
              <el-input v-model="userForm.password" type="password" show-password />
            </el-form-item>
            <el-form-item label="角色">
              <el-select v-model="userForm.role" style="width: 100%">
                <el-option label="患者" value="patient" />
                <el-option label="医生" value="doctor" />
                <el-option label="管理员" value="admin" />
              </el-select>
            </el-form-item>
            <el-button type="primary" class="full-width" @click="handleCreateUser">新增用户</el-button>
          </el-form>

          <el-table :data="users" stripe class="mt-20">
            <el-table-column prop="id" label="ID" width="80" />
            <el-table-column prop="real_name" label="姓名" width="120" />
            <el-table-column prop="username" label="用户名" />
            <el-table-column prop="role" label="角色" width="100" />
            <el-table-column fixed="right" label="操作" width="120">
              <template #default="scope">
                <el-button size="small" type="danger" @click="handleDeleteUser(scope.row.id)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-col>

      <el-col :span="12">
        <div class="panel">
          <div class="panel-header">
            <div>
              <p class="eyebrow">设备物资维护</p>
              <h2>设备管理</h2>
            </div>
          </div>

          <el-form :model="deviceForm" label-position="top">
            <el-form-item label="设备名称">
              <el-input v-model="deviceForm.name" />
            </el-form-item>
            <el-form-item label="状态">
              <el-select v-model="deviceForm.status" style="width: 100%">
                <el-option label="在线" value="online" />
                <el-option label="故障" value="fault" />
                <el-option label="校准中" value="calibrating" />
              </el-select>
            </el-form-item>
            <el-form-item label="部门">
              <el-input v-model="deviceForm.department" />
            </el-form-item>
            <el-form-item label="型号">
              <el-input v-model="deviceForm.model" />
            </el-form-item>
            <el-form-item label="上次校准日期">
              <el-input v-model="deviceForm.calibration_date" type="date" />
            </el-form-item>
            <el-form-item label="说明">
              <el-input v-model="deviceForm.description" type="textarea" :rows="2" />
            </el-form-item>
            <el-button type="success" class="full-width" @click="handleCreateDevice">新增设备</el-button>
          </el-form>

          <el-table :data="devices" stripe class="mt-20">
            <el-table-column prop="id" label="ID" width="80" />
            <el-table-column prop="name" label="设备名" />
            <el-table-column prop="status" label="状态" width="110" />
            <el-table-column prop="calibration_date" label="校准日期" width="120" />
            <el-table-column fixed="right" label="操作" width="120">
              <template #default="scope">
                <el-button size="small" type="danger" @click="handleDeleteDevice(scope.row.id)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-col>
    </el-row>
  </div>
</template>
