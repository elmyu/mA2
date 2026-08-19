<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import * as echarts from 'echarts'
import api from '../api'
import { ElMessage } from 'element-plus'

const user = JSON.parse(localStorage.getItem('mini-bme-user') || '{}')
const patientId = computed(() => user.id)
const records = ref([])
const schedule = ref([])
const uploadFile = ref(null)
const chartInstance = ref(null)

const signalSummary = computed(() => {
  const items = records.value || []
  return [
    { label: '总记录数', value: items.length, tone: 'green' },
    { label: '采样类型', value: new Set(items.map((item) => item.signal_type)).size, tone: 'blue' },
    { label: '医生安排', value: schedule.value.length, tone: 'amber' },
  ]
})

function onFileChange(file) {
  uploadFile.value = file.raw
}

function parseValues(value) {
  try {
    const parsed = JSON.parse(value)
    return Array.isArray(parsed) ? parsed.map((item) => Number(item)).filter((item) => Number.isFinite(item)) : []
  } catch (error) {
    return []
  }
}

function summarizeValues(value, limit = 6) {
  const values = parseValues(value)
  return values.slice(0, limit).join(', ') || '暂无数据'
}

function renderWaveChart() {
  const el = document.getElementById('patient-wave-chart')
  if (!el) return

  if (!chartInstance.value) {
    chartInstance.value = echarts.init(el)
  }

  const selected = records.value[0]
  const values = parseValues(selected?.values || '[]')

  if (!values.length) {
    chartInstance.value.clear()
    return
  }

  const option = {
    animation: false,
    grid: { left: 40, right: 10, top: 20, bottom: 30 },
    xAxis: { type: 'category', data: values.map((_item, index) => index) },
    yAxis: { type: 'value', min: -0.2, max: 1.5 },
    series: [
      {
        data: values,
        type: 'line',
        smooth: true,
        symbol: 'none',
        lineStyle: { color: '#4f8f65', width: 2 },
        areaStyle: { color: 'rgba(79, 143, 101, 0.12)' },
      },
    ],
  }

  chartInstance.value.setOption(option)
}

async function loadData() {
  try {
    const [recordRes, scheduleRes] = await Promise.all([
      api.get(`/patients?patientId=${patientId.value}`),
      api.get('/schedule'),
    ])
    records.value = recordRes.data.items || []
    schedule.value = scheduleRes.data.items || []
    renderWaveChart()
  } catch (error) {
    ElMessage.error('加载患者数据失败')
  }
}

async function handleUpload() {
  if (!uploadFile.value) {
    ElMessage.warning('请选择 CSV 文件')
    return
  }

  const formData = new FormData()
  formData.append('file', uploadFile.value)
  formData.append('patient_id', patientId.value)

  try {
    const { data } = await api.post('/upload-csv', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    if (!data.success) {
      ElMessage.error(data.message || '上传失败')
      return
    }
    ElMessage.success('文件已上传并入库')
    uploadFile.value = null
    await loadData()
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '上传失败')
  }
}

onMounted(() => {
  loadData()
  window.addEventListener('resize', () => {
    if (chartInstance.value) chartInstance.value.resize()
  })
})

onBeforeUnmount(() => {
  if (chartInstance.value) {
    chartInstance.value.dispose()
    chartInstance.value = null
  }
})
</script>

<template>
  <div class="page-wrap">
    <div class="stats-grid">
      <div v-for="item in signalSummary" :key="item.label" class="stat-card" :class="item.tone">
        <div class="stat-label">{{ item.label }}</div>
        <div class="stat-value">{{ item.value }}</div>
      </div>
    </div>

    <el-row :gutter="20">
      <el-col :span="18">
        <div class="panel">
          <div class="panel-header">
            <div>
              <p class="eyebrow">患者视角</p>
              <h2>我的健康档案</h2>
            </div>
            <el-tag type="success">患者：{{ user.real_name }}</el-tag>
          </div>

          <div id="patient-wave-chart" class="wave-chart" />

          <div v-if="records.length" class="record-list">
            <el-table :data="records" stripe>
              <el-table-column prop="signal_type" label="信号类型" width="120" />
              <el-table-column prop="sample_rate" label="采样率" width="120" />
              <el-table-column prop="created_at" label="采集时间" />
              <el-table-column label="波形值">
                <template #default="scope">
                  <span>{{ summarizeValues(scope.row.values) }}</span>
                </template>
              </el-table-column>
            </el-table>
          </div>
          <div v-else class="empty-state">暂无可展示的生理数据记录</div>
        </div>
      </el-col>

      <el-col :span="6">
        <div class="panel side-panel">
          <div class="panel-header compact">
            <h3>上传生理数据</h3>
          </div>
          <el-upload :auto-upload="false" :on-change="onFileChange">
            <el-button type="primary">选择 CSV 文件</el-button>
          </el-upload>
          <el-button class="mt-12" type="success" @click="handleUpload">上传并保存</el-button>
        </div>

        <div class="panel side-panel mt-20">
          <div class="panel-header compact">
            <h3>医生时间查看</h3>
          </div>
          <div v-for="item in schedule" :key="`${item.day}-${item.time}`" class="schedule-item">
            <strong>{{ item.doctor_name }}</strong>
            <span>{{ item.day }}</span>
            <span>{{ item.time }}</span>
          </div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>
