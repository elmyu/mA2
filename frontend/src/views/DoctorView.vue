<script setup>
import { computed, onMounted, ref } from 'vue'
import api from '../api'
import { ElMessage } from 'element-plus'

const user = JSON.parse(localStorage.getItem('mini-bme-user') || '{}')
const doctorId = computed(() => Number(user.id) || 2)
const devices = ref([])
const patientRecords = ref([])
const appointments = ref([])
const form = ref({
  device_id: '',
  start_time: '',
  end_time: '',
})

const doctorStats = computed(() => [
  { label: '患者样本', value: patientRecords.value.length, tone: 'green' },
  { label: '设备台账', value: devices.value.length, tone: 'blue' },
  { label: '预约总数', value: appointments.value.length, tone: 'amber' },
])

async function loadData() {
  try {
    const [deviceRes, patientRes, appointmentRes] = await Promise.all([
      api.get('/devices'),
      api.get('/patients'),
      api.get('/appointments'),
    ])
    devices.value = deviceRes.data.items || []
    patientRecords.value = patientRes.data.items || []
    appointments.value = appointmentRes.data.items || []
    if (devices.value.length && !form.value.device_id) {
      form.value.device_id = String(devices.value[0].id)
    }
  } catch (error) {
    ElMessage.error('加载医生数据失败')
  }
}

async function handleReserve() {
  if (!form.value.device_id || !form.value.start_time || !form.value.end_time) {
    ElMessage.warning('请填写完整预约信息')
    return
  }

  try {
    const payload = {
      device_id: Number(form.value.device_id),
      doctor_id: doctorId.value,
      start_time: form.value.start_time.replace('T', ' ') + ':00',
      end_time: form.value.end_time.replace('T', ' ') + ':00',
    }
    const { data } = await api.post('/appointments', payload)
    if (!data.success) {
      ElMessage.error(data.message || '预约失败')
      return
    }
    ElMessage.success('预约成功')
    form.value = { device_id: String(devices.value[0]?.id || ''), start_time: '', end_time: '' }
    await loadData()
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '预约失败')
  }
}

onMounted(() => {
  loadData()
})
</script>

<template>
  <div class="page-wrap">
    <div class="stats-grid">
      <div v-for="item in doctorStats" :key="item.label" class="stat-card" :class="item.tone">
        <div class="stat-label">{{ item.label }}</div>
        <div class="stat-value">{{ item.value }}</div>
      </div>
    </div>

    <el-row :gutter="20">
      <el-col :span="16">
        <div class="panel">
          <div class="panel-header">
            <div>
              <p class="eyebrow">医生视角</p>
              <h2>患者信息调阅</h2>
            </div>
            <el-tag type="primary">医生：{{ user.real_name }}</el-tag>
          </div>

          <el-table :data="patientRecords" stripe>
            <el-table-column prop="patient_id" label="患者ID" width="100" />
            <el-table-column prop="signal_type" label="信号类型" width="120" />
            <el-table-column prop="sample_rate" label="采样率" width="100" />
            <el-table-column prop="created_at" label="记录时间" />
            <el-table-column label="数值概览">
              <template #default="scope">
                <span>{{ JSON.parse(scope.row.values).slice(0, 5).join(', ') }}</span>
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-col>

      <el-col :span="8">
        <div class="panel side-panel">
          <div class="panel-header compact">
            <h3>设备预约</h3>
          </div>
          <el-form :model="form" label-position="top">
            <el-form-item label="设备">
              <el-select v-model="form.device_id" placeholder="请选择设备" style="width: 100%">
                <el-option v-for="item in devices" :key="item.id" :label="item.name" :value="String(item.id)" />
              </el-select>
            </el-form-item>
            <el-form-item label="开始时间">
              <el-input v-model="form.start_time" type="datetime-local" />
            </el-form-item>
            <el-form-item label="结束时间">
              <el-input v-model="form.end_time" type="datetime-local" />
            </el-form-item>
            <el-button type="primary" class="full-width" @click="handleReserve">提交预约</el-button>
          </el-form>
        </div>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="mt-20">
      <el-col :span="16">
        <div class="panel">
          <div class="panel-header compact">
            <h3>设备台账看板</h3>
          </div>
          <div class="device-grid">
            <div v-for="device in devices" :key="device.id" class="device-card" :class="device.status">
              <div class="device-name">{{ device.name }}</div>
              <div class="device-meta">{{ device.department }} / {{ device.model }}</div>
              <div class="device-status">{{ device.status }}</div>
              <div class="device-meta">上次校准：{{ device.calibration_date }}</div>
            </div>
          </div>
        </div>
      </el-col>

      <el-col :span="8">
        <div class="panel side-panel">
          <div class="panel-header compact">
            <h3>预约日志</h3>
          </div>
          <div v-for="item in appointments" :key="item.id" class="log-item">
            <div>设备: {{ item.device_id }}</div>
            <div>医生: {{ item.doctor_id }}</div>
            <div>{{ item.start_time }} → {{ item.end_time }}</div>
          </div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>
