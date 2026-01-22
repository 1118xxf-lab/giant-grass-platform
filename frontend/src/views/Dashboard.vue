<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6" v-for="card in cards" :key="card.title">
        <el-card class="stat-card">
          <div class="stat-title">{{ card.title }}</div>
          <div class="stat-value">{{ card.value }}</div>
          <div class="stat-unit">{{ card.unit }}</div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>LAI时间序列</span>
          </template>
          <div ref="laiChart" style="height: 300px"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>地上生物量变化</span>
          </template>
          <div ref="biomassChart" style="height: 300px"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'

const laiChart = ref()
const biomassChart = ref()

const cards = ref([
  { title: '监测面积', value: '120', unit: '亩' },
  { title: '影像数量', value: '48', unit: '期' },
  { title: '平均LAI', value: '3.2', unit: '' },
  { title: '预估产量', value: '85', unit: '吨/公顷' }
])

const initCharts = () => {
  const laaiOption = {
    xAxis: { type: 'category', data: ['5月', '6月', '7月', '8月', '9月', '10月'] },
    yAxis: { type: 'value' },
    series: [{
      data: [1.2, 2.5, 4.1, 3.8, 3.2, 2.1],
      type: 'line',
      smooth: true
    }]
  }

  const biomassOption = {
    xAxis: { type: 'category', data: ['5月', '6月', '7月', '8月', '9月', '10月'] },
    yAxis: { type: 'value' },
    series: [{
      data: [15, 35, 68, 85, 92, 88],
      type: 'line',
      smooth: true,
      areaStyle: {}
    }]
  }

  echarts.init(laiChart.value).setOption(laaiOption)
  echarts.init(biomassChart.value).setOption(biomassOption)
}

onMounted(() => {
  initCharts()
})
</script>

<style scoped>
.stat-card {
  text-align: center;
}

.stat-title {
  font-size: 14px;
  color: #606266;
  margin-bottom: 10px;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #409eff;
  margin-bottom: 5px;
}

.stat-unit {
  font-size: 12px;
  color: #909399;
}
</style>
